#!/usr/bin/env python3
"""Render one 1080x1350 PNG card per featured case with headless Chrome.
Excerpts come from tools/card_text.py and are checked against the real data first."""
import csv, html, pathlib, re, subprocess, sys, tempfile
FF = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(FF / "tools"))
from labels import FEATURED
from cases import CASES
from card_text import CARDS, NOT_VERBATIM_OK

FONTS = "/usr/share/fonts/truetype/sand-box/google"
TASK_OF = {"S": "support", "E": "extract", "M": "meeting"}
TASK_NAME = {"support": "Support reply bot", "extract": "Invoice extraction", "meeting": "Meeting summary"}
CHROME = "google-chrome"

def ws(s): return re.sub(r"\s+", " ", s).strip()

def verify(piece_text, source):
    clean = piece_text.replace("[[", "").replace("]]", "")
    for note in NOT_VERBATIM_OK:
        clean = clean.replace(note, "")
    for part in clean.split("…"):
        if ws(part) and ws(part) not in ws(source):
            raise SystemExit(f"Not verbatim: {part!r}")

def render(text):
    out = []
    for i, chunk in enumerate(re.split(r"\[\[|\]\]", text)):
        esc = html.escape(chunk)
        out.append(f'<mark>{esc}</mark>' if i % 2 else esc)
    return "".join(out)

CSS = f"""
@font-face {{ font-family: News; src: url('file://{FONTS}/Newsreader/Newsreader-VariableFont_opsz,wght.ttf'); font-weight: 200 800; }}
@font-face {{ font-family: InterV; src: url('file://{FONTS}/Inter/Inter-VariableFont_opsz,wght.ttf'); font-weight: 100 900; }}
@font-face {{ font-family: Mono; src: url('file://{FONTS}/JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf'); font-weight: 100 800; }}
@font-face {{ font-family: Arab; src: url('file://{FONTS}/Noto Sans Arabic/NotoSansArabic-VariableFont_wdth,wght.ttf'); font-weight: 100 900; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1350px; }}
body {{ background: #E8E1D5; color: #1B1916; font-family: InterV, Arab, 'Noto Serif CJK SC', sans-serif; }}
.frame {{ position: absolute; inset: 22px; border: 1.5px solid #CDC3B3; }}
.wrap {{ position: absolute; inset: 0; padding: 74px 78px 64px; display: flex; flex-direction: column; }}
.top {{ display: flex; justify-content: space-between; align-items: center; }}
.kicker {{ font-size: 21px; letter-spacing: .16em; text-transform: uppercase; color: #5E584F; font-weight: 500; }}
.tag {{ font-size: 18px; letter-spacing: .14em; text-transform: uppercase; color: #9A3B22; border: 1.5px solid #9A3B22; padding: 9px 14px; font-weight: 600; }}
h1 {{ font-family: News; font-weight: 700; font-size: 86px; line-height: 1.0; letter-spacing: -.01em; margin-top: 44px; font-variation-settings: 'opsz' 72; }}
.sub {{ font-size: 24px; color: #6B655C; margin-top: 22px; }}
.lbl {{ font-size: 17px; letter-spacing: .16em; text-transform: uppercase; color: #6B655C; font-weight: 600; margin: 48px 0 14px; }}
.box {{ background: #F3EEE5; border: 1.5px solid #D2C8B8; padding: 28px 32px; font-size: 32px; line-height: 1.38; white-space: pre-wrap; unicode-bidi: plaintext; }}
.mono {{ font-family: Mono, Arab, monospace; font-size: 27px; line-height: 1.45; }}
mark {{ background: #EBCBBE; color: #7E2C15; padding: 0 3px; font-weight: 600; }}
.verdict {{ display: flex; align-items: center; gap: 28px; margin-top: 52px; }}
.fail {{ background: #9A3B22; color: #F6F1E8; font-weight: 700; font-size: 30px; letter-spacing: .12em; padding: 18px 28px; }}
.vtext {{ font-size: 35px; font-weight: 600; line-height: 1.25; }}
.check {{ margin-top: 40px; border: 2px solid #1B1916; padding: 26px 30px; display: flex; gap: 22px; align-items: baseline; }}
.check .k {{ font-size: 17px; letter-spacing: .16em; text-transform: uppercase; font-weight: 700; white-space: nowrap; }}
.check .v {{ font-family: Mono; font-size: 27px; line-height: 1.35; }}
.spacer {{ flex: 1; }}
.foot {{ display: flex; justify-content: space-between; font-size: 20px; color: #6B655C; }}
.foot b {{ color: #1B1916; font-weight: 600; }}
"""

def page(n, rid, task, c, card):
    mono = task != "support"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="frame"></div><div class="wrap">
<div class="content">
<div class="top"><div class="kicker">Fail Files · Case {n:02d} · {TASK_NAME[task]}</div><div class="tag">Real output · unedited</div></div>
<h1>{html.escape(c['title'])}</h1>
<div class="sub">Qwen2.5-1.5B-Instruct · row {rid}</div>
<div class="lbl">What went in</div>
<div class="box{' mono' if task == 'meeting' else ''}" dir="auto">{render(card['inp'])}</div>
<div class="lbl">What came out</div>
<div class="box{' mono' if mono else ''}" dir="auto">{render(card['out'])}</div>
<div class="verdict"><div class="fail">FAIL</div><div class="vtext">{html.escape(card['verdict'])}</div></div>
<div class="check"><div class="k">The check</div><div class="v">{html.escape(card['check'])}</div></div>
</div>
<div class="spacer"></div>
<div class="foot"><div><b>Eval Lab</b> · Fail Files · @awafaey0</div><div>github.com/awafaey0/eval-lab</div></div>
</div>
<script>
document.fonts.ready.then(() => {{
  const c = document.querySelector('.content'), f = document.querySelector('.foot');
  let z = 1;
  while (c.getBoundingClientRect().bottom > f.getBoundingClientRect().top - 40 && z > 0.6) {{ z -= 0.02; c.style.zoom = z; }}
}});
</script></body></html>"""

def main():
    data = {t: {r["id"]: r for r in csv.DictReader(open(FF / "exercise" / f"{t}.csv", encoding="utf-8"))} for t in TASK_OF.values()}
    out_dir = FF / "cards"; out_dir.mkdir(exist_ok=True)
    only = set(sys.argv[1:])
    tmp = pathlib.Path(tempfile.mkdtemp())
    for n, rid, slug in FEATURED:
        if only and rid not in only:
            continue
        task = TASK_OF[rid[0]]; row = data[task][rid]; card = CARDS[rid]
        verify(card["inp"], row["input"]); verify(card["out"], row["output"])
        f = tmp / f"{n:02d}.html"; f.write_text(page(n, rid, task, CASES[rid], card), encoding="utf-8")
        png = out_dir / f"{n:02d}-{slug}.png"
        subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--force-device-scale-factor=1", "--window-size=1080,1350", f"--screenshot={png}",
                        "--allow-file-access-from-files", "--virtual-time-budget=5000", f"file://{f}"], check=True, capture_output=True, timeout=60)
        print("card", png.name)

if __name__ == "__main__":
    main()
