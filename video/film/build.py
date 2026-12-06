"""film/script.py와 film/timings.json으로 compositions/*.html과 index.html을 만든다.

실행: python3 film/build.py   (video/ 에서. 먼저 film/tts.py로 timings.json을 만든다)
"""
import html
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VIDEO = HERE.parent
sys.path.insert(0, str(HERE))
import script  # noqa: E402

TIMINGS = json.loads((HERE / "timings.json").read_text(encoding="utf-8"))
SEC = {0: "#9AA3AE", 1: "#6CB4FF", 2: "#F2B84C", 3: "#B38CFF"}
PANEL = (96, 168, 1728, 664)
REVEAL = "opacity:1, y:0, duration:0.45, ease:'power2.out'"
HIDE = "opacity:0, duration:0.3, ease:'power2.in'"

FONTS = """
@font-face { font-family: 'Pretendard'; font-weight: 800; src: url('assets/fonts/Pretendard-ExtraBold.woff2') format('woff2'); }
@font-face { font-family: 'Pretendard'; font-weight: 600; src: url('assets/fonts/Pretendard-SemiBold.woff2') format('woff2'); }
"""

CSS = """
#root { position:absolute; inset:0; overflow:hidden; font-family:'Pretendard',sans-serif; color:#E8E6E1; word-break:keep-all; }
.ln, .mono, .fi .fs, .gl .card .gt2 { font-variant-ligatures:none; font-feature-settings:'liga' 0, 'calt' 0; }
#root * { box-sizing:border-box; }
.stage { position:absolute; inset:0; }
.hsec { position:absolute; left:104px; top:40px; font:600 28px 'Pretendard'; letter-spacing:0.02em; }
.htitle { position:absolute; left:100px; top:82px; font:800 48px/60px 'Pretendard'; color:#F4F2EE; white-space:nowrap; }
.prog { position:absolute; right:104px; top:54px; display:flex; gap:10px; }
.prog i { width:18px; height:18px; border-radius:50%; border:2px solid #3A3F47; display:block; }
.prog i.done { background:#4A505A; border-color:#4A505A; }
.prog i.cur { background:var(--sec); border-color:var(--sec); }
.steps { position:absolute; right:104px; top:92px; display:flex; gap:8px; }
.steps span { font:600 24px 'Pretendard'; color:#8B929C; padding:6px 14px; border-radius:999px; border:1.5px solid #2C3139; }
.el { position:absolute; }
.win { background:#0D0F12; border:1px solid #2A2E35; border-radius:16px; overflow:hidden; box-shadow:0 18px 40px rgba(0,0,0,0.35); }
.win .bar { height:46px; display:flex; align-items:center; gap:8px; padding:0 18px; background:#14171B; border-bottom:1px solid #2A2E35; font:600 24px 'Pretendard'; color:#9AA3AE; }
.win .bar i { width:12px; height:12px; border-radius:50%; background:#2F343C; display:inline-block; }
.win .bar b { margin-left:10px; font-weight:600; }
.win .body { padding:14px 0; }
.ln { position:relative; height:38px; padding:0 24px 0 46px; font:500 26px/38px 'IBM Plex Mono','Pretendard',monospace; white-space:pre; color:#D3D0CA; }
.ln .mk { position:absolute; inset:0; background:rgba(242,201,76,0.13); border-left:4px solid #F2C94C; }
.ln .gt { position:absolute; left:18px; top:0; }
.ln .tx { position:relative; }
.ln.r .tx { color:#FF8A7E; } .ln.g .tx { color:#6FD9A3; } .ln.d .tx { color:#7D838C; }
.ln.add { background:rgba(76,195,138,0.15); } .ln.add .gt { color:#4CC38A; } .ln.add .tx { color:#C4F1D8; }
.ln .dm { position:absolute; inset:0; background:rgba(255,107,94,0.13); }
.ln .dm .gt { color:#FF6B5E; }
.ln .dm .st { position:absolute; left:46px; right:24px; top:19px; height:2px; background:#FF6B5E; opacity:0.75; }
.big { display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
.big .bt { font-weight:800; color:#F4F2EE; line-height:1.3; letter-spacing:-0.01em; }
.big .bs { margin-top:18px; font:600 28px 'Pretendard'; color:#9AA3AE; }
.flow { display:flex; height:100%; }
.flow.v { flex-direction:column; }
.fi { flex:1; background:#0D0F12; border:1px solid #2A2E35; border-radius:16px; padding:16px 22px; display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center; }
.fi .ft { font:800 32px 'Pretendard'; color:#F4F2EE; }
.fi .fs { margin-top:8px; font:500 26px 'IBM Plex Mono','Pretendard',monospace; color:#8B929C; }
.fa { flex:0 0 64px; display:flex; align-items:center; justify-content:center; font:600 36px 'Pretendard'; color:#8B929C; }
.flow.v .fa { flex:0 0 40px; }
.lesson { position:absolute; left:96px; top:168px; width:1728px; height:664px; border-radius:28px; background:#181B20; z-index:30;
  display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
.lesson .lk { font:600 26px 'Pretendard'; color:#6FD9A3; border:1.5px solid #4CC38A; border-radius:999px; padding:8px 24px; }
.lesson .lt { margin-top:34px; max-width:1400px; font:800 58px/1.35 'Pretendard'; color:#F4F2EE; letter-spacing:-0.01em; }
.lesson .lc { margin-top:30px; font:600 28px 'Pretendard'; color:#7D838C; }
.shot { border-radius:18px; overflow:hidden; box-shadow:0 24px 50px rgba(0,0,0,0.45); background:#fff; }
.shot img { display:block; width:100%; height:100%; object-fit:cover; }
.shot .mask { position:absolute; background:#fff; }
.box { background:#0D0F12; border:1px solid #2A2E35; border-radius:18px; padding:28px 34px; }
.k { font:600 26px 'Pretendard'; color:#8B929C; margin-bottom:10px; }
.t { font:800 40px/1.35 'Pretendard'; color:#F4F2EE; }
.d { font:600 26px 'Pretendard'; color:#9AA3AE; margin-top:10px; }
.n { font:800 120px/1 'Pretendard'; color:#F4F2EE; }
.n span { font-size:44px; margin-left:8px; color:#9AA3AE; }
.mono { font-family:'IBM Plex Mono','Pretendard',monospace !important; }
.bad { color:#FF8A7E !important; } .ok { color:#6FD9A3 !important; } .warn { color:#F2C94C !important; } .dim { color:#7D838C !important; }
.strike { text-decoration:line-through; text-decoration-color:#FF6B5E; color:#8E8A84 !important; }
.chip { display:inline-block; font:600 26px 'Pretendard'; padding:10px 20px; border-radius:999px; border:1.5px solid #3A3F47; color:#C9CDD3; white-space:nowrap; }
.chip.okc { border-color:#4CC38A; color:#6FD9A3; } .chip.bad { border-color:#FF6B5E; } .chip.warn { border-color:#F2C94C; color:#F2C94C; }
.row { display:flex; align-items:center; gap:20px; }
.arr { font:600 36px 'Pretendard'; color:#8B929C; }
.post { font:700 30px 'Pretendard'; padding:14px 24px; border-radius:14px; background:#0D0F12; border:1px solid #2A2E35; }
.post.ok { color:#6FD9A3; border-color:rgba(76,195,138,0.5); } .post.bad { color:#FF8A7E; border-color:rgba(255,107,94,0.5); } .post.dim { color:#7D838C; }
.runs, .stuck { display:flex; flex-direction:column; gap:22px; height:100%; justify-content:center; }
.sit, .fact, .rej, .count, .word { height:100%; display:flex; flex-direction:column; justify-content:center; }
.f2 { display:flex; gap:16px; margin-top:22px; }
.word .t { font-size:56px; }
.clocks { display:flex; align-items:center; justify-content:center; gap:40px; height:100%; }
.clk { width:520px; text-align:center; } .clk .n { font-size:96px; }
.vs { font:800 72px 'Pretendard'; color:#F2C94C; }
.wall { display:flex; gap:32px; height:100%; } .lane { flex:1; display:flex; flex-direction:column; justify-content:center; }
.menu { display:flex; flex-direction:column; gap:28px; height:100%; justify-content:center; }
.mrow .t { font-size:36px; } .tag { margin-top:12px; font:600 28px 'Pretendard'; }
.ov { display:flex; flex-direction:column; gap:26px; height:100%; justify-content:center; padding:0 10px; }
.lane2 { display:flex; align-items:center; gap:20px; height:56px; }
.lane2 .chip { width:130px; text-align:center; }
.bar { display:flex; align-items:center; justify-content:center; height:44px; border-radius:10px; font:600 24px 'Pretendard'; color:#C9CDD3; }
.bar.a { width:400px; background:rgba(108,180,255,0.30); border:1.5px solid #6CB4FF; }
.bar.b { width:400px; margin-left:220px; background:rgba(255,107,94,0.25); border:1.5px solid #FF6B5E; }
.bar.wait { width:180px; margin-left:220px; border:1.5px dashed #5E6570; }
.bar.c { width:400px; margin-left:-20px; background:rgba(108,180,255,0.30); border:1.5px solid #6CB4FF; }
.lane2 .bar.c { margin-left:0; }
.res .t { font-size:34px; }
.trk { position:absolute; }
.trk .line { position:absolute; left:90px; right:90px; top:178px; height:3px; background:#2C3139; }
.trk .node { position:absolute; top:146px; width:180px; margin-left:-90px; text-align:center; }
.trk .node .c { width:64px; height:64px; margin:0 auto; border-radius:50%; background:#0D0F12; border:3px solid var(--g);
  display:flex; align-items:center; justify-content:center; font:800 28px 'Pretendard'; color:#F4F2EE; }
.trk .node .lb { margin-top:16px; font:600 28px/1.3 'Pretendard'; color:#C9CDD3; }
.trk .grp { position:absolute; top:40px; height:70px; border:2px solid var(--g); border-bottom:none; border-radius:12px 12px 0 0;
  text-align:center; font:800 28px 'Pretendard'; color:var(--g); padding-top:12px; }
.gl { position:absolute; inset:0; }
.gl .list { position:absolute; left:0; top:0; width:420px; display:flex; flex-direction:column; gap:6px; }
.gl .list div { font:600 28px/52px 'Pretendard'; color:#8B929C; padding-left:18px; border-left:3px solid #2C3139; }
.gl .card { position:absolute; left:470px; top:0; right:0; bottom:0; background:#0D0F12; border:1px solid #2A2E35; border-radius:20px;
  padding:56px 64px; display:flex; flex-direction:column; justify-content:center; }
.gl .card .gt1 { font:800 72px/1.15 'Pretendard'; color:#F4F2EE; }
.gl .card .gt2 { margin-top:10px; font:500 28px 'IBM Plex Mono','Pretendard',monospace; color:#7D838C; }
.gl .card .gt3 { margin-top:36px; font:600 36px/1.45 'Pretendard'; color:#D3D0CA; }
.gl .card .gt4 { margin-top:30px; }
"""

