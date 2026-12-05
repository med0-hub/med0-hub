from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)
GREEN = "#7CFF9B"
MUTED = "#9AA7A0"
BG = "#0B0F0D"
PANEL = "#111A14"
BORDER = "#263B2D"

header = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="330" viewBox="0 0 1200 330" role="img" aria-label="MED0-HUB software developer banner">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#102318"/><stop offset="1" stop-color="#080B09"/></linearGradient><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#24412D" stroke-width="1" opacity=".38"/></pattern><filter id="glow"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
<rect width="1200" height="330" rx="24" fill="url(#g)"/><rect width="1200" height="330" rx="24" fill="url(#grid)"/><rect x="18" y="18" width="1164" height="294" rx="18" fill="none" stroke="{GREEN}" stroke-opacity=".45"/>
<circle cx="1010" cy="160" r="118" fill="#15351F" opacity=".42"/><circle cx="1010" cy="160" r="82" fill="none" stroke="{GREEN}" stroke-opacity=".25" stroke-dasharray="5 10"/><path d="M925 160h170M1010 75v170" stroke="{GREEN}" opacity=".15"/>
<text x="78" y="92" fill="{GREEN}" font-family="monospace" font-size="20">&gt; whoami</text><text x="76" y="166" fill="#F1F5F2" font-family="monospace" font-size="62" font-weight="700">MED0-HUB</text><text x="80" y="211" fill="{MUTED}" font-family="monospace" font-size="23">MOHAMED  /  1337 STUDENT  /  SOFTWARE DEVELOPER</text>
<text x="80" y="270" fill="{GREEN}" font-family="monospace" font-size="19" filter="url(#glow)">learn();  build();  debug();  repeat();</text>
<g transform="translate(960 112)" fill="none" stroke="{GREEN}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)"><path d="M-42 -25L-5 0L-42 25"/><path d="M10 29H58"/></g>
<g fill="{GREEN}" opacity=".65"><rect x="1120" y="54" width="8" height="8"/><rect x="1144" y="78" width="5" height="5"/><rect x="1080" y="245" width="7" height="7"/><rect x="870" y="65" width="5" height="5"/></g></svg>'''
(ASSETS / "header.svg").write_text(header, encoding="utf-8")

projects = [
    ("libft", "C LIBRARY", "Recreating standard C library functions and building reusable utilities.", "C", "https://github.com/med0-hub/libft"),
    ("ft_printf", "VARIADIC FUNCTIONS", "A custom printf implementation built with C variadic arguments.", "C", "https://github.com/med0-hub/ft_printf"),
    ("get_next_line", "FILE DESCRIPTORS", "Reading input one line at a time from a file descriptor.", "C", "https://github.com/med0-hub/get_next_line"),
    ("push_swap", "ALGORITHMS", "Sorting integer data with a restricted set of stack operations.", "C", "https://github.com/med0-hub/push_swap"),
]
for name, tag, desc, lang, url in projects:
    card = f'''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="190" viewBox="0 0 560 190" role="img" aria-label="{escape(name)} project card"><rect x="2" y="2" width="556" height="186" rx="18" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/><rect x="22" y="22" width="7" height="146" rx="3" fill="{GREEN}"/><text x="48" y="55" fill="{GREEN}" font-family="monospace" font-size="14">{escape(tag)}</text><text x="48" y="94" fill="#F1F5F2" font-family="monospace" font-size="29" font-weight="700">{escape(name)}</text><text x="48" y="127" fill="{MUTED}" font-family="sans-serif" font-size="15">{escape(desc)}</text><rect x="48" y="145" width="38" height="23" rx="11" fill="#1C3324"/><text x="67" y="161" text-anchor="middle" fill="{GREEN}" font-family="monospace" font-size="12">{lang}</text><text x="510" y="160" text-anchor="end" fill="{GREEN}" font-family="monospace" font-size="13">VIEW REPO ↗</text></svg>'''
    (ASSETS / f"{name}.svg").write_text(card, encoding="utf-8")

print("Generated header.svg and four project cards in assets/.")
