"""v2 발표용 영상의 대본과 화면 큐.

장면마다:
- els: 화면에 나오는 요소. 처음에는 모두 숨어 있고 큐로 나타난다.
- beats: 내레이션 문장 하나씩. (자막 문장, 큐 목록[, 읽을 문장]).
  읽을 문장이 따로 있으면 TTS는 그 문장을 읽고, 자막은 첫 번째 문장을 보여 준다.

큐 문법: "동작 대상… [+지연초] [~간격초]"
  show / hide       요소(또는 @부분)를 나타내거나 숨긴다
  hl 요소 줄번호…    터미널·코드의 줄을 노란 띠로 강조한다 (이전 강조는 꺼짐)
  diff 요소          코드의 +/- 줄을 드러낸다
  item 요소 번호…     흐름도의 칸을 하나씩 드러낸다
  step 번호          머리글의 다섯 칸(증상·원인·테스트·수정·교훈) 중 지금 칸

값은 devlog S01~S16과 captures/의 원문에서만 가져온다. 날짜는 화면에서 '…'로 가린다.
"""

VOICE = "ko-KR-InJoonNeural"
RATE = "+10%"

# 패널 안쪽 기본 상자 (x, y, w, h)
FULL = (128, 200, 1664, 600)
L = (128, 200, 920, 600)
R = (1080, 200, 712, 600)
L2 = (128, 200, 712, 600)
R2 = (872, 200, 920, 600)


def T(eid, lines, box, title="터미널"):
    return dict(kind="term", id=eid, lines=lines, box=box, title=title)


def C(eid, lines, box, title):
    return dict(kind="code", id=eid, lines=lines, box=box, title=title)


def H(eid, html, box):
    return dict(kind="html", id=eid, html=html, box=box)


def B(eid, text, box, size=64, sub=None):
    return dict(kind="big", id=eid, text=text, box=box, size=size, sub=sub)


def F(eid, items, box):
    return dict(kind="flow", id=eid, items=items, box=box)


def I(eid, src, box, masks=()):
    return dict(kind="img", id=eid, src=src, box=box, masks=masks)


def LESSON(text):
    return dict(kind="lesson", id="lesson", text=text)


S1 = "1구간 · 테스트 안에서"
S2 = "2구간 · 진짜 서버 앞에서"
S3 = "3구간 · 혼자 돌게 하기"

