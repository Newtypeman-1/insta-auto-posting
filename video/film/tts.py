"""대본의 문장마다 Edge TTS 음성을 만들고, 장면별 음성 파일과 timings.json을 쓴다.

실행: uv run --with edge-tts python film/tts.py   (video/ 에서)
같은 문장·목소리·속도는 film/.cache/에 남아 있어 다시 만들지 않는다.
"""
import asyncio
import hashlib
import json
import subprocess
import sys
import wave
from pathlib import Path

import edge_tts

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import script  # noqa: E402

CACHE = HERE / ".cache"
VOICE_DIR = HERE.parent / "assets" / "voice"
SR = 24000

LEAD = 0.6       # 장면 시작 후 첫 문장까지
GAP = 0.32       # 문장 사이
LESSON_GAP = 0.5  # "교훈입니다" 앞에 조금 더 쉰다
TAIL = 1.0       # 마지막 문장 뒤
INNER_GAP = 0.36  # 한 문장 안의 마침표 뒤


def spoken(beat):
    return beat[2] if len(beat) > 2 else beat[0]


def key(text):
    return hashlib.sha1(f"{script.VOICE}|{script.RATE}|{text}".encode()).hexdigest()[:16]


async def make(text, sem):
    mp3 = CACHE / f"{key(text)}.mp3"
    if mp3.exists() and mp3.stat().st_size > 0:
        return
    async with sem:
        for attempt in range(4):
            try:
                await edge_tts.Communicate(text, script.VOICE, rate=script.RATE).save(str(mp3))
                return
            except Exception as error:  # 네트워크가 잠깐 끊기면 다시 시도
                if attempt == 3:
                    raise
                print("retry", text[:20], error)
                await asyncio.sleep(2)


def parts(text):
    """마침표·물음표에서 나눈다. Edge TTS는 문장 사이를 1.3초쯤 쉬어서, 따로 만들어 짧게 잇는다."""
    out, cur = [], ""
    for i, ch in enumerate(text):
        cur += ch
        if ch in ".?" and (i + 1 == len(text) or text[i + 1] == " ") and not cur.strip()[:-1].replace(",", "").isdigit():
            out.append(cur.strip())
            cur = ""
    if cur.strip():
        out.append(cur.strip())
    return out


def trim(raw, threshold=500, margin=0.04):
    """앞뒤 무음(약 0.4초, 1.1초)을 잘라 낸다."""
    import array
    a = array.array("h", raw)
    loud = [i for i in range(0, len(a), 120) if abs(a[i]) > threshold]
    if not loud:
        return raw
    m = int(margin * SR)
    start, end = max(0, loud[0] - m), min(len(a), loud[-1] + 120 + m)
    return a[start:end].tobytes()


def pcm(text):
    mp3 = CACHE / f"{key(text)}.mp3"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         check=True, capture_output=True).stdout
    return trim(raw)


def beat_pcm(beat):
    """한 문장의 음성과, 그 안에서 마침표로 나눈 조각마다의 (시작, 끝) 초."""
    out, spans = bytearray(), []
    for j, part in enumerate(parts(spoken(beat))):
        if j:
            out += silence(INNER_GAP)
        a = len(out) / 2 / SR
        out += pcm(part)
        spans.append((round(a, 3), round(len(out) / 2 / SR, 3)))
    return bytes(out), spans


def silence(seconds):
    return b"\x00\x00" * int(round(seconds * SR))


async def main():
    CACHE.mkdir(exist_ok=True)
    VOICE_DIR.mkdir(parents=True, exist_ok=True)
    sem = asyncio.Semaphore(6)
    texts = [p for sc in script.SCENES for b in sc["beats"] for p in parts(spoken(b))]
    await asyncio.gather(*(make(t, sem) for t in texts))

    timings = {}
    for sc in script.SCENES:
        audio = bytearray(silence(LEAD))
        sentences = []
        for i, beat in enumerate(sc["beats"]):
            if i > 0:
                audio += silence(LESSON_GAP if beat[0].startswith("교훈입니다") else GAP)
            start = len(audio) / 2 / SR
            voice, spans = beat_pcm(beat)
            audio += voice
            sentences.append({"start": round(start, 3), "end": round(len(audio) / 2 / SR, 3),
                              "parts": [[round(start + a, 3), round(start + b, 3)] for a, b in spans]})
        audio += silence(TAIL)
        wav = CACHE / f"scene-{sc['id']}.wav"
        with wave.open(str(wav), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(bytes(audio))
        out = VOICE_DIR / f"{sc['id']}.mp3"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-b:a", "96k", str(out)], check=True)
        timings[sc["id"]] = {"duration": round(len(audio) / 2 / SR, 3), "sentences": sentences}
        print(f"{sc['id']:6} {timings[sc['id']]['duration']:7.2f}s  {len(sentences)} sentences")

    total = sum(t["duration"] for t in timings.values())
    print(f"total {total:.1f}s = {int(total // 60)}m {total % 60:.0f}s")
    (HERE / "timings.json").write_text(json.dumps(timings, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    asyncio.run(main())