TRACK_LABELS = ["같은 글\n두 번", "실패\n반복", "시간대", "영원히\n기다림", "code 190", "개인\n계정", "사라진\n메뉴", "동시\n실행", "조용한\n실패"]
TRACK_GROUPS = [(1, 0, 3, "테스트 안에서 · 4"), (2, 4, 6, "진짜 서버 앞에서 · 3"), (3, 7, 8, "혼자 돌게 하기 · 2")]

WARN = []


def esc(text):
    return html.escape(text, quote=False)


def px_width(text, latin=15.6, wide=26.0):
    return sum(wide if ord(ch) > 0x1100 else latin for ch in text)


class Scene:
    def __init__(self, sc):
        self.sc = sc
        self.sid = sc["id"]
        self.t = TIMINGS[self.sid]
        self.dur = self.t["duration"]
        self.els = {e["id"]: e for e in sc["els"]}
        self.js = []
        self.hidden_el = []    # 요소: opacity 0, y 14
        self.hidden_op = []    # 줄·강조·추가 줄: opacity 0
        self.lit = {}          # 요소별 강조 중인 줄
        self.step = None
        self.card = None
        cues = [c for b in sc["beats"] for c in b[1]]
        self.diff_animated = {c.split()[1] for c in cues if c.startswith("diff ")}
        self.item_animated = {c.split()[1] for c in cues if c.startswith("item ")}
        self.part_animated = {c.split()[1].split("-")[0][1:] for c in cues
                              if c.startswith("show") and "@" in c for _ in [0]}
        self.part_animated = set()
        for c in cues:
            for tok in c.split()[1:]:
                if tok.startswith("@"):
                    self.part_animated.add(tok[1:].split("-")[0])

    def sel(self, name):
        if name.startswith("@"):
            return f"#{self.sid}-{name[1:]}"
        return f"#{self.sid}-{name}"

    # ---------------------------------------------------------------- 요소
    def box_style(self, box):
        x, y, w, h = box
        return f"left:{x}px; top:{y}px; width:{w}px; height:{h}px;"

    def r_lines(self, e):
        out = []
        anim = e["id"] in self.diff_animated
        maxw = e["box"][2] - 70
        for i, raw in enumerate(e["lines"]):
            cls, text = "", raw
            if len(raw) > 1 and raw[1] == "|" and raw[0] in "+-rgdy":
                cls = {"+": "add", "-": "del", "r": "r", "g": "g", "d": "d", "y": "y"}[raw[0]]
                text = raw[2:]
            if px_width(text) > maxw:
                WARN.append(f"{self.sid}/{e['id']} line {i} is {px_width(text):.0f}px > {maxw}px: {text[:50]}")
            lid = f"{self.sid}-{e['id']}-l{i}"
            gt = '<span class="gt">+</span>' if cls == "add" else ""
            dm = ('<span class="dm" id="%s-dm"><span class="gt">-</span><span class="st"></span></span>' % lid) if cls == "del" else ""
            out.append(f'<div class="ln {cls}" id="{lid}"><span class="mk"></span>{dm}{gt}<span class="tx">{esc(text) or " "}</span></div>')
            self.hidden_op.append(f"#{lid} .mk")
            if cls == "add" and anim:
                self.hidden_op.append(f"#{lid}")
            if cls == "del" and anim:
                self.hidden_op.append(f"#{lid}-dm")
        return "".join(out)

    def r_win(self, e):
        title = e.get("title", "터미널")
        x, y, w, h = e["box"]
        box = (x, y, w, min(h, 46 + 28 + 38 * len(e["lines"]) + 2))
        return (f'<div class="el win" id="{self.sid}-{e["id"]}" style="{self.box_style(box)}">'
                f'<div class="bar" data-layout-ignore><i></i><i></i><i></i><b>{esc(title)}</b></div>'
                f'<div class="body">{self.r_lines(e)}</div></div>')

    def r_big(self, e):
        sub = f'<div class="bs">{esc(e["sub"])}</div>' if e.get("sub") else ""
        return (f'<div class="el big" id="{self.sid}-{e["id"]}" style="{self.box_style(e["box"])}">'
                f'<div class="bt" style="font-size:{e["size"]}px">{esc(e["text"])}</div>{sub}</div>')

    def r_flow(self, e):
        vertical = e["box"][2] < 900
        parts = []
        for i, (t, s) in enumerate(e["items"]):
            if i:
                parts.append(f'<div class="fa" id="{self.sid}-{e["id"]}-a{i - 1}">{"↓" if vertical else "→"}</div>')
            parts.append(f'<div class="fi" id="{self.sid}-{e["id"]}-i{i}"><div class="ft">{esc(t)}</div>'
                         f'<div class="fs">{esc(s)}</div></div>')
            if e["id"] in self.item_animated:
                self.hidden_el.append(f"#{self.sid}-{e['id']}-i{i}")
                if i:
                    self.hidden_el.append(f"#{self.sid}-{e['id']}-a{i - 1}")
        return (f'<div class="el flow{" v" if vertical else ""}" id="{self.sid}-{e["id"]}" '
                f'style="{self.box_style(e["box"])}">{"".join(parts)}</div>')

    def r_html(self, e):
        inner = e["html"].replace('id="@', f'id="{self.sid}-')
        if e["id"] in self.part_animated:
            import re
            for pid in re.findall(r'class="rv[^"]*" id="([^"]+)"', inner):
                self.hidden_el.append(f"#{pid}")
        return f'<div class="el" id="{self.sid}-{e["id"]}" style="{self.box_style(e["box"])}">{inner}</div>'

    def r_img(self, e):
        masks = "".join(f'<div class="mask" style="left:{x*100:.1f}%; top:{y*100:.1f}%; width:{w*100:.1f}%; height:{h*100:.1f}%;"></div>'
                        for x, y, w, h in e["masks"])
        return (f'<div class="el shot" id="{self.sid}-{e["id"]}" style="{self.box_style(e["box"])}">'
                f'<img src="{e["src"]}" alt="">{masks}</div>')

    def r_lesson(self, e):
        ch = self.sc.get("chapter")
        cap = f'실패 {ch} · {self.sc["title"].split(" · ", 1)[-1]}' if ch else ""
        return (f'<div class="lesson" id="{self.sid}-lesson"><div class="lk">교훈</div>'
                f'<div class="lt">{esc(e["text"]).replace(chr(10), "<br>")}</div><div class="lc">{esc(cap)}</div></div>')

    def r_track(self, e):
        x, y, w, h = e["box"]
        step = (w - 180) / 8
        parts = [f'<div class="line" id="{self.sid}-trk-line"></div>']
        for g, a, b, label in TRACK_GROUPS:
            left = 90 + a * step - 80
            width = (b - a) * step + 160
            parts.append(f'<div class="grp" id="{self.sid}-trk-g{g}" style="--g:{SEC[g]}; left:{left:.0f}px; width:{width:.0f}px;">'
                         f'{esc(label)}</div>')
            self.hidden_el.append(f"#{self.sid}-trk-g{g}")
            for i in range(a, b + 1):
                lb = esc(TRACK_LABELS[i]).replace("\n", "<br>")
                parts.append(f'<div class="node" id="{self.sid}-trk-n{i + 1}" style="--g:{SEC[g]}; left:{90 + i * step:.0f}px;">'
                             f'<div class="c">{i + 1}</div><div class="lb">{lb}</div></div>')
                self.hidden_el.append(f"#{self.sid}-trk-n{i + 1}")
        return (f'<div class="el trk" id="{self.sid}-{e["id"]}" style="{self.box_style(e["box"])}">{"".join(parts)}</div>')

    def r_gloss(self, e):
        lst, cards = [], []
        for i, (term, sub, d, tag) in enumerate(e["items"]):
            lst.append(f'<div id="{self.sid}-{e["id"]}-t{i}">{esc(term)}</div>')
            cards.append(f'<div class="card" id="{self.sid}-{e["id"]}-c{i}"><div class="gt1">{esc(term)}</div>'
                         f'<div class="gt2">{esc(sub)}</div><div class="gt3">{esc(d)}</div>'
                         f'<div class="gt4"><span class="chip">{esc(tag)}</span></div></div>')
            self.hidden_el.append(f"#{self.sid}-{e['id']}-c{i}")
        return (f'<div class="el gl" id="{self.sid}-{e["id"]}" style="{self.box_style(e["box"])}">'
                f'<div class="list">{"".join(lst)}</div>{"".join(cards)}</div>')

    def render_el(self, e):
        self.hidden_el.append(f"#{self.sid}-{e['id']}")
        kind = e["kind"]
        if kind in ("term", "code"):
            for i in range(len(e["lines"])):
                self.hidden_op.append(f"#{self.sid}-{e['id']}-l{i} .tx")
            return self.r_win(e)
        return {"big": self.r_big, "flow": self.r_flow, "html": self.r_html, "img": self.r_img,
                "lesson": self.r_lesson, "track": self.r_track, "gloss": self.r_gloss}[kind](e)

    # ---------------------------------------------------------------- 큐
    def at(self, t):
        return f"{max(0.05, min(t, self.dur - 0.4)):.3f}"

    def cue(self, text, t0):
        toks = text.split()
        action, args = toks[0], []
        delay, stagger = 0.0, 0.0
        for tok in toks[1:]:
            if tok.startswith("+"):
                delay = float(tok[1:])
            elif tok.startswith("~"):
                stagger = float(tok[1:])
            else:
                args.append(tok)
        t = t0 + delay
        js = self.js
        if action == "show" and "lesson" in args:
            others = [f"#{self.sid}-{k}" for k in self.els if k != "lesson"]
            js.append(f'tl.to({json.dumps(others)}, {{{HIDE}}}, {self.at(t)});')
        if action == "show":
            for j, name in enumerate(args):
                tt = t + j * stagger
                js.append(f'tl.to("{self.sel(name)}", {{{REVEAL}}}, {self.at(tt)});')
                e = self.els.get(name)
                if e and e["kind"] in ("term", "code"):
                    lines = [f"#{self.sid}-{name}-l{i} .tx" for i in range(len(e["lines"]))]
                    js.append(f'tl.to({json.dumps(lines)}, {{opacity:1, duration:0.25, stagger:0.035}}, {self.at(tt + 0.12)});')
                    adds = [f"#{self.sid}-{name}-l{i}" for i, l in enumerate(e["lines"]) if l.startswith("+|")]
                    if adds and name not in self.diff_animated:
                        pass
                if e and e["kind"] == "flow" and name not in self.item_animated:
                    pass
        elif action == "hide":
            for name in args:
                js.append(f'tl.to("{self.sel(name)}", {{{HIDE}}}, {self.at(t)});')
        elif action == "hl":
            name, idx = args[0], {int(a) for a in args[1:]}
            prev = self.lit.get(name, set())
            off = [f"#{self.sid}-{name}-l{i} .mk" for i in sorted(prev - idx)]
            on = [f"#{self.sid}-{name}-l{i} .mk" for i in sorted(idx - prev)]
            if off:
                js.append(f'tl.to({json.dumps(off)}, {{opacity:0, duration:0.25}}, {self.at(t)});')
            if on:
                js.append(f'tl.to({json.dumps(on)}, {{opacity:1, duration:0.3, ease:"power2.out"}}, {self.at(t)});')
            self.lit[name] = idx
        elif action == "diff":
            name = args[0]
            e = self.els[name]
            k = 0
            for i, l in enumerate(e["lines"]):
                lid = f"#{self.sid}-{name}-l{i}"
                if l.startswith("-|"):
                    js.append(f'tl.to("{lid}-dm", {{opacity:1, duration:0.35}}, {self.at(t + k * 0.22)});')
                    js.append(f'tl.to("{lid} .tx", {{color:"#8E8A84", duration:0.35}}, {self.at(t + k * 0.22)});')
                    k += 1
            for i, l in enumerate(e["lines"]):
                if l.startswith("+|"):
                    js.append(f'tl.to("#{self.sid}-{name}-l{i}", {{opacity:1, duration:0.35, ease:"power2.out"}}, {self.at(t + k * 0.22)});')
                    k += 1
        elif action == "item":
            name, idx = args[0], [int(a) for a in args[1:]]
            for j, i in enumerate(idx):
                tt = t + j * stagger
                targets = [f"#{self.sid}-{name}-i{i}"] + ([f"#{self.sid}-{name}-a{i - 1}"] if i else [])
                js.append(f'tl.to({json.dumps(targets)}, {{{REVEAL}}}, {self.at(tt)});')
        elif action == "step":
            k = int(args[0])
            col = SEC[self.sc["group"]]
            if self.step is not None:
                js.append(f'tl.to("#{self.sid}-st{self.step}", {{color:"#C9CDD3", backgroundColor:"rgba(0,0,0,0)", borderColor:"#5E6570", duration:0.3}}, {self.at(t)});')
            js.append(f'tl.to("#{self.sid}-st{k}", {{color:"#0F1114", backgroundColor:"{col}", borderColor:"{col}", duration:0.3}}, {self.at(t)});')
            self.step = k
        elif action == "card":
            name, k = args[0], int(args[1])
            if self.card is not None:
                js.append(f'tl.to("#{self.sid}-{name}-c{self.card}", {{{HIDE}}}, {self.at(t)});')
                js.append(f'tl.to("#{self.sid}-{name}-t{self.card}", {{color:"#8B929C", borderLeftColor:"#2C3139", duration:0.3}}, {self.at(t)});')
            js.append(f'tl.to("#{self.sid}-{name}-c{k}", {{{REVEAL}}}, {self.at(t + 0.35)});')
            js.append(f'tl.to("#{self.sid}-{name}-t{k}", {{color:"#F4F2EE", borderLeftColor:"#4CC38A", duration:0.3}}, {self.at(t)});')
            self.card = k
        else:
            raise ValueError(f"{self.sid}: unknown cue {text}")

    # ---------------------------------------------------------------- 머리글
    def header(self):
        sc = self.sc
        col = SEC[sc["group"]]
        out = [f'<div class="hsec" style="color:{col}">{esc(sc["section"])}</div>',
               f'<div class="htitle">{esc(sc["title"])}</div>']
        ch = sc.get("chapter")
        done = {"post": 7, "recap": 9, "words": 9}.get(self.sid, (ch - 1) if ch else None)
        if done is not None:
            dots = "".join(f'<i class="{"cur" if ch == i else ("done" if i <= done else "")}"></i>' for i in range(1, 10))
            out.append(f'<div class="prog" style="--sec:{col}">{dots}</div>')
        if ch:
            names = ["증상", "원인", "테스트", "수정", "교훈"]
            out.append('<div class="steps" data-layout-ignore>' + "".join(f'<span id="{self.sid}-st{i}">{n}</span>' for i, n in enumerate(names)) + "</div>")
        return "".join(out)

    def build(self):
        body = "".join(self.render_el(e) for e in self.sc["els"])
        for i, beat in enumerate(self.sc["beats"]):
            t0 = self.t["sentences"][i]["start"]
            for c in beat[1]:
                self.cue(c, t0)
        st = f"#{self.sid}-stage"
        init = []
        if self.hidden_el:
            init.append(f"gsap.set({json.dumps(self.hidden_el)}, {{opacity:0, y:14}});")
        if self.hidden_op:
            init.append(f"gsap.set({json.dumps(self.hidden_op)}, {{opacity:0}});")
        fade = [f'tl.to("{st}", {{opacity:0, duration:0.35, ease:"power1.in"}}, {self.dur - 0.4:.3f});']
        if self.sid != script.SCENES[0]["id"]:
            init.append(f'gsap.set("{st}", {{opacity:0}});')
            fade.insert(0, f'tl.to("{st}", {{opacity:1, duration:0.35, ease:"power1.out"}}, 0);')
        return f"""<template>
  <style>{FONTS}{CSS}</style>
  <div id="root" data-composition-id="{self.sid}" data-width="1920" data-height="1080">
    <div class="stage" id="{self.sid}-stage">{self.header()}{body}</div>
  </div>
  <script>
    {chr(10).join("    " + l for l in init).strip()}
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join("    " + l for l in fade + self.js)}
    window.__timelines["{self.sid}"] = tl;
  </script>
</template>
"""


