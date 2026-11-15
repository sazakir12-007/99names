#!/usr/bin/env python3
"""Build wordpress/asma-ul-husna.html: a self-contained snippet for a WordPress
"Custom HTML" block, from data/asma_ul_husna.json and data/categories.json.

Also writes wordpress/preview.html, the same snippet wrapped in a page for checking
it in a browser. The app in www/ is not touched.

Run after editing the data:  python3 scripts/build-wordpress.py
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP_URL = "https://sazakir12-007.github.io/99names/"

src = json.loads((ROOT / "data/asma_ul_husna.json").read_text(encoding="utf-8"))
cats = json.loads((ROOT / "data/categories.json").read_text(encoding="utf-8"))

# One colour per name, cycling, so the list reads as colourful but stays legible on white.
COLORS = ["#0f766e", "#4338ca", "#be123c", "#b45309", "#7e22ce", "#1d4ed8", "#15803d", "#c2410c", "#a21caf"]


def esc(s):
    return html.escape(s, quote=True)


def quran_link(ref):
    sura, ayah = ref.split(":")
    return f'<a href="https://quran.com/{esc(sura)}/{esc(ayah)}" target="_blank" rel="noopener">{esc(ref)}</a>'


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&display=swap');
.aun{max-width:800px;margin:0 auto;padding:0 16px;box-sizing:border-box;color:#1f2933;font-size:17px;line-height:1.65}
.aun *{box-sizing:border-box}
.aun a{color:#0f6b4f}
.aun .aun-ar{font-family:'Amiri','Traditional Arabic',serif;direction:rtl;font-weight:400}
.aun-head{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;margin:0 0 8px}
.aun-title{margin:0;font-size:1.9em;line-height:1.2;color:#0f6b4f}
.aun-title .aun-ar{display:block;text-align:left;font-size:1.05em;color:#b08a2e;line-height:1.5}
.aun-btn{flex:none;display:inline-block;padding:10px 18px;border-radius:999px;background:#0f6b4f;color:#fff !important;font-weight:600;font-size:15px;text-decoration:none !important;white-space:nowrap;box-shadow:0 4px 14px rgba(15,107,79,.25)}
.aun-btn:hover{background:#0b5640}
.aun-intro{text-align:center;margin:18px 0 6px}
.aun-intro .aun-ar{font-size:1.9em;color:#0f6b4f;line-height:1.8;margin:0}
.aun-intro p{margin:4px 0;color:#52606d;font-style:italic}
.aun-div{display:flex;align-items:center;gap:12px;margin:22px 0;color:#c9a14a;font-size:20px;line-height:1}
.aun-div:before,.aun-div:after{content:"";flex:1;height:1px;background:linear-gradient(90deg,transparent,#d9c38f,transparent)}
.aun-list{list-style:none;margin:0;padding:0}
.aun-item{margin:0;padding:0}
.aun-row{display:flex;align-items:center;gap:14px}
.aun-num{flex:none;width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:15px}
.aun-names{flex:1;min-width:0}
.aun-tr{margin:0;font-size:1.25em;font-weight:700;line-height:1.3}
.aun-en{margin:2px 0 0;color:#52606d;font-weight:600}
.aun-row .aun-ar{flex:none;font-size:2.1em;line-height:1.5}
.aun-desc{margin:10px 0 0}
.aun-ben{margin:10px 0 0;padding:10px 14px;background:#fdf8ec;border-left:4px solid #c9a14a;border-radius:8px}
.aun-ben p{margin:0 0 6px}
.aun-ben p:last-child{margin:0}
.aun-src{display:block;font-size:.85em;color:#a16207;font-weight:600}
.aun-meta{margin:8px 0 0;font-size:.88em;color:#616e7c}
.aun-meta a{font-weight:600}
.aun-tag{display:inline-block;margin-right:8px;padding:1px 10px;border-radius:999px;font-size:.85em;font-weight:600}
.aun-note{margin:6px 0 0;font-size:.88em;color:#7b8794;font-style:italic}
.aun-cta{text-align:center;padding:22px 16px;background:linear-gradient(135deg,#ecfdf5,#fdf8ec);border-radius:16px}
.aun-cta h2{margin:0 0 6px;color:#0f6b4f;font-size:1.35em}
.aun-cta p{margin:0 0 14px;color:#52606d}
.aun-about h2{margin:0 0 10px;color:#0f6b4f;font-size:1.35em}
.aun-about h3{margin:18px 0 8px;color:#b45309;font-size:1em;text-transform:uppercase;letter-spacing:.06em}
.aun-about blockquote{margin:0 0 10px;padding:10px 14px;border-left:4px solid #0f6b4f;background:#f5f7fa;border-radius:8px;font-style:normal}
.aun-about p{margin:0 0 10px}
@media (max-width:560px){
.aun{font-size:16px}
.aun-head{flex-direction:column-reverse;align-items:flex-end}
.aun-head .aun-title{align-self:stretch}
.aun-row{flex-wrap:wrap}
.aun-row .aun-ar{width:100%;text-align:right;order:-1;font-size:1.9em}
}
"""


