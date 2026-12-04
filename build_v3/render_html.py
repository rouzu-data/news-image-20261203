import json, html
from pathlib import Path

root = Path(r"F:\Work-Tools\dev-workspace\news-dec03")
data = json.loads((root / "build_v3/stories.json").read_text(encoding="utf-8"))
paths = json.loads((root / "build_v3/world_paths.min.json").read_text(encoding="utf-8"))
E = html.escape

REG = {
    "ASIA-PACIFIC": "#C75B12",
    "AMERICAS": "#1E6FA3",
    "MIDDLE EAST": "#B88900",
    "EUROPE": "#5B4A9E",
    "AFRICA": "#2E7A4F",
    "WORLD": "#A1334B",
}
REG2 = {
    "ASIA-PACIFIC": "#F4E3D3",
    "AMERICAS": "#DCECF7",
    "MIDDLE EAST": "#F5EBCB",
    "EUROPE": "#E6E0F4",
    "AFRICA": "#DCEFE2",
    "WORLD": "#F3DCE2",
}

ART = {
    "kyiv": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">
<defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22324a"/><stop offset="1" stop-color="#0f1724"/></linearGradient></defs>
<rect width="320" height="90" fill="url(#g1)"/>
<rect x="0" y="62" width="320" height="28" fill="#1f2937"/>
<g fill="#334155"><rect x="18" y="28" width="34" height="34"/><rect x="58" y="20" width="46" height="42"/><rect x="110" y="30" width="30" height="32"/><rect x="170" y="24" width="40" height="38"/><rect x="220" y="18" width="52" height="44"/><rect x="280" y="30" width="28" height="32"/></g>
<g fill="#fbbf24" opacity=".9"><rect x="66" y="28" width="5" height="5"/><rect x="78" y="36" width="5" height="5"/><rect x="230" y="26" width="5" height="5"/><rect x="244" y="34" width="5" height="5"/></g>
<circle cx="150" cy="44" r="18" fill="#ef4444" opacity=".35"/><circle cx="150" cy="44" r="9" fill="#f59e0b" opacity=".8"/>
<path d="M150 18 L156 36 L150 32 L144 36 Z" fill="#f8fafc"/>
</svg>""",
    "palmyra": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">
<defs><linearGradient id="g2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7c5a2d"/><stop offset="1" stop-color="#3f2a12"/></linearGradient></defs>
<rect width="320" height="90" fill="url(#g2)"/>
<rect x="0" y="64" width="320" height="26" fill="#b08a57"/>
<g fill="#e7d3b1" opacity=".95"><rect x="52" y="34" width="10" height="30"/><rect x="72" y="34" width="10" height="30"/><rect x="92" y="34" width="10" height="30"/><rect x="112" y="34" width="10" height="30"/><rect x="132" y="34" width="10" height="30"/></g>
<rect x="46" y="28" width="102" height="8" fill="#f3e2c7"/>
<path d="M210 64 L230 40 L250 64 Z" fill="#6b4f2a"/><path d="M240 64 L262 36 L284 64 Z" fill="#7b5b31"/>
<circle cx="270" cy="24" r="10" fill="#fde68a" opacity=".9"/>
</svg>""",
    "nepal": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">
<defs><linearGradient id="g3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#334155"/><stop offset="1" stop-color="#0f172a"/></linearGradient></defs>
<rect width="320" height="90" fill="url(#g3)"/>
<path d="M0 70 L55 38 L95 58 L140 28 L185 52 L235 34 L320 70 L320 90 L0 90 Z" fill="#475569"/>
<path d="M30 70 L75 46 L110 62 L150 40 L190 60 L240 44 L290 70" fill="none" stroke="#cbd5e1" stroke-width="2" opacity=".5"/>
<rect x="130" y="56" width="60" height="16" fill="#1e293b"/><rect x="138" y="60" width="8" height="12" fill="#f8fafc"/><rect x="152" y="60" width="8" height="12" fill="#f8fafc"/><rect x="166" y="60" width="8" height="12" fill="#f8fafc"/>
<circle cx="268" cy="20" r="8" fill="#e2e8f0"/>
</svg>""",
    "haiti": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">
<defs><linearGradient id="g4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d4ed8"/><stop offset="1" stop-color="#1e3a8a"/></linearGradient></defs>
<rect width="320" height="90" fill="url(#g4)"/>
<rect x="0" y="60" width="320" height="30" fill="#0f766e" opacity=".55"/>
<g fill="#dbeafe"><rect x="28" y="30" width="4" height="34"/><rect x="22" y="30" width="16" height="10"/><rect x="22" y="35" width="16" height="5" fill="#ef4444"/></g>
<circle cx="160" cy="42" r="20" fill="#eff6ff" opacity=".18"/><text x="160" y="47" text-anchor="middle" font-size="20" font-family="Arial" font-weight="700" fill="#ffffff">UN</text>
<g fill="#93c5fd" opacity=".8"><rect x="230" y="38" width="18" height="26"/><rect x="252" y="32" width="18" height="32"/><rect x="274" y="42" width="18" height="22"/></g>
</svg>""",
    "drc": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">
<defs><linearGradient id="g5" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#365314"/><stop offset="1" stop-color="#1a2e05"/></linearGradient></defs>
<rect width="320" height="90" fill="url(#g5)"/>
<rect x="0" y="66" width="320" height="24" fill="#3f6212"/>
<path d="M20 66 C40 50,60 50,80 66 C100 50,120 50,140 66 C160 50,180 50,200 66 C220 50,240 50,260 66 C280 50,300 50,320 66" fill="none" stroke="#84cc16" stroke-width="3" opacity=".5"/>
<g fill="#fef08a"><circle cx="95" cy="52" r="3"/><circle cx="160" cy="46" r="3"/><circle cx="225" cy="50" r="3"/></g>
<path d="M250 24 l8 8 -8 8 -8-8z" fill="#f97316"/>
</svg>""",
    "unhcr": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">
<defs><linearGradient id="g6" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f766e"/><stop offset="1" stop-color="#134e4a"/></linearGradient></defs>
<rect width="320" height="90" fill="url(#g6)"/>
<rect x="0" y="64" width="320" height="26" fill="#115e59"/>
<g fill="#ccfbf1" opacity=".9"><path d="M70 64 L90 44 L110 64 Z"/><rect x="84" y="52" width="12" height="12" fill="#134e4a"/></g>
<g fill="#99f6e4" opacity=".85"><circle cx="160" cy="36" r="12"/><path d="M160 48 L160 64 M150 56 L170 56" stroke="#99f6e4" stroke-width="3"/></g>
<g fill="#5eead4" opacity=".7"><rect x="230" y="40" width="28" height="24" rx="2"/><rect x="262" y="46" width="24" height="18" rx="2"/></g>
</svg>""",
    "eu": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">
<defs><linearGradient id="g7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e3a8a"/><stop offset="1" stop-color="#172554"/></linearGradient></defs>
<rect width="320" height="90" fill="url(#g7)"/>
<circle cx="160" cy="45" r="28" fill="#1d4ed8" opacity=".35"/>
<g fill="#facc15">
<circle cx="160" cy="22" r="2.5"/><circle cx="171" cy="25" r="2.5"/><circle cx="179" cy="33" r="2.5"/><circle cx="182" cy="44" r="2.5"/><circle cx="179" cy="55" r="2.5"/><circle cx="171" cy="63" r="2.5"/><circle cx="160" cy="66" r="2.5"/><circle cx="149" cy="63" r="2.5"/><circle cx="141" cy="55" r="2.5"/><circle cx="138" cy="44" r="2.5"/><circle cx="141" cy="33" r="2.5"/><circle cx="149" cy="25" r="2.5"/>
</g>
<rect x="0" y="72" width="320" height="18" fill="#0f172a" opacity=".35"/>
</svg>""",
    "mexico": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">
<defs><linearGradient id="g8" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7f1d1d"/><stop offset="1" stop-color="#450a0a"/></linearGradient></defs>
<rect width="320" height="90" fill="url(#g8)"/>
<rect x="0" y="64" width="320" height="26" fill="#27272a"/>
<g fill="#d4d4d8"><rect x="46" y="34" width="34" height="30" rx="2"/><rect x="130" y="28" width="60" height="36" rx="2"/><rect x="238" y="36" width="30" height="28" rx="2"/></g>
<g fill="#fef08a" opacity=".8"><circle cx="63" cy="45" r="4"/><circle cx="160" cy="42" r="5"/><circle cx="253" cy="46" r="4"/></g>
<path d="M0 64 L320 64" stroke="#f87171" stroke-width="2" opacity=".5"/>
</svg>""",
    "papua": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">
<defs><linearGradient id="g9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14532d"/><stop offset="1" stop-color="#052e16"/></linearGradient></defs>
<rect width="320" height="90" fill="url(#g9)"/>
<path d="M0 72 C40 58,70 58,110 72 C150 58,180 58,220 72 C260 58,290 58,320 72 L320 90 L0 90 Z" fill="#166534"/>
<g stroke="#86efac" stroke-width="3" fill="none" opacity=".7"><path d="M60 72 L60 42 M60 50 L48 40 M60 54 L72 44"/><path d="M160 72 L160 38 M160 48 L148 38 M160 52 L172 42"/><path d="M255 72 L255 44 M255 52 L243 42 M255 56 L267 46"/></g>
<circle cx="280" cy="22" r="9" fill="#fde68a" opacity=".85"/>
</svg>""",
    "gaza": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">
<defs><linearGradient id="g10" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#475569"/><stop offset="1" stop-color="#1e293b"/></linearGradient></defs>
<rect width="320" height="90" fill="url(#g10)"/>
<rect x="0" y="66" width="320" height="24" fill="#334155"/>
<g fill="#cbd5e1" opacity=".9"><rect x="36" y="40" width="54" height="26"/><rect x="110" y="34" width="44" height="32"/><rect x="174" y="42" width="52" height="24"/></g>
<g fill="#f8fafc"><rect x="246" y="46" width="26" height="20"/><rect x="259" y="40" width="2" height="6"/><rect x="252" y="40" width="16" height="2"/></g>
<path d="M20 66 L300 66" stroke="#94a3b8" stroke-width="2"/>
</svg>""",
    "sudan": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">
<defs><linearGradient id="g11" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#92400e"/><stop offset="1" stop-color="#451a03"/></linearGradient></defs>
<rect width="320" height="90" fill="url(#g11)"/>
<rect x="0" y="68" width="320" height="22" fill="#a16207" opacity=".55"/>
<path d="M0 68 C50 58,90 58,140 68 C190 58,230 58,320 68" fill="none" stroke="#fde68a" stroke-width="2" opacity=".4"/>
<g fill="#fef3c7" opacity=".85"><path d="M80 68 L95 52 L110 68 Z"/><path d="M150 68 L168 48 L186 68 Z"/><path d="M225 68 L240 54 L255 68 Z"/></g>
<circle cx="278" cy="24" r="10" fill="#fbbf24" opacity=".8"/>
</svg>""",
}


def art_for(lead):
    key = {
        1: "kyiv", 2: "palmyra", 3: "nepal", 4: "haiti", 5: "drc", 6: "unhcr",
        7: "eu", 8: "mexico", 9: "papua", 10: "gaza", 11: "sudan",
    }.get(lead["n"], "unhcr")
    return ART[key]


def lead_card(l):
    c = REG.get(l["region"], "#334155")
    bg = REG2.get(l["region"], "#eef2f7")
    return f"""<article class="lead">
  <div class="art">{art_for(l)}</div>
  <div class="body">
    <div class="kicker" style="color:{c}">{E(l['kicker'])}</div>
    <h2>{E(l['headline'])}</h2>
    <p>{E(l['summary'])}</p>
    <div class="meta">
      <span class="src">{E(l['source'])}</span>
      <span class="badge">{E(l['badge'])}</span>
      <span class="pill" style="background:{bg};color:{c};border-color:{c}55">{E(l['pill'])}</span>
    </div>
  </div>
</article>"""


def kpi_box(k, i):
    return f"""<div class="kpi{' kpi-last' if i==5 else ''}"><div class="num">{E(k['num'])}</div><div class="lbl">{E(k['label'])}</div></div>"""


def sec_item(s):
    return f"""<div class="sec"><span class="n">{s['n']}.</span><span class="t">{E(s['text'])}</span><span class="sb">{E(s['source'])}</span></div>"""


def date_item(d):
    return f"""<div class="dc"><span class="dc-date">{E(d['date'])}</span><span class="dc-ev">{E(d['event'])}</span><span class="dc-r">{E(d['reason'])}</span></div>"""


kpis = "".join(kpi_box(k, i) for i, k in enumerate(data["kpi"]))
leads = "".join(lead_card(l) for l in data["leads"])
secondary = data["secondary"]
sec_left = "".join(sec_item(s) for s in secondary[:9])
sec_right = "".join(sec_item(s) for s in secondary[9:])
datecheck = "".join(date_item(d) for d in data["date_check"])

world_paths = "".join(f'<path d="{p}"/>' for p in paths)
pins = []
for l in data["leads"]:
    x, y = l["pin"]
    c = REG.get(l["region"], "#334155")
    pins.append(f'<g><circle cx="{x}" cy="{y}" r="8" fill="{c}" stroke="#fff" stroke-width="2"/><text x="{x}" y="{y+3}" text-anchor="middle" font-size="7.5" font-family="Arial" font-weight="700" fill="#fff">{l["n"]}</text></g>')
legend = "".join(
    f'<span class="lg"><i style="background:{c}"></i>{E(r)}</span>' for r, c in REG.items() if r != "WORLD"
)

page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>THE WORLD IN ONE DAY — Thursday 3 December 2026</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1024px;height:1024px;overflow:hidden;background:#f4f1ea;font-family:Arial,Helvetica,sans-serif;color:#142033}}
.page{{width:1024px;height:1024px;padding:10px;display:flex;flex-direction:column;gap:5px}}
.mast{{background:#10243f;color:#fff;padding:8px 12px 6px;border-radius:2px}}
.mast .eyebrow{{font-size:11px;letter-spacing:2px;color:#9fd3ff;font-weight:700}}
.mast h1{{font-family:Georgia,'Times New Roman',serif;font-size:40px;line-height:.95;letter-spacing:-1px;margin-top:1px}}
.mast .sub{{display:flex;justify-content:space-between;align-items:end;margin-top:4px;border-top:1px solid #ffffff33;padding-top:4px}}
.mast .date{{font-family:Georgia,'Times New Roman',serif;font-size:22px;font-weight:700}}
.mast .note{{font-size:11px;letter-spacing:1px;color:#d7e8f7;text-align:right}}
.kpis{{display:grid;grid-template-columns:repeat(6,1fr);gap:6px}}
.kpi{{background:#fff;border:1px solid #cfd8e3;border-top:4px solid #10243f;padding:5px 4px;text-align:center}}
.kpi .num{{font-family:Georgia,'Times New Roman',serif;font-size:28px;line-height:1;font-weight:700;color:#10243f}}
.kpi .lbl{{font-size:8px;line-height:1.15;font-weight:700;letter-spacing:.5px;color:#334155;margin-top:3px}}
.grid{{display:grid;grid-template-columns:1.55fr 1fr;gap:6px;min-height:0;flex:1}}
.leads{{display:grid;grid-template-columns:repeat(2,1fr);gap:5px}}
.lead{{background:#fff;border:1px solid #ccd6e2;display:flex;flex-direction:column;min-height:0;overflow:hidden}}
.art{{height:58px;border-bottom:1px solid #d7dde5;background:#dde5ef}}
.art svg{{display:block;width:100%;height:100%}}
.body{{padding:5px 6px;display:flex;flex-direction:column;gap:2px;flex:1}}
.kicker{{font-size:8px;font-weight:700;letter-spacing:.7px}}
.lead h2{{font-family:Georgia,'Times New Roman',serif;font-size:14px;line-height:1.02;letter-spacing:-.2px;color:#10243f}}
.lead p{{font-size:9.5px;line-height:1.25;color:#24364d;flex:1}}
.meta{{display:flex;gap:4px;align-items:center;flex-wrap:wrap;margin-top:1px}}
.src{{font-size:7.5px;font-weight:700;color:#475569;letter-spacing:.4px}}
.badge{{font-size:7px;font-weight:700;color:#166534;background:#e8f5ec;border:1px solid #b7dcc3;padding:1px 4px;border-radius:2px}}
.pill{{font-size:7px;font-weight:700;padding:1px 4px;border-radius:10px;border:1px solid}}
.right{{display:flex;flex-direction:column;gap:5px;min-height:0}}
.mapbox,.secbox,.dcbox{{background:#fff;border:1px solid #ccd6e2}}
.maptitle,.sectitle,.dctitle{{background:#10243f;color:#fff;font-size:10px;font-weight:700;letter-spacing:1px;padding:4px 7px}}
.map{{padding:4px;background:#eef4fb}}
.map svg{{width:100%;height:168px;display:block;background:#dceaf7;border:1px solid #bfd0e3}}
.map .land path{{fill:#f8fafc;stroke:#8fa6bf;stroke-width:.7}}
.legend{{display:flex;flex-wrap:wrap;gap:4px 8px;padding:4px 6px;border-top:1px solid #dde5ee}}
.lg{{font-size:7.5px;color:#334155;font-weight:700;display:inline-flex;align-items:center;gap:4px}}
.lg i{{width:8px;height:8px;border-radius:50%;display:inline-block}}
.secs{{display:grid;grid-template-columns:1fr 1fr;gap:0 8px;padding:5px 6px}}
.sec{{font-size:8.8px;line-height:1.25;padding:2px 0;border-bottom:1px solid #edf2f7;color:#1f3248}}
.sec .n{{font-weight:700;color:#10243f;margin-right:3px}}
.sec .sb{{font-size:7px;font-weight:700;color:#5b6b80;margin-left:4px}}
.dcs{{padding:4px 6px;display:grid;gap:2px}}
.dc{{font-size:7.8px;line-height:1.2;color:#334155;display:grid;grid-template-columns:58px 1.1fr 1.7fr;gap:4px;border-bottom:1px solid #edf2f7;padding:1px 0}}
.dc-date{{font-weight:700;color:#a1334b}} .dc-ev{{font-weight:700;color:#10243f}}
.footer{{font-size:7.5px;color:#5a6b80;text-align:right;padding:0 2px}}
</style></head><body>
<div class="page">
  <header class="mast">
    <div class="eyebrow">GLOBAL DAILY BRIEFING</div>
    <h1>THE WORLD IN ONE DAY</h1>
    <div class="sub"><div class="date">Thursday 3 December 2026</div><div class="note">11 LEAD STORIES · 18 DIGEST ITEMS · 6 REGIONS<br>VERIFIED 3 DECEMBER EVENTS ONLY</div></div>
  </header>
  <section class="kpis">{kpis}</section>
  <section class="grid">
    <div class="leads">{leads}</div>
    <div class="right">
      <div class="mapbox">
        <div class="maptitle">GLOBAL STORY MAP</div>
        <div class="map"><svg viewBox="0 0 1000 500" xmlns="http://www.w3.org/2000/svg" aria-label="World map with story pins"><rect width="1000" height="500" fill="#dceaf7"/><g class="land">{world_paths}</g><g class="pins">{''.join(pins)}</g></svg></div>
        <div class="legend">{legend}</div>
      </div>
      <div class="secbox">
        <div class="sectitle">WORLD DIGEST</div>
        <div class="secs"><div>{sec_left}</div><div>{sec_right}</div></div>
      </div>
      <div class="dcbox">
        <div class="dctitle">DATE CHECK — EVENTS NOT FROM 3 DECEMBER</div>
        <div class="dcs">{datecheck}</div>
      </div>
    </div>
  </section>
  <div class="footer">Sources: AP, Reuters, AFP, BBC, UN agencies · All lead stories verified as 3 December 2026 UTC.</div>
</div>
</body></html>"""

poster = root / "build_v3/poster.html"
poster.write_text(page, encoding="utf-8")
print("wrote", poster)

# Render poster.html to entry.png using Edge headless (deterministic screenshot)
import subprocess, shutil, sys
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
shot = root / "build_v3/_render_shot.png"
url = poster.resolve().as_uri()
cmd = [edge, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--screenshot={shot}", "--window-size=1024,1024", url]
subprocess.run(cmd, check=True, capture_output=True)
entry = root / "entry.png"
shutil.copyfile(shot, entry)
shot.unlink(missing_ok=True)
print("wrote", entry, entry.stat().st_size)