# -------------------------------------------------------------------- 말자막
def chunks(text, limit=30):
    words, out, cur = text.split(" "), [], ""
    for w in words:
        nxt = (cur + " " + w).strip()
        if cur and len(nxt) > limit:
            out.append(cur)
            cur = w
        else:
            cur = nxt
        if cur.endswith((",", ".", "?")) and len(cur) >= 14:
            out.append(cur)
            cur = ""
    if cur:
        out.append(cur)
    return out


def caption_parts(text):
    """tts.parts와 같은 규칙으로 마침표마다 나눈다 (조각마다 실제 음성 구간이 있다)."""
    out, cur = [], ""
    for i, ch in enumerate(text):
        cur += ch
        if ch in ".?" and (i + 1 == len(text) or text[i + 1] == " ") and not cur.strip()[:-1].replace(",", "").isdigit():
            out.append(cur.strip())
            cur = ""
    if cur.strip():
        out.append(cur.strip())
    return out


def build_captions(starts):
    groups = []
    for sc in script.SCENES:
        base = starts[sc["id"]]
        for beat, s in zip(sc["beats"], TIMINGS[sc["id"]]["sentences"]):
            pieces = caption_parts(beat[0])
            spans = s["parts"]
            if len(pieces) != len(spans):  # 읽는 문장과 자막 문장의 마침표 수가 다르면 문장 전체로 나눈다
                pieces, spans = [beat[0]], [[s["start"], s["end"]]]
            for piece, (a, b) in zip(pieces, spans):
                cs = chunks(piece)
                total = sum(len(c.replace(" ", "")) for c in cs)
                t = a
                for c in cs:
                    d = (b - a) * len(c.replace(" ", "")) / total
                    groups.append((c, base + t, base + t + d))
                    t += d
    # 다음 조각이 나오기 전까지 조금 더 남겨 둔다 (최대 0.3초)
    out = []
    for i, (c, a, b) in enumerate(groups):
        nxt = groups[i + 1][1] if i + 1 < len(groups) else b + 0.3
        out.append((c, a - 0.05, min(b + 0.3, nxt - 0.08)))
    divs, js = [], []
    for i, (c, a, b) in enumerate(out):
        divs.append(f'<div class="cg" id="cap{i}"><span>{esc(c)}</span></div>')
        js.append(f'tl.set("#cap{i}", {{opacity:1, visibility:"visible"}}, {a:.3f}); '
                  f'tl.set("#cap{i}", {{opacity:0, visibility:"hidden"}}, {b:.3f});')
    total = sum(TIMINGS[sc["id"]]["duration"] for sc in script.SCENES)
    return f"""<template>
  <style>{FONTS}
#root {{ position:absolute; inset:0; overflow:visible; font-family:'Pretendard',sans-serif; }}
.cg {{ position:absolute; left:0; right:0; bottom:110px; text-align:center; }}
.cg span {{ display:inline-block; max-width:1536px; padding:12px 30px; border-radius:14px; background:rgba(8,9,11,0.78);
  font:600 40px/1.4 'Pretendard'; color:#F4F2EE; letter-spacing:-0.005em; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1920" data-height="1080">
    {"".join(divs)}
  </div>
  <script>
    gsap.set(".cg", {{ opacity: 0, visibility: "hidden" }});
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join("    " + l for l in js).strip()}
    tl.set({{}}, {{}}, {total:.3f});
    window.__timelines["captions"] = tl;
  </script>
</template>
""", len(out)