def item(it, i):
    c = COLORS[i % len(COLORS)]
    theme = cats["themes"][cats["names"][str(it["id"])]["theme"]]
    parts = [
        f'<li class="aun-item" id="name-{it["id"]}">',
        '<div class="aun-row">',
        f'<span class="aun-num" style="background:{c}">{it["id"]}</span>',
        f'<div class="aun-names"><p class="aun-tr" style="color:{c}">{esc(it["transliteration"])}</p>'
        f'<p class="aun-en">{esc(it["meaning"])}</p></div>',
        f'<span class="aun-ar" lang="ar" style="color:{c}">{esc(it["arabic"])}</span>',
        "</div>",
        f'<p class="aun-desc">{esc(it["description"])}</p>',
    ]
    if it["benefits"]:
        parts.append('<div class="aun-ben">' + "".join(
            f'<p>{esc(b["text"])} <span class="aun-src">{esc(b["source"])}</span></p>' for b in it["benefits"]
        ) + "</div>")
    meta = f'<span class="aun-tag" style="color:{c};background:{c}14">{esc(theme["label"])}</span>'
    if it["quran_references"]:
        meta += "Qur'an " + ", ".join(quran_link(r) for r in it["quran_references"])
    parts.append(f'<p class="aun-meta">{meta}</p>')
    if it["reference_note"]:
        parts.append(f'<p class="aun-note">{esc(it["reference_note"])}</p>')
    parts.append("</li>")
    return "".join(parts)


DIV = '<div class="aun-div" aria-hidden="true">۞</div>'

body = [
    f"<style>{' '.join(line.strip() for line in CSS.strip().splitlines())}</style>",
    '<div class="aun">',
    '<div class="aun-head">',
    '<h1 class="aun-title"><span class="aun-ar" lang="ar">الأسماء الحسنى</span>Asma ul Husna</h1>',
    f'<a class="aun-btn" href="{APP_URL}" target="_blank" rel="noopener">Open the App ↗</a>',
    "</div>",
    '<div class="aun-intro"><p class="aun-ar" lang="ar">وَلِلَّهِ الْأَسْمَاءُ الْحُسْنَىٰ فَادْعُوهُ بِهَا</p>'
    "<p>“To Allah belong the best names, so call upon Him by them.” (al-A'raf 7:180)</p></div>",
    DIV,
    '<ol class="aun-list">',
    DIV.join(item(it, i) for i, it in enumerate(src["items"])),
    "</ol>",
    DIV,
    '<div class="aun-cta"><h2>Use the app</h2>'
    "<p>Read, search and reflect on the 99 Names on your phone: works offline, with themes, fonts and auto scroll.</p>"
    f'<a class="aun-btn" href="{APP_URL}" target="_blank" rel="noopener">Open Asma ul Husna ↗</a></div>',
    DIV,
    '<div class="aun-about"><h2>About</h2>',
    f"<p><strong>{esc(src['title'])}</strong></p>",
    "<h3>Virtue of the names</h3>",
    "".join(f'<blockquote>{esc(b["text"])} <span class="aun-src">{esc(b["source"])}</span></blockquote>'
            for b in src["collection_benefits"]),
    "<h3>Sources</h3>",
    f"<p>{esc(src['list_source'])}.</p>",
    # The note's last sentence is an instruction to the publisher, not content for readers.
    "<p>" + esc(src["verification_note"].replace(" Have an 'alim proofread before release.", "")) + "</p>",
    "</div>",
    "</div>",
]
snippet = "\n".join(body) + "\n"
# Latin fonts lack the ﷺ glyph; render it with the Arabic font.
snippet = snippet.replace("ﷺ", '<span class="aun-ar">ﷺ</span>')

out = ROOT / "wordpress"
out.mkdir(exist_ok=True)
(out / "asma-ul-husna.html").write_text(snippet, encoding="utf-8")
(out / "preview.html").write_text(
    "<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
    "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
    "<title>Asma ul Husna (WordPress preview)</title>"
    "<style>body{margin:0;padding:32px 0;background:#fff;font-family:Georgia,serif}</style></head><body>\n"
    + snippet + "</body></html>\n",
    encoding="utf-8",
)
print("wrote wordpress/asma-ul-husna.html and wordpress/preview.html")