SCENES = [
    # ------------------------------------------------------------------ 들어가며
    dict(
        id="open", section="들어가며", title="인스타 자동 포스팅", chapter=None, group=0,
        els=[
            I("post", "assets/img/post-screen.png", (200, 214, 410, 572),
              masks=[(0.335, 0.035, 0.09, 0.04)]),
            T("run", ["d|$ uv run autopost queue.json",
                      "g|first-post: posted (18233985166331147)",
                      "d|exit 0"], (700, 250, 1060, 222)),
            B("nine", "그 전에, 아홉 번 틀렸습니다", (700, 520, 1060, 200), size=60),
            H("s1", '<div class="box sit"><div class="k">이런 적 있으신가요</div>'
                    '<div class="t">테스트는 전부 통과했는데<br>실제로 돌리니 안 된다</div></div>',
              (128, 230, 812, 300)),
            H("s2", '<div class="box sit"><div class="k">아니면 이런 적은요</div>'
                    '<div class="t">내 컴퓨터에선 잘 돌던 코드가<br>서버에선 이상하게 움직인다</div></div>',
              (980, 230, 812, 300)),
            B("q", "실패는 어디서, 얼마나 일찍 겪어야 할까?", (128, 590, 1664, 170), size=56),
        ],
        beats=[
            ("이 게시물은 제가 직접 올리지 않았습니다.", ["show post"]),
            ("제가 만든 프로그램이, 예약해 둔 시각에 올렸습니다.", ["show run +0.6"]),
            ("그리고 이 첫 실제 게시는 한 번에 성공했습니다.", ["hl run 1 +1.2"]),
            ("운이 좋아서가 아닙니다. 그 전에 아홉 번 틀렸기 때문입니다.", ["show nine +1.4"]),
            ("테스트는 전부 통과했는데, 실제로 돌려 보니 안 되는 경험, 다들 있으실 겁니다.", ["hide post run nine", "show s1 +0.4"]),
            ("내 컴퓨터에선 잘 돌던 코드가, 서버에서 이상하게 움직이는 경우도요.", ["show s2"]),
            ("오늘은 인스타그램 자동 포스팅을 만들며 겪은 아홉 번의 실패를, 하나씩 해부해 보겠습니다.", []),
            ("질문은 하나입니다. 실패는 어디서, 얼마나 일찍 겪어야 할까요?", ["show q +1.2"]),
        ],
    ),
    # ------------------------------------------------------------------ 순서
    dict(
        id="map", section="오늘의 순서", title="세 구간, 아홉 번의 실패", chapter=None, group=0,
        els=[
            dict(kind="track", id="trk", box=(128, 220, 1664, 330)),
            F("steps", [("증상", "무엇이 보였나"), ("원인", "왜 그랬나"), ("테스트", "어떻게 잡았나"),
                        ("수정", "무엇을 바꿨나"), ("교훈", "한 문장")], (128, 600, 1664, 190)),
        ],
        beats=[
            ("순서는 세 구간으로 나눴습니다.", ["show trk"]),
            ("첫째, 테스트 안에서 잡은 실패 네 개입니다.", ["show @trk-g1", "show @trk-n1 @trk-n2 @trk-n3 @trk-n4 +0.6 ~0.25"]),
            ("둘째, 진짜 서버 앞에서 만난 실패 세 개입니다.",
             ["show @trk-g2", "show @trk-n5 @trk-n6 @trk-n7 +0.6 ~0.25"]),
            ("셋째, 혼자 돌게 하면서 만난 실패 두 개입니다.",
             ["show @trk-g3", "show @trk-n8 @trk-n9 +0.6 ~0.25"]),
            ("실패마다 같은 순서로 보겠습니다. 증상, 원인, 테스트, 수정, 그리고 한 문장짜리 교훈입니다.",
             ["show steps", "item steps 0 1 2 3 4 +2.2 ~0.75"]),
            ("노트를 하신다면, 이 다섯 칸을 그려 두시면 됩니다.", []),
        ],
    ),
    # ------------------------------------------------------------------ 무엇을 만들었나
    dict(
        id="base", section="무엇을 만들었나", title="예약 큐와 스케줄러", chapter=None, group=0,
        els=[
            T("empty", ["d|$ git log", "r|fatal: 현재 'main' 브랜치에 아직 아무 커밋도 없습니다"],
              (128, 230, 920, 190)),
            H("fact", '<div class="box fact"><div class="k">처음 배운 사실</div>'
                      '<div class="t">인스타그램은 글만 올릴 수 없다</div>'
                      '<div class="rv f2" id="@fact-2"><span class="chip">사진 필수</span>'
                      '<span class="chip">사진은 파일이 아니라 공개 URL로</span></div></div>',
              (128, 470, 1664, 300)),
            C("queue", ['[',
                        '  {',
                        '    "id": "first-post",',
                        '    "image_url": "https://fastly.picsum.photos/…",',
                        '    "caption": "자동으로 올라간 첫 번째 글 #autopost",',
                        '    "scheduled_at": "…T00:00:00+09:00"',
                        '  }',
                        ']'], L, "queue.json"),
            F("loop", [("일정 간격", "스케줄러가 깨어남"), ("queue.json", "큐를 읽음"),
                       ("예약 시각 지남?", "scheduled_at <= now"), ("인스타그램", "게시")],
              (1080, 200, 712, 600)),
            T("red", ["d|collected 0 items / 1 error",
                      "ImportError while importing test module 'tests/test_run_due.py'.",
                      "r|E   ModuleNotFoundError: No module named 'autopost.scheduler'",
                      "r|=============================== 1 error in 0.06s ==============================="],
              (128, 220, 1664, 250)),
            T("green", ["tests/test_run_due.py .                                                  [100%]",
                        "g|============================== 1 passed in 0.02s =============================="],
              (128, 480, 1664, 160)),
            C("fake", ['class FakePublisher:',
                       '    """실제 인스타그램 대신 게시 요청을 기록하는 가짜 게시기."""',
                       '',
                       '    def __init__(self):',
                       '        self.published = []',
                       '',
                       '    def publish(self, image_url, caption):',
                       '        self.published.append((image_url, caption))',
                       '        return f"media-{len(self.published)}"'], FULL, "tests/test_run_due.py"),
        ],
        beats=[
            ("먼저 무엇을 만들었는지부터 보겠습니다.", ["show empty"]),
            ("시작은 빈 저장소였습니다. 커밋이 하나도 없었습니다.", ["hl empty 1 +1.0"]),
            ("목표는 미리 써 둔 글을, 정해진 시각에 인스타그램에 자동으로 올리는 것입니다.", []),
            ("그런데 인스타그램은 글만 올릴 수 없습니다.", ["show fact +0.6"]),
            ("사진이 꼭 있어야 하고, 사진도 파일이 아니라 공개된 URL로 받습니다.", ["show @fact-2 +0.6"]),
            ("그래서 큐의 글 하나는 이렇게 생겼습니다. 이미지 주소, 캡션, 예약 시각입니다.",
             ["hide empty fact", "show queue +0.3", "hl queue 3 +2.8", "hl queue 4 +3.6", "hl queue 5 +4.4"]),
            ("스케줄러는 일정한 간격으로 깨어나서 이 큐를 읽고, 예약 시각이 지난 글을 올립니다.",
             ["show loop", "item loop 0 1 2 3 +0.4 ~0.9"]),
            ("이 스케줄러는 테스트부터 만들었습니다. 아직 없는 코드를 부르니, 당연히 빨간불입니다.",
             ["hide queue loop", "show red +0.3", "hl red 2 +3.0"]),
            ("그다음에 코드를 써서 초록불로 바꿨습니다.", ["show green", "hl green 1 +0.8"]),
            ("테스트에서는 진짜 인스타그램 대신, 요청을 기록만 하는 가짜 게시기를 씁니다.",
             ["hide red green", "show fake +0.3", "hl fake 7 +3.5"]),
            ("오늘 나올 실패 대부분이, 이 가짜 앞에서 먼저 드러났습니다.", []),
        ],
    ),
    # ------------------------------------------------------------------ 실패 1
    dict(
        id="f1", section=S1, title="실패 1 · 같은 글이 두 번 올라갔다", chapter=1, group=1,
        els=[
            T("red", ["tests/test_run_due.py .F                                                 [100%]",
                      "    def test_running_twice_does_not_post_the_same_item_again(tmp_path):",
                      "        publisher = FakePublisher()",
                      "        run_due(queue, publisher, NOW)",
                      "        run_due(queue, publisher, NOW)",
                      ">       assert len(publisher.published) == 1",
                      "r|E       AssertionError: assert 2 == 1",
                      "r|FAILED tests/test_run_due.py::test_running_twice_does_not_post_the_same_item_again",
                      "r|========================= 1 failed, 1 passed in 0.03s ========================="],
              FULL, "pytest"),
            C("cause", ['def run_due(queue_path, publisher, now):',
                        '    posts = json.loads(queue_path.read_text(encoding="utf-8"))',
                        '    for post in posts:',
                        '        if datetime.fromisoformat(post["scheduled_at"]) <= now:',
                        '            publisher.publish(post["image_url"], post["caption"])'],
              (128, 200, 1664, 330), "src/autopost/scheduler.py"),
            H("runs", '<div class="runs">'
                      '<div class="rv row" id="@runs-1"><span class="chip">실행 1</span><span class="arr">→</span>'
                      '<span class="post ok">게시 · 첫 자동 포스팅</span></div>'
                      '<div class="rv row" id="@runs-2"><span class="chip">실행 2</span><span class="arr">→</span>'
                      '<span class="post bad">또 게시 · 첫 자동 포스팅</span></div></div>',
              (128, 560, 1664, 230)),
            C("test", ['def test_running_twice_does_not_post_the_same_item_again(tmp_path):',
                       '    write_queue(queue, [{ "id": "first", … }])',
                       '    publisher = FakePublisher()',
                       '',
                       '    run_due(queue, publisher, NOW)',
                       '    run_due(queue, publisher, NOW)',
                       '',
                       '    assert len(publisher.published) == 1'],
              (128, 200, 1664, 400), "tests/test_run_due.py"),
            C("fix", ['    for post in posts:',
                      '+|        if post.get("status") == "posted":',
                      '+|            continue',
                      '        if datetime.fromisoformat(post["scheduled_at"]) <= now:',
                      '            post["media_id"] = publisher.publish(post["image_url"], post["caption"])',
                      '+|            post["status"] = "posted"'],
              (128, 200, 1664, 320), "src/autopost/scheduler.py"),
            T("green", ["tests/test_run_due.py ..                       [100%]",
                        "g|=================== 2 passed in 0.02s ==================="],
              (128, 540, 1040, 170)),
            H("word", '<div class="box word"><div class="k">오늘 나온 말</div><div class="t">멱등성</div>'
                      '<div class="d">몇 번을 실행해도 결과가 같은 성질</div></div>', (1200, 530, 592, 260)),
            LESSON("자동으로 반복되는 코드는, 두 번 실행돼도 안전해야 한다"),
        ],
        beats=[
            ("첫 번째 실패입니다. 같은 글이 두 번 올라갔습니다.", ["step 0", "show red +0.4"]),
            ("증상입니다. 스케줄러를 두 번 연달아 돌렸더니, 게시 요청이 두 번 나갔습니다.",
             ["hl red 3 4 +1.5", "hl red 6 +4.0"]),
            ("기대한 값은 1, 실제 값은 2입니다.", []),
            ("원인은 이 조건 하나입니다. 예약 시각이 지났으면 올린다.",
             ["step 1", "hide red", "show cause +0.3", "hl cause 3 +2.2"]),
            ("스케줄러는 정해진 간격마다 같은 큐를 처음부터 다시 읽습니다.", ["show runs", "show @runs-1 +0.8"]),
            ("이미 올린 글도 예약 시각은 여전히 지나 있으니, 다음 실행에서 또 올라갑니다.",
             ["show @runs-2 +2.4"]),
            ("테스트는 이 상황 그대로입니다. 스케줄러를 두 번 부르고, 게시된 글이 하나인지 확인합니다.",
             ["step 2", "hide cause runs", "show test +0.3", "hl test 4 5 +2.6", "hl test 7 +4.4"]),
            ("수정은 간단합니다. 올린 글에는 posted라는 상태를 적고, 그 상태인 글은 건너뜁니다.",
             ["step 3", "hide test", "show fix +0.3", "diff fix +1.2"], "수정은 간단합니다. 올린 글에는 포스티드라는 상태를 적고, 그 상태인 글은 건너뜁니다."),
            ("이렇게 몇 번을 실행해도 결과가 같은 성질을, 멱등성이라고 합니다.",
             ["show green", "show word +1.8"]),
            ("교훈입니다. 자동으로 반복되는 코드는, 두 번 실행돼도 안전해야 합니다.", ["step 4", "show lesson"]),
        ],
    ),
    # ------------------------------------------------------------------ 실패 2
    dict(
        id="f2", section=S1, title="실패 2 · 실패한 글을 계속 다시 보냈다", chapter=2, group=1,
        els=[
            H("rej", '<div class="box rej"><div class="k">깨진 이미지 주소를 보내면</div>'
                     '<div class="t bad mono">Media download has failed</div></div>', (128, 220, 1664, 200)),
            C("rejq", ['{ "id": "broken",',
                       '  "image_url": "https://example.com/missing.jpg",',
                       '  "status": "failed",',
                       '  "error": "Media download has failed" }'], (128, 450, 1664, 250), "queue.json"),
            C("cause", ['    for post in posts:',
                        '        if post.get("status") == "posted":',
                        '            continue',
                        '        …  # 예약 시각이 지났으면 게시'], (128, 200, 920, 260), "src/autopost/scheduler.py"),
            H("count", '<div class="box count"><div class="k">스케줄러가 15분마다 돌면</div>'
                       '<div class="n">96<span>번</span></div><div class="d">깨진 글 하나가 하루에 받는 같은 거절</div></div>',
              (1080, 200, 712, 420)),
            T("red", ["tests/test_run_due.py ...F.                                              [100%]",
                      "    def test_failed_post_is_not_retried_on_the_next_run(tmp_path):",
                      '        publisher = RejectingPublisher("https://example.com/missing.jpg", "Media download has failed")',
                      "        run_due(queue, publisher, NOW)",
                      "        publisher.rejected_url = None",
                      "        run_due(queue, publisher, NOW)",
                      ">       assert publisher.published == []",
                      "r|E         Left contains one more item: ('https://example.com/missing.jpg', '이미지가 없는 글')",
                      "r|========================= 1 failed, 4 passed in 0.03s ========================="],
              FULL, "pytest"),
            C("fix", ['    for post in posts:',
                      '-|        if post.get("status") == "posted":',
                      '+|        if post.get("status") in ("posted", "failed"):',
                      '            continue'], (128, 200, 1664, 250), "src/autopost/scheduler.py"),
            C("fake", ['class RejectingPublisher(FakePublisher):',
                       '    """특정 이미지 URL은 인스타그램이 거절하는 가짜 게시기."""',
                       '',
                       '    def __init__(self, rejected_url, message):',
                       '        super().__init__()',
                       '        self.rejected_url = rejected_url',
                       '        self.message = message',
                       '',
                       '    def publish(self, image_url, caption):',
                       '        if image_url == self.rejected_url:',
                       '            raise PublishError(self.message)',
                       '        return super().publish(image_url, caption)'], FULL, "tests/test_run_due.py"),
            LESSON("실패를 반복하는 자동화는, 자동화가 아니라 스팸이다"),
        ],
        beats=[
            ("두 번째 실패입니다. 실패한 글을 계속 다시 보냈습니다.", ["step 0"]),
            ("이미지 주소가 깨진 글은, 인스타그램이 Media download has failed라는 에러로 거절합니다.",
             ["show rej +0.5"]),
            ("에러는 큐에 기록되고, 스케줄러는 다음 글로 넘어갑니다. 여기까지는 의도대로입니다.",
             ["show rejq +0.3", "hl rejq 2 3 +2.0"]),
            ("문제는 다음 실행입니다. 게시된 글만 건너뛰게 했으니, 실패한 글은 또 보내집니다.",
             ["step 1", "hide rej rejq", "show cause +0.3", "hl cause 1 +2.2"]),
            ("스케줄러가 15분마다 돈다면, 깨진 글 하나가 하루에 96번 같은 거절을 받게 됩니다.", ["show count +0.3"]),
            ("테스트로 확인해 보니, 거절당한 글이 두 번째 실행에서 다시 나갔습니다.",
             ["step 2", "hide cause count", "show red +0.3", "hl red 4 5 +1.6", "hl red 7 +3.6"]),
            ("수정은 실패 상태도 건너뛰게 한 것입니다. 실패한 글은 사람이 고쳐서 다시 넣습니다.",
             ["step 3", "hide red", "show fix +0.3", "diff fix +1.0"]),
            ("하나 더 있습니다. 처음 쓴 가짜 게시기는 상태를 들고 있어서 읽기 어려웠고, 이 주소는 거절한다는 식으로 다시 썼습니다.",
             ["hide fix", "show fake +0.4", "hl fake 9 10 +4.0"]),
            ("테스트가 읽기 어려우면, 가짜부터 의심해야 합니다.", []),
            ("교훈입니다. 실패를 반복하는 자동화는, 자동화가 아니라 스팸입니다.", ["step 4", "show lesson"]),
        ],
    ),
    # ------------------------------------------------------------------ 실패 3
    dict(
        id="f3", section=S1, title="실패 3 · 글 하나 때문에 큐 전체가 멈췄다", chapter=3, group=1,
        els=[
            C("val", ['CAPTION_LIMIT = 2200',
                      'HASHTAG_LIMIT = 30',
                      '',
                      'def problems(post):',
                      '    """큐 항목이 인스타그램에 보낼 수 없는 이유 목록."""',
                      '    if not post.get("image_url"):',
                      '        found.append("이미지 URL이 없음")',
                      '    if len(caption) > CAPTION_LIMIT: …',
                      '    if len(hashtags) > HASHTAG_LIMIT: …',
                      '    if scheduled_at.tzinfo is None:',
                      '        found.append("예약 시각에 시간대가 없음")',
                      '    return found'], FULL, "src/autopost/validation.py"),
            T("red", ["tests/test_run_due.py .....F                                             [ 50%]",
                      "    def test_invalid_post_is_marked_failed_without_calling_instagram(tmp_path):",
                      '            {"id": "no-tz", …, "scheduled_at": "…T11:00"},',
                      '            {"id": "ok",    …, "scheduled_at": "…T11:00:00+00:00"},',
                      ">       run_due(queue, publisher, NOW)",
                      '>           if datetime.fromisoformat(post["scheduled_at"]) <= now:',
                      "r|E           TypeError: can't compare offset-naive and offset-aware datetimes",
                      "src/autopost/scheduler.py:12: TypeError",
                      "r|========================= 1 failed, 11 passed in 0.04s ========================="],
              FULL, "pytest"),
            H("clocks", '<div class="clocks">'
                        '<div class="box clk"><div class="k">서울</div><div class="n mono">20:00</div><div class="d mono">+09:00</div></div>'
                        '<div class="vs">?</div>'
                        '<div class="box clk"><div class="k">서버 (UTC)</div><div class="n mono">20:00</div><div class="d mono">+00:00</div></div>'
                        '</div>', (128, 200, 1664, 300)),
            H("stuck", '<div class="stuck">'
                       '<div class="row"><span class="chip">no-tz</span><span class="post bad">TypeError · 예외가 터짐</span></div>'
                       '<div class="row"><span class="chip">ok</span><span class="post dim">정상 글 · 올라가지 못함</span></div>'
                       '</div>', (128, 540, 1664, 250)),
            C("fix", ['        if post.get("status") in ("posted", "failed"):',
                      '            continue',
                      '+|        found = problems(post)',
                      '+|        if found:',
                      '+|            post["status"] = "failed"',
                      '+|            post["error"] = "; ".join(found)',
                      '+|            continue',
                      '        if datetime.fromisoformat(post["scheduled_at"]) <= now:'],
              (128, 200, 1664, 400), "src/autopost/scheduler.py"),
            LESSON("시간대 없는 시각은 시각이 아니다.\n나쁜 데이터 하나가 전체를 멈추게 두지 않는다"),
        ],
        beats=[
            ("세 번째 실패입니다. 글 하나 때문에 큐 전체가 멈췄습니다.", ["step 0"]),
            ("그 전에, 보낼 수 없는 글을 인스타그램보다 먼저 거르는 검증 규칙을 만들었습니다.",
             ["show val +0.5"]),
            ("캡션은 2200자, 해시태그는 30개까지, 그리고 시간대 없는 예약 시각도 거릅니다.",
             ["hl val 0 1 +0.3", "hl val 9 10 +3.4"]),
            ("문제는 이 검증을 스케줄러에 연결하는 테스트에서 나왔습니다.", ["hide val", "show red +0.3"]),
            ("TypeError, can't compare offset-naive and offset-aware datetimes. 시간대 없는 시각과 있는 시각은 비교할 수 없다는 뜻입니다.",
             ["hl red 6"], "타입 에러, 캔트 컴페어 오프셋 나이브 앤드 오프셋 어웨어 데이트타임즈. 시간대가 없는 시각과 있는 시각은 비교할 수 없다는 뜻입니다."),
            ("큐에 시간대 없이 11시라고만 적힌 글이 있었습니다.", ["step 1", "hl red 2 +0.4"]),
            ("저녁 8시라고 적으면, 서울의 8시일까요, 서버가 있는 곳의 8시일까요?",
             ["hide red", "show clocks +0.3"]),
            ("더 큰 문제는, 이 예외 때문에 뒤에 있던 정상 글까지 못 올라갔다는 점입니다.", ["show stuck +0.5"]),
            ("테스트는 두 글을 함께 넣고, 잘못된 글만 실패로 남는지 확인합니다.", ["step 2"]),
            ("수정은 순서입니다. 검증을 먼저 하고, 문제가 있는 글만 실패로 적고 넘어갑니다.",
             ["step 3", "hide clocks stuck", "show fix +0.3", "diff fix +1.6"]),
            ("교훈입니다. 시간대 없는 시각은 시각이 아닙니다. 나쁜 데이터 하나가 전체를 멈추게 두면 안 됩니다.",
             ["step 4", "show lesson"]),
        ],
    ),
    # ------------------------------------------------------------------ 실패 4
    dict(
        id="f4", section=S1, title="실패 4 · 영원히 기다리는 코드", chapter=4, group=1,
        els=[
            F("flow", [("1 컨테이너 생성", "POST /{user}/media"), ("2 상태 확인", "GET /{container}"),
                       ("3 게시", "POST /{user}/media_publish")], (128, 200, 1664, 220)),
            T("red8", ['            ("GET", f"{BASE}/container-1"): [',
                       '                {"status_code": "IN_PROGRESS"},',
                       '                {"status_code": "IN_PROGRESS"},',
                       '                {"status_code": "FINISHED"},',
                       ">       assert len(status_checks) == 3",
                       "r|E       AssertionError: assert 1 == 3"], (128, 440, 1664, 320), "pytest"),
            T("red9", ['            ("GET", f"{BASE}/container-1"): [{"status_code": "ERROR"}],',
                       '        with pytest.raises(PublishError, match="컨테이너 처리 실패: ERROR"):',
                       '>           make_publisher(http).publish("https://example.com/cat.jpg", "첫 자동 포스팅")',
                       "src/autopost/graph_api.py:30: in _wait_until_ready",
                       '    status = self._call("GET", container_id, {"fields": "status_code"})',
                       ">       return self.responses[(method, url)].pop(0)",
                       "r|E       IndexError: pop from empty list",
                       "r|========================= 1 failed, 2 passed in 0.03s ========================="],
              FULL, "pytest"),
            B("forever", "진짜 서버였다면, 이 반복은 끝나지 않는다", (128, 600, 1664, 190), size=50),
            C("fix", ['        self.poll_seconds = 5',
                      '        self.max_status_checks = 12',
                      '',
                      '    def _wait_until_ready(self, container_id):',
                      '+|        for _ in range(self.max_status_checks):',
                      '            status = self._call("GET", container_id, {"fields": "status_code"})',
                      '            if status["status_code"] == "FINISHED":',
                      '                return',
                      '+|            if status["status_code"] != "IN_PROGRESS":',
                      '+|                raise PublishError(f"컨테이너 처리 실패: {status[\'status_code\']}")',
                      '            self.sleep(self.poll_seconds)',
                      '+|        waited = self.poll_seconds * self.max_status_checks',
                      '+|        raise PublishError(f"컨테이너가 준비되지 않음 ({waited}초 기다림)")'],
              FULL, "src/autopost/graph_api.py"),
            LESSON("기다리는 코드에는 반드시, 그만 기다리는 조건이 있어야 한다"),
        ],
        beats=[
            ("네 번째 실패입니다. 영원히 기다리는 코드를 만들었습니다.", ["step 0"]),
            ("먼저, 인스타그램은 바로 올리지 않습니다.",
             ["show flow +0.5"]),
            ("컨테이너를 만들면, 인스타그램이 이미지 주소로 가서 사진을 직접 가져갑니다.",
             ["item flow 0 +0.3"]),
            ("상태를 확인하다가, FINISHED가 되면 게시합니다.",
             ["item flow 1 +0.2", "item flow 2 +1.6"], "상태를 확인하다가, 피니시드가 되면 게시합니다."),
            ("첫 구현은 상태를 한 번만 확인했습니다. 아직 가져가는 중이어도 기다리지 않았습니다.",
             ["show red8 +0.3", "hl red8 1 2 +2.4"]),
            ("세 번 확인해야 하는 테스트가 실패했고, 5초 간격으로 다시 확인하게 고쳤습니다.",
             ["hl red8 5 +0.5"]),
            ("다음 테스트는 상태가 ERROR일 때 멈추는지였습니다.", ["step 2", "hide flow red8", "show red9 +0.3", "hl red9 0 1 +1.2"]),
            ("결과는 IndexError, pop from empty list였습니다.", ["hl red9 6 +0.3"],
             "결과는 인덱스 에러, 팝 프롬 엠티 리스트였습니다."),
            ("코드가 ERROR를 무시하고 계속 물어보다가, 가짜 서버의 응답이 바닥나서 멈춘 것입니다.",
             ["step 1", "hl red9 5 +2.0"]),
            ("가짜 서버였으니까 멈췄습니다. 진짜 서버였다면 이 반복은 끝나지 않았을 겁니다.",
             ["hide red9", "show forever +1.4"]),
            ("수정은 두 가지입니다. ERROR면 바로 실패로 처리하고, 5초씩 12번, 그러니까 60초가 지나도 끝나지 않으면 포기합니다.",
             ["step 3", "hide forever", "show fix +0.3", "diff fix +1.4", "hl fix 8 9 +2.6", "hl fix 0 1 4 11 12 +5.0"]),
            ("교훈입니다. 기다리는 코드에는 반드시, 그만 기다리는 조건이 있어야 합니다.", ["step 4", "show lesson"]),
        ],
    ),
    # ------------------------------------------------------------------ 실패 5
    dict(
        id="f5", section=S2, title="실패 5 · 첫 실제 요청은 거절이었다", chapter=5, group=2,
        els=[
            B("recap", "실패 네 개, 진짜 서버에 보낸 요청은 0번", (128, 260, 1664, 300), size=60,
              sub="모두 테스트 안에서 찾았다"),
            T("run", ["r|first-post: failed (Invalid OAuth access token - Cannot parse access token (code 190))"],
              (128, 220, 1664, 140), "가짜 토큰으로 보낸 첫 실제 요청"),
            F("path", [("내 코드", "urllib 전송 계층"), ("Meta 서버", "진짜 요청이 닿음"),
                       ("code 190", "진짜 에러가 돌아옴"), ("queue.json", "그대로 기록됨")], (128, 400, 1664, 200)),
            H("tests", '<div class="row"><span class="chip okc">테스트 17개 통과</span></div>', (128, 640, 1664, 120)),
            LESSON("첫 실제 요청은 성공보다, 정확한 실패를 확인하는 데 의미가 있다"),
        ],
        beats=[
            ("여기까지 네 개는 모두, 진짜 인스타그램에 요청 한 번 보내지 않고 찾았습니다.",
             ["show recap +0.3"]),
            ("이제 진짜 서버 앞으로 가 보겠습니다.", []),
            ("다섯 번째 실패입니다. 첫 실제 요청이 거절당했습니다.", ["step 0", "hide recap", "show run +0.5"]),
            ("계정도 없을 때, 실제 네트워크 코드를 붙이고 가짜 토큰으로 진짜 Meta 서버에 요청을 보냈습니다.", []),
            ("돌아온 답은 이것입니다. Invalid OAuth access token, code 190. 토큰을 읽을 수 없다는 거절입니다.",
             ["hl run 0 +1.0"], "돌아온 답은 이것입니다. 인밸리드 오어스 액세스 토큰, 코드 백구십. 토큰을 읽을 수 없다는 거절입니다."),
            ("원인은 분명합니다. 토큰이 가짜였으니까요.", ["step 1"]),
            ("그런데 저는 이 에러를 보고 오히려 안심했습니다.", []),
            ("요청이 Meta까지 갔고, 진짜 에러가 돌아왔고, 그 에러가 큐에 그대로 기록됐기 때문입니다.",
             ["show path", "item path 0 1 2 3 +0.2 ~1.1"]),
            ("에러를 삼키지 않고 그대로 전달하게 만든 덕분입니다. 테스트 17개도 모두 통과했습니다.",
             ["step 2", "show tests +2.4"]),
            ("남은 건 진짜 토큰을 받는 일뿐이었습니다.", ["step 3"]),
            ("교훈입니다. 첫 실제 요청은, 성공보다 정확한 실패를 확인하는 데 의미가 있습니다.", ["step 4", "show lesson"]),
        ],
    ),
    # ------------------------------------------------------------------ 실패 6
    dict(
        id="f6", section=S2, title="실패 6 · 코드는 됐는데, 계정이 안 된다", chapter=6, group=2,
        els=[
            H("wall", '<div class="wall">'
                      '<div class="rv box lane" id="@wall-a"><div class="k">처음 만든 계정</div><div class="t">개인 계정</div>'
                      '<div class="d bad">Instagram API 사용 불가</div></div>'
                      '<div class="rv box lane" id="@wall-b"><div class="k">API를 쓸 수 있는 계정</div><div class="t">프로페셔널 계정</div>'
                      '<div class="d ok">비즈니스 또는 크리에이터</div></div></div>', (128, 200, 1664, 360)),
            B("big", "테스트는 내 코드를 검사한다. 플랫폼의 규칙은 검사하지 않는다", (128, 590, 1664, 200), size=44),
            H("cost", '<div class="row"><span class="chip warn">대가: 전환하면 계정이 공개로 바뀐다</span></div>',
              (128, 640, 1664, 120)),
            LESSON("자동화의 첫 벽은 코드가 아니라 플랫폼의 규칙일 때가 많다"),
        ],
        beats=[
            ("여섯 번째 실패는 코드 밖에서 났습니다.", ["step 0"]),
            ("토큰을 받으려고 인스타그램 계정을 만들었는데, 그게 일반 개인 계정이었습니다.",
             ["show wall", "show @wall-a +0.6"]),
            ("Instagram API는 프로페셔널 계정, 그러니까 비즈니스나 크리에이터 계정만 쓸 수 있습니다.",
             ["step 1", "show @wall-b +0.4"], "인스타그램 에이피아이는 프로페셔널 계정, 그러니까 비즈니스나 크리에이터 계정만 쓸 수 있습니다."),
            ("코드는 다 됐는데, 계정 종류에서 막힌 겁니다.", []),
            ("테스트로는 못 잡는 실패입니다. 테스트는 내 코드를 검사하지, 플랫폼의 규칙을 검사하지 않으니까요.",
             ["step 2", "show big +0.5"]),
            ("해결은 프로페셔널 계정으로 전환하는 것입니다. 대신 계정이 공개로 바뀝니다.",
             ["step 3", "hide big", "show cost +2.0"]),
            ("교훈입니다. 자동화의 첫 벽은 코드가 아니라, 플랫폼의 규칙일 때가 많습니다.", ["step 4", "show lesson"]),
        ],
    ),
    # ------------------------------------------------------------------ 실패 7
    dict(
        id="f7", section=S2, title="실패 7 · 문서대로 했는데 메뉴가 없다", chapter=7, group=2,
        els=[
            H("menu", '<div class="menu">'
                      '<div class="rv box mrow" id="@menu-a"><div class="k">문서에 나온 메뉴</div>'
                      '<div class="t mono strike">API setup with Instagram login</div><div class="tag bad">없음</div></div>'
                      '<div class="rv box mrow" id="@menu-b"><div class="k">실제로 있던 메뉴</div>'
                      '<div class="t mono">API setup with unified login</div><div class="tag warn">비즈니스 포트폴리오부터 만들라고 함</div></div>'
                      '</div>', (128, 200, 1664, 420)),
            C("fix", ['# src/autopost/graph_api.py',
                      '-|    def __init__(self, user_id, access_token, http, host="graph.instagram.com",',
                      '-|                 version="v23.0", sleep=time.sleep):',
                      '+|    def __init__(self, user_id, access_token, http, host="graph.facebook.com",',
                      '+|                 version="v27.0", sleep=time.sleep):',
                      '',
                      '# src/autopost/cli.py',
                      '        host=os.environ.get("IG_GRAPH_HOST") or "graph.facebook.com",',
                      '        version=os.environ.get("IG_API_VERSION") or "v27.0",'],
              (128, 200, 1664, 440), "기본값 두 줄"),
            H("tests", '<div class="row"><span class="chip okc">테스트 17개 그대로 통과</span></div>', (128, 650, 1664, 120)),
            T("tok", ["d|$ GET /me/assigned_instagram_accounts",
                      '[{"id": "17841463780919504", "username": "d2d_devtoday"}]',
                      "d|$ GET /{ig-user-id}/content_publishing_limit",
                      '{"data": [{"quota_usage": 0, "config": {"quota_total": 100, "quota_duration": 86400}}]}'],
              (128, 220, 1664, 270), "진짜 토큰으로 조회"),
            B("same", "같은 서버가, 이번엔 대답했다", (128, 520, 1664, 220), size=60),
            LESSON("플랫폼은 내 코드보다 빨리 바뀐다.\n바뀔 만한 값은 설정으로 빼 둔다"),
        ],
        beats=[
            ("일곱 번째 실패입니다. 문서대로 했는데, 메뉴가 없었습니다.", ["step 0"]),
            ("토큰을 받으려면 Meta 앱에서 API setup with Instagram login이라는 메뉴로 들어가야 했습니다. 그런데 그 메뉴가 없었습니다.",
             ["show menu", "show @menu-a +1.0"],
             "토큰을 받으려면 메타 앱에서 에이피아이 셋업 위드 인스타그램 로그인이라는 메뉴로 들어가야 했습니다. 그런데 그 메뉴가 없었습니다."),
            ("대신 API setup with unified login이라는 메뉴만 있었고, 들어가니 비즈니스 포트폴리오부터 만들라고 했습니다.",
             ["show @menu-b +0.4"],
             "대신 에이피아이 셋업 위드 유니파이드 로그인이라는 메뉴만 있었고, 들어가니 비즈니스 포트폴리오부터 만들라고 했습니다."),
            ("Meta가 새 앱의 기본 방식을 바꿔 둔 것입니다.", ["step 1"], "메타가 새 앱의 기본 방식을 바꿔 둔 것입니다."),
            ("접속 주소도 graph.instagram.com에서 graph.facebook.com으로 바뀌었고, 버전은 v27.0이었습니다.",
             ["step 3", "hide menu", "show fix +0.3", "diff fix +1.2"],
             "접속 주소도 그래프 점 인스타그램 점 컴에서, 그래프 점 페이스북 점 컴으로 바뀌었고, 버전은 이십칠 점 영이었습니다."),
            ("다행히 주소와 버전은 코드에 박지 않고 설정으로 빼 두었습니다.",
             ["hl fix 7 8 +1.0"]),
            ("그래서 기본값 두 줄만 바꿨고, 테스트 17개는 그대로 통과했습니다.", ["hl fix 3 4", "show tests +2.0"]),
            ("진짜 토큰으로 계정을 조회해 보니 d2d_devtoday가 나왔습니다. 하루 게시 한도는 100개, 그중 0개를 쓴 상태였습니다.",
             ["hide fix tests", "show tok +0.3", "hl tok 1 +1.5", "hl tok 3 +5.0"],
             "진짜 토큰으로 계정을 조회해 보니 디투디 데브투데이가 나왔습니다. 하루 게시 한도는 100개, 그중 0개를 쓴 상태였습니다."),
            ("다섯 번째 실패에서 거절했던 같은 서버가, 이번에는 대답했습니다.", ["show same +1.0"]),
            ("교훈입니다. 플랫폼은 내 코드보다 빨리 바뀝니다. 바뀔 만한 값은 설정으로 빼 두어야 합니다.",
             ["step 4", "show lesson"]),
        ],
    ),
    # ------------------------------------------------------------------ 첫 게시
    dict(
        id="post", section=S2, title="첫 게시", chapter=None, group=2,
        els=[
            T("run", ["d|$ uv run autopost queue.json",
                      "g|first-post: posted (18233985166331147)",
                      "d|exit 0"], (128, 230, 1000, 222)),
            I("shot", "assets/img/post-screen.png", (1240, 214, 410, 572), masks=[(0.335, 0.035, 0.09, 0.04)]),
            F("mini", [("컨테이너", "생성"), ("대기", "상태 확인"), ("게시", "media_publish")], (128, 500, 1000, 190)),
            B("seven", "코드 수정 0줄", (128, 700, 1000, 100), size=40),
        ],
        beats=[
            ("그리고 드디어 첫 게시입니다.", ["show run +0.2"]),
            ("큐에 사진 한 장과 캡션 하나를 넣고, 명령을 실행했습니다.", ["hl run 0 +1.0"]),
            ("first-post, posted. 한 번에 올라갔습니다.", ["hl run 1", "show shot +0.6"],
             "퍼스트 포스트, 포스티드. 한 번에 올라갔습니다."),
            ("코드는 한 줄도 고치지 않았습니다.", ["show seven +0.3"]),
            ("가짜 서버로 짠 세 단계, 컨테이너, 대기, 게시가 진짜 서버에서 그대로 통했습니다.",
             ["show mini", "item mini 0 1 2 +1.2 ~0.7"]),
            ("운이 아닙니다. 실패 일곱 개를 먼저 다 겪어 둔 덕분입니다.", []),
            ("하지만 아직은 제 노트북에서만 돕니다. 노트북을 덮으면 예약 게시도 멈춥니다.", []),
        ],
    ),
    # ------------------------------------------------------------------ 실패 8
    dict(
        id="f8", section=S3, title="실패 8 · 두 실행이 겹쳤다", chapter=8, group=3,
        els=[
            C("yaml", ['on:',
                       '  schedule:',
                       '    - cron: "*/15 * * * *"',
                       '  workflow_dispatch:',
                       '',
                       '+|# 두 실행이 겹치면 같은 글을 두 번 올릴 수 있다.',
                       '+|concurrency:',
                       '+|  group: autopost',
                       '+|  cancel-in-progress: false',
                       '',
                       'jobs:',
                       '  post:',
                       '    runs-on: ubuntu-latest'], (128, 200, 760, 600), ".github/workflows/autopost.yml"),
            H("ov", '<div class="ov">'
                    '<div class="rv lane2" id="@ov-a"><span class="chip">실행 A</span><span class="bar a"></span></div>'
                    '<div class="rv lane2" id="@ov-b"><span class="chip">실행 B</span><span class="bar b"></span></div>'
                    '<div class="rv box res" id="@ov-r"><div class="k">둘 다 queue.json을 읽음</div>'
                    '<div class="t">first-post: 대기 → 둘 다 게시</div></div>'
                    '<div class="rv row" id="@ov-back"><span class="chip bad">실패 1의 재등장</span></div>'
                    '</div>', (920, 200, 872, 600)),
            H("ser", '<div class="ov">'
                     '<div class="lane2"><span class="chip">실행 A</span><span class="bar a"></span></div>'
                     '<div class="lane2"><span class="chip">실행 B</span><span class="bar wait">기다림</span><span class="bar c"></span></div>'
                     '<div class="box res"><div class="k">B가 읽을 때는 이미</div>'
                     '<div class="t">first-post: posted → 건너뜀</div></div>'
                     '</div>', (920, 200, 872, 600)),
            LESSON("혼자 돌 때 안전한 코드도, 동시에 돌면 다시 위험해진다"),
        ],
        beats=[
            ("여덟 번째 실패는, 프로그램을 서버로 옮기면서 발견했습니다.", ["step 0"]),
            ("그래서 GitHub Actions에서 15분마다 돌도록 워크플로를 만들었습니다.",
             ["show yaml +0.3", "hl yaml 2 +1.8"], "그래서 깃허브 액션스에서 15분마다 돌도록 워크플로를 만들었습니다."),
            ("그런데 실행 하나가 길어져서, 다음 실행과 겹치면 어떻게 될까요?",
             ["show ov", "show @ov-a +0.4", "show @ov-b +2.0"]),
            ("두 실행이 같은 큐를 동시에 읽습니다. 둘 다 아직 올라가지 않은 글을 보고, 둘 다 올립니다.",
             ["step 1", "show @ov-r +1.5"]),
            ("첫 번째 실패였던, 같은 글이 두 번 올라가는 문제가 다시 나타나는 겁니다.", ["show @ov-back +0.8"]),
            ("상태를 적는 것만으로는 못 막습니다. 상태를 적기 전에, 다른 실행이 이미 큐를 읽었으니까요.", []),
            ("이 문제는 코드보다, 실행 환경에서 막는 편이 간단했습니다.", ["step 2"]),
            ("워크플로에 concurrency를 넣어, 한 번에 하나만 돌고 나중 실행은 기다리게 했습니다.",
             ["step 3", "diff yaml +0.5", "hide ov +0.5", "show ser +2.4"],
             "워크플로에 컨커런시를 넣어, 한 번에 하나만 돌고 나중 실행은 기다리게 했습니다."),
            ("교훈입니다. 혼자 돌 때 안전한 코드도, 동시에 돌면 다시 위험해집니다.", ["step 4", "show lesson"]),
        ],
    ),
    # ------------------------------------------------------------------ 실패 9
    dict(
        id="f9", section=S3, title="실패 9 · 조용한 실패", chapter=9, group=3,
        els=[
            H("e100", '<div class="box rej"><div class="k">토큰으로 만료일을 조회하면</div>'
                      '<div class="t bad mono">(#100) You must provide an app access token</div></div>', (128, 220, 1664, 200)),
            F("quiet", [("토큰 만료", "code 190"), ("모든 글", "status: failed"),
                        ("다시 보내지 않음", "실패 2의 수정"), ("아무도 모름", "실행은 성공")], (128, 200, 1664, 220)),
            B("buried", "실패한 글은 그대로 묻힌다", (128, 480, 1664, 200), size=56),
            T("red", ["r|___________________ ERROR collecting tests/test_graph_api.py ___________________",
                      "tests/test_graph_api.py:3: in <module>",
                      "    from autopost.errors import AuthError, PublishError",
                      "r|E   ImportError: cannot import name 'AuthError' from 'autopost.errors'",
                      "r|=============================== 1 error in 0.08s ==============================="],
              (128, 220, 1664, 290), "pytest"),
            C("fix", ['# src/autopost/graph_api.py',
                      '            error = body["error"]',
                      '+|            if error.get("code") == 190:',
                      '+|                raise AuthError(f"{error.get(\'message\')} (code 190)")',
                      '            raise PublishError(f"{error.get(\'message\')} (code {error.get(\'code\')})")',
                      '',
                      '# src/autopost/scheduler.py',
                      '+|                except AuthError:',
                      '+|                    raise',
                      '                except PublishError as error:',
                      '                    post["status"] = "failed"'], FULL, "토큰 문제는 글의 실패가 아니라 실행의 실패"),
            T("cli", ["d|$ IG_ACCESS_TOKEN=expired uv run autopost queue.json",
                      "r|토큰 문제로 중단 (글은 대기 상태로 남음): Invalid OAuth access token - Cannot parse access token (code 190)",
                      "Meta 대시보드에서 토큰을 새로 발급해 .env와 GitHub Secrets에 넣을 것",
                      "r|exit 3"], (128, 220, 1664, 270), "만료된 토큰으로 직접 실행"),
            H("tests", '<div class="row"><span class="chip bad">GitHub Actions 실행 실패 → 메일 알림</span>'
                       '<span class="chip okc">테스트 19개 통과</span></div>', (128, 520, 1664, 120)),
            LESSON("자동화의 진짜 적은 시끄러운 에러가 아니라, 조용한 실패다"),
        ],
        beats=[
            ("마지막 아홉 번째 실패는, 아직 일어나지 않은 실패입니다.", ["step 0"]),
            ("토큰에는 만료일이 있는데, 토큰으로는 자기 만료일을 조회할 수 없었습니다.",
             ["show e100 +2.2"]),
            ("그래서 만료일을 쫓는 대신, 만료돼도 티가 나게 만들기로 했습니다.", []),
            ("예전 코드라면, 토큰이 죽는 순간 모든 글이 조용히 실패로 기록됐을 겁니다.",
             ["step 1", "hide e100", "show quiet +0.3", "item quiet 0 1 +2.0 ~1.4"]),
            ("실패한 글은 다시 보내지 않으니, 그대로 묻힙니다. 아무도 모르게요.",
             ["item quiet 2 +0.5", "item quiet 3 +2.4", "show buried +3.0"]),
            ("테스트부터 썼습니다. 아직 없는 AuthError를 부르니, 불러오는 단계에서 실패합니다.",
             ["step 2", "hide quiet buried", "show red +0.3", "hl red 3 +2.6"],
             "테스트부터 썼습니다. 아직 없는 어스 에러를 부르니, 불러오는 단계에서 실패합니다."),
            ("수정 후에는 code 190이 오면 글은 대기 상태로 두고, 실행 자체를 멈춥니다.",
             ["step 3", "hide red", "show fix +0.3", "diff fix +1.2"],
             "수정 후에는 코드 백구십이 오면 글은 대기 상태로 두고, 실행 자체를 멈춥니다."),
            ("만료된 토큰으로 직접 돌려 보면, 이렇게 시끄럽게 실패합니다. 종료 코드는 3입니다.",
             ["hide fix", "show cli +0.3", "hl cli 1 +1.4", "hl cli 3 +3.6"]),
            ("GitHub Actions에서는 실행이 실패로 끝나고, GitHub이 메일로 알려 줍니다. 테스트는 19개가 됐습니다.",
             ["show tests +0.5"], "깃허브 액션스에서는 실행이 실패로 끝나고, 깃허브가 메일로 알려 줍니다. 테스트는 19개가 됐습니다."),
            ("교훈입니다. 자동화의 진짜 적은 시끄러운 에러가 아니라, 조용한 실패입니다.", ["step 4", "show lesson"]),
        ],
    ),
    # ------------------------------------------------------------------ 정리
    dict(
        id="recap", section="정리", title="아홉 번의 실패, 어디서 겪었나", chapter=None, group=0,
        els=[
            dict(kind="track", id="trk", box=(128, 220, 1664, 330), done=True),
            B("stmt", "첫 게시가 한 번에 된 건, 실패를 테스트 안에서 먼저 겪어 둔 덕분", (128, 580, 1664, 210), size=46),
            B("ans", "가능한 한 일찍, 가장 싸게 겪을 수 있는 곳에서", (128, 580, 1664, 210), size=54,
              sub="제 경우엔 가짜 서버 앞"),
        ],
        beats=[
            ("정리해 보겠습니다.", ["show trk"]),
            ("아홉 번의 실패 중 네 개는 테스트 안에서, 진짜 서버에 요청 한 번 보내지 않고 잡았습니다.",
             ["show @trk-g1 @trk-n1 @trk-n2 @trk-n3 @trk-n4 +0.4 ~0.2"]),
            ("세 개는 진짜 서버와 플랫폼 앞에서 만났고, 두 개는 혼자 돌게 하면서 만났습니다.",
             ["show @trk-g2 @trk-n5 @trk-n6 @trk-n7 ~0.2", "show @trk-g3 @trk-n8 @trk-n9 +2.8 ~0.2"]),
            ("첫 게시가 한 번에 된 건, 실패를 테스트 안에서 먼저 겪어 둔 덕분입니다.", ["show stmt +0.5"]),
            ("처음 질문으로 돌아가 보겠습니다. 실패는 어디서, 얼마나 일찍 겪어야 할까요?", ["hide stmt"]),
            ("답은, 가능한 한 일찍, 그리고 가장 싸게 겪을 수 있는 곳에서입니다. 저한테는 그곳이 가짜 서버 앞이었습니다.",
             ["show ans +0.4"]),
        ],
    ),
    # ------------------------------------------------------------------ 오늘 나온 말
    dict(
        id="words", section="오늘 나온 말", title="오늘 나온 말", chapter=None, group=0,
        els=[
            dict(kind="gloss", id="g", items=[
                ("TDD", "테스트 주도 개발", "테스트를 먼저 쓰고, 빨간불을 확인한 다음 코드를 쓴다", "무엇을 만들었나"),
                ("가짜 객체", "fake", "진짜 서버 대신 요청을 기록하거나 정해진 답을 돌려주는 대역. 가짜도 읽혀야 한다", "실패 2"),
                ("멱등성", "idempotency", "몇 번을 실행해도 결과가 같은 성질", "실패 1"),
                ("naive / aware", "datetime", "시간대 정보가 없는 시각과 있는 시각. 서로 비교할 수 없다", "실패 3"),
                ("폴링과 타임아웃", "polling · timeout", "상태를 주기적으로 다시 묻는 것, 그리고 그만 묻는 조건", "실패 4"),
                ("code 190", "Meta Graph API", "토큰이 잘못됐거나 만료됐을 때 Meta가 돌려주는 에러 코드", "실패 5 · 9"),
                ("프로페셔널 계정", "Instagram", "Instagram API를 쓸 수 있는 비즈니스 또는 크리에이터 계정", "실패 6"),
                ("동시 실행 제어", "concurrency", "같은 작업이 겹쳐 돌지 않도록 하나씩 줄 세우는 것", "실패 8"),
                ("조용한 실패", "silent failure", "실패했는데 아무도 모르는 상태. 시끄럽게 실패하게 만든다", "실패 9"),
            ], box=(128, 200, 1664, 600)),
            B("end", "실패는 피할 수 없다. 어디서 겪을지는 고를 수 있다", (128, 300, 1664, 300), size=58,
              sub="들어 주셔서 감사합니다"),
        ],
        beats=[
            ("마지막으로, 오늘 나온 말을 다시 짚어 보겠습니다.", ["show g"]),
            ("테스트 주도 개발, TDD. 코드보다 테스트를 먼저 쓰고, 빨간불을 확인한 다음 코드를 씁니다.", ["card g 0"]),
            ("가짜 객체. 진짜 서버 대신 요청을 기록하거나 정해진 답을 주는 대역입니다.", ["card g 1"]),
            ("멱등성. 몇 번을 실행해도 결과가 같은 성질입니다.", ["card g 2"]),
            ("naive와 aware. 시간대가 없는 시각과 있는 시각입니다.", ["card g 3"],
             "나이브와 어웨어. 시간대가 없는 시각과 있는 시각입니다."),
            ("폴링과 타임아웃. 상태를 주기적으로 묻는 것과, 그만 묻는 조건입니다.", ["card g 4"]),
            ("code 190. 토큰이 잘못됐거나 만료됐을 때 Meta가 돌려주는 에러 코드입니다.", ["card g 5"],
             "코드 백구십. 토큰이 잘못됐거나 만료됐을 때 메타가 돌려주는 에러 코드입니다."),
            ("프로페셔널 계정. Instagram API를 쓸 수 있는 비즈니스 또는 크리에이터 계정입니다.", ["card g 6"],
             "프로페셔널 계정. 인스타그램 에이피아이를 쓸 수 있는 비즈니스 또는 크리에이터 계정입니다."),
            ("동시 실행 제어. 같은 작업이 겹쳐 돌지 않도록, 하나씩 줄 세우는 것입니다.", ["card g 7"]),
            ("조용한 실패. 실패했는데 아무도 모르는 상태입니다.", ["card g 8"]),
            ("실패는 피할 수 없습니다. 다만 어디서 겪을지는 고를 수 있습니다. 들어 주셔서 감사합니다.",
             ["hide g", "show end +0.3"]),
        ],
    ),
]