def main():
    comp = VIDEO / "compositions"
    for old in comp.glob("*.html"):
        old.unlink()
    starts, t = {}, 0.0
    hosts, audios = [], []
    for sc in script.SCENES:
        sid = sc["id"]
        dur = TIMINGS[sid]["duration"]
        starts[sid] = t
        (comp / f"{sid}.html").write_text(Scene(sc).build(), encoding="utf-8")
        hosts.append(f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" '
                     f'data-start="{t:.3f}" data-duration="{dur:.3f}" data-track-index="1" data-track-kind="graphics" '
                     f'data-width="1920" data-height="1080" style="z-index:10;"></div>')
        audios.append(f'      <audio id="vo-{sid}" src="assets/voice/{sid}.mp3" data-start="{t:.3f}" data-duration="{dur:.3f}" '
                      f'data-media-start="0" data-volume="1" data-track-index="20"></audio>')
        t += dur
    total = t
    cap_html, n_caps = build_captions(starts)
    (comp / "captions.html").write_text(cap_html, encoding="utf-8")
    x, y, w, h = PANEL
    index = f"""<!doctype html>
<html lang="ko" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #0F1114; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #0F1114; }}
      #panel {{ position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; border-radius: 28px;
        background: #181B20; border: 1px solid #262A31; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total:.3f}" data-width="1920" data-height="1080">
      <div id="panel"></div>
{chr(10).join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0"
        data-duration="{total:.3f}" data-track-index="2" data-track-kind="captions" data-width="1920" data-height="1080" style="z-index:50;"></div>
{chr(10).join(audios)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }}).set({{}}, {{}}, {total:.3f});
    </script>
  </body>
</html>
"""
    (VIDEO / "index.html").write_text(index, encoding="utf-8")
    print(f"{len(script.SCENES)} scenes, {n_caps} caption groups, {total:.1f}s ({int(total // 60)}m {total % 60:.0f}s)")
    for sc in script.SCENES:
        print(f"  {sc['id']:6} start {starts[sc['id']]:7.2f}  dur {TIMINGS[sc['id']]['duration']:6.2f}")
    for w_ in WARN:
        print("WARN", w_)


if __name__ == "__main__":
    main()
