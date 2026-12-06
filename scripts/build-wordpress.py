#!/usr/bin/env python3
"""Build wordpress/asma-ul-husna.html: a self-contained snippet for a WordPress
"Custom HTML" block, from data/asma_ul_husna.json and data/categories.json.

Every style is an inline style="" attribute. WordPress strips <style> blocks for
many sites and roles (it then shows the CSS as text), but keeps inline styles.
The output has no line breaks, so the Classic editor cannot insert <p>/<br> into it.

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
GREEN, GOLD, MUTED = "#0f6b4f", "#b08a2e", "#52606d"
AR_FONT = "font-family:Amiri,'Traditional Arabic','Noto Naskh Arabic','Geeza Pro',serif"


def esc(s):
    return html.escape(s, quote=True)


def tag(name, style, content="", **attrs):
    extra = "".join(f' {k.rstrip("_")}="{esc(v)}"' for k, v in attrs.items())
    return f'<{name} style="{style}"{extra}>{content}</{name}>'


def ar(text, style):
    return tag("span", f"{AR_FONT};{style}", esc(text), lang="ar", dir="rtl")


def button(label):
    return tag("a", f"display:inline-block;padding:10px 18px;border-radius:999px;background:{GREEN};color:#ffffff;"
               "font-weight:700;font-size:15px;line-height:1.3;text-decoration:none",
               esc(label), href=APP_URL, target="_blank", rel="noopener")


def quran_link(ref):
    sura, ayah = ref.split(":")
    return tag("a", f"color:{GREEN};font-weight:600", esc(ref), href=f"https://quran.com/{sura}/{ayah}",
               target="_blank", rel="noopener")


def source(text):
    return tag("span", "display:block;font-size:0.85em;color:#a16207;font-weight:600", esc(text))


# A gold line with an ornament in the middle.
DIVIDER = (
    '<div aria-hidden="true" style="display:flex;align-items:center;margin:22px 0">'
    f'<span style="flex:1;height:1px;background:#e2cf9f"></span>'
    f'<span style="padding:0 12px;color:{GOLD};font-size:20px;line-height:1">۞</span>'
    f'<span style="flex:1;height:1px;background:#e2cf9f"></span></div>'
)

P = "margin:0;padding:0"


def item(it, i):
    c = COLORS[i % len(COLORS)]
    theme = cats["themes"][cats["names"][str(it["id"])]["theme"]]
    num = tag("span", f"flex:none;display:inline-block;width:40px;height:40px;line-height:40px;border-radius:50%;"
              f"background:{c};color:#ffffff;text-align:center;font-weight:700;font-size:15px;margin-right:14px",
              str(it["id"]))
    names = tag("span", "display:block;flex:1;min-width:180px",
                tag("span", f"display:block;color:{c};font-size:1.25em;font-weight:700;line-height:1.3",
                    esc(it["transliteration"]))
                + tag("span", f"display:block;color:{MUTED};font-weight:600", esc(it["meaning"])))
    arabic = ar(it["arabic"], f"margin-left:auto;padding-left:12px;color:{c};font-size:2.1em;line-height:1.5")
    parts = [
        tag("div", "display:flex;flex-wrap:wrap;align-items:center", num + names + arabic),
        tag("p", f"{P};margin-top:10px", esc(it["description"])),
    ]
    if it["benefits"]:
        parts.append(tag("div", f"margin-top:10px;padding:10px 14px;background:#fdf8ec;border-left:4px solid {GOLD};"
                         "border-radius:8px",
                         "".join(tag("p", f"{P};margin-bottom:6px", esc(b["text"]) + source(b["source"]))
                                 for b in it["benefits"])))
    meta = tag("span", f"display:inline-block;margin-right:8px;padding:1px 10px;border-radius:999px;color:{c};"
               f"background:{c}18;font-weight:600", esc(theme["label"]))
    if it["quran_references"]:
        meta += "Qur'an " + ", ".join(quran_link(r) for r in it["quran_references"])
    parts.append(tag("p", f"{P};margin-top:8px;font-size:0.88em;color:#616e7c", meta))
    if it["reference_note"]:
        parts.append(tag("p", f"{P};margin-top:6px;font-size:0.88em;color:#7b8794;font-style:italic",
                         esc(it["reference_note"])))
    return tag("li", P + ";list-style:none", "".join(parts), id=f"name-{it['id']}")


def heading(text, size="1.35em", color=GREEN):
    return tag("h2", f"{P};margin-bottom:10px;color:{color};font-size:{size};line-height:1.3", esc(text))


def subheading(text):
    return tag("h3", f"{P};margin:18px 0 8px;color:#b45309;font-size:1em;text-transform:uppercase;"
               "letter-spacing:0.06em", esc(text))


EMAIL = "sazakir12@gmail.com"
DISCLAIMER = ("This content was compiled with care from the sources cited above, but it may contain errors "
              "in the Arabic, transliteration, meanings, references or benefits. It is not a religious ruling. "
              "Please verify with qualified scholars, and send corrections to the developer.")

about = (
    heading("About")
    + tag("p", f"{P};margin-bottom:10px", tag("strong", "", esc(src["title"])))
    + subheading("Virtue of the names")
    + "".join(tag("div", f"margin:0 0 10px;padding:10px 14px;border-left:4px solid {GREEN};background:#f5f7fa;"
                  "border-radius:8px", esc(b["text"]) + source(b["source"])) for b in src["collection_benefits"])
    + subheading("Sources")
    + tag("p", f"{P};margin-bottom:10px", esc(src["list_source"]) + ".")
    # The note's last sentence is an instruction to the publisher, not content for readers.
    + tag("p", P, esc(src["verification_note"].replace(" Have an 'alim proofread before release.", "")))
    + subheading("Disclaimer")
    + tag("div", "margin:0;padding:10px 14px;border-left:4px solid #c0392b;background:#fdf3f2;border-radius:8px",
          tag("p", f"{P};margin-bottom:8px", esc(DISCLAIMER))
          + tag("p", P, "Developer contact: "
                + tag("a", f"color:{GREEN};font-weight:600", esc(EMAIL), href=f"mailto:{EMAIL}")))
)

snippet = tag(
    "div",
    "max-width:800px;margin:0 auto;padding:0 16px;box-sizing:border-box;color:#1f2933;font-size:17px;line-height:1.65",
    # Button at the top right
    tag("div", "text-align:right;margin-bottom:6px", button("Open the App ↗"))
    + tag("h1", f"{P};color:{GREEN};font-size:1.9em;line-height:1.2",
          ar("الأسماء الحسنى", f"display:block;text-align:left;color:{GOLD};font-size:1.05em;font-weight:400;line-height:1.5")
          + "Asma ul Husna")
    + tag("div", "text-align:center;margin:18px 0 6px",
          tag("p", P, ar("وَلِلَّهِ الْأَسْمَاءُ الْحُسْنَىٰ فَادْعُوهُ بِهَا", f"color:{GREEN};font-size:1.9em;line-height:1.8"))
          + tag("p", f"{P};color:{MUTED};font-style:italic",
                "“To Allah belong the best names, so call upon Him by them.” (al-A'raf 7:180)"))
    + DIVIDER
    + tag("ol", f"{P};list-style:none", DIVIDER.join(item(it, i) for i, it in enumerate(src["items"])))
    + DIVIDER
    + tag("div", "text-align:center;padding:22px 16px;background:#eef9f3;border-radius:16px",
          heading("Use the app", "1.35em")
          + tag("p", f"{P};margin-bottom:14px;color:{MUTED}",
                "Read, search and reflect on the 99 Names on your phone: works offline, with themes, fonts and auto scroll.")
          + button("Open Asma ul Husna ↗"))
    + DIVIDER
    + tag("div", "", about),
)
# Latin fonts lack the ﷺ glyph; render it with an Arabic font.
snippet = snippet.replace("ﷺ", f'<span style="{AR_FONT}">ﷺ</span>')
assert "\n" not in snippet and "<style" not in snippet

out = ROOT / "wordpress"
out.mkdir(exist_ok=True)
(out / "asma-ul-husna.html").write_text(snippet + "\n", encoding="utf-8")
(out / "preview.html").write_text(
    "<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
    "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
    "<title>Asma ul Husna (WordPress preview)</title></head>"
    "<body style=\"margin:0;padding:32px 0;background:#fff;font-family:Georgia,serif\">\n"
    + snippet + "\n</body></html>\n",
    encoding="utf-8",
)
print("wrote wordpress/asma-ul-husna.html and wordpress/preview.html")
