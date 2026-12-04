import json, re, html
from pathlib import Path
root=Path(r"F:\Work-Tools\dev-workspace\news-dec03")
data=json.loads((root/'build_v3/stories.json').read_text(encoding='utf-8'))
paths=json.loads((root/'build_v3/world_paths.min.json').read_text(encoding='utf-8'))
E=html.escape
REG={'ASIA-PACIFIC':'#C75B12','AMERICAS':'#1E6FA3','MIDDLE EAST':'#B88900','EUROPE':'#5B4A9E','AFRICA':'#2E7A4F','WORLD':'#A1334B'}
REG2={'ASIA-PACIFIC':'#F4E3D3','AMERICAS':'#DCECF7','MIDDLE EAST':'#F5EBCB','EUROPE':'#E6E0F4','AFRICA':'#DCEFE2','WORLD':'#F3DCE2'}

def art(kind,c):
    common=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 90" preserveAspectRatio="none" width="100%" height="100%">'
    defs='<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22324a"/><stop offset="1" stop-color="#0f1724"/></linearGradient><linearGradient id="glow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f59e0b" stop-opacity=".9"/><stop offset="1" stop-color="#ef4444" stop-opacity=".7"/></linearGradient></defs>'
    if kind=='kyiv':
        return common+defs+'''<rect width="320" height="90" fill="url(#sky)"/><rect x="0" y="70" width="320" height="20" fill="#182131"/>
<g fill="#9fb2c7" stroke="#cbd5e1" stroke-width="0.6"><rect x="18" y="34" width="28" height="36"/><rect x="52" y="26" width="34" height="44"/><rect x="92" y="20" width="46" height="50"/><rect x="144" y="30" width="34" height="40"/><rect x="184" y="24" width="30" height="46"/></g>
<g fill="#334155"><rect x="24" y="40" width="5" height="5"/><rect x="34" y="40" width="5" height="5"/><rect x="60" y="34" width="6" height="6"/><rect x="74" y="34" width="6" height="6"/><rect x="102" y="30" width="8" height="6"/><rect x="116" y="30" width="8" height="6"/><rect x="102" y="42" width="8" height="6"/><rect x="116" y="42" width="8" height="6"/></g>
<path d="M230 14 L276 64 L184 64 Z" fill="url(#glow)" stroke="#fbbf24" stroke-width="1.2"/><circle cx="230" cy="16" r="9" fill="#f59e0b" stroke="#fff" stroke-width="1"/>
<path d="M214 64 L246 64 L230 78 Z" fill="#7c2d12"/><path d="M0 64 L320 64" stroke="#ef4444" stroke-width="1.5" opacity=".45"/></svg>'''
    if kind=='target':
        return common+defs+'''<rect width="320" height="90" fill="#172033"/><path d="M0 72 Q80 66 160 72 T320 72 V90 H0Z" fill="#22324a"/>
<g stroke="#94a3b8" stroke-width="3" fill="none"><path d="M30 66 L88 50 L124 56 L170 40"/><path d="M170 40 L196 34"/></g>
<g fill="#64748b" stroke="#cbd5e1" stroke-width="0.8"><rect x="24" y="56" width="54" height="14" rx="2"/><rect x="86" y="50" width="40" height="14" rx="2"/><rect x="132" y="44" width="44" height="12" rx="2"/></g>
<circle cx="248" cy="44" r="30" fill="none" stroke="#f59e0b" stroke-width="4"/><circle cx="248" cy="44" r="18" fill="none" stroke="#f59e0b" stroke-width="4"/><circle cx="248" cy="44" r="6" fill="#ef4444"/>
<path d="M248 44 L188 28" stroke="#ef4444" stroke-width="3"/><path d="M182 24 l12 0 -6 12 Z" fill="#ef4444"/></svg>'''
    if kind=='gavel':
        return common+defs+'''<rect width="320" height="90" fill="#1b2433"/><rect x="36" y="60" width="248" height="10" fill="#94a3b8"/><rect x="64" y="52" width="192" height="8" fill="#cbd5e1"/>
<g transform="rotate(-18 190 40)"><rect x="150" y="24" width="84" height="24" rx="4" fill="#d97706" stroke="#fde68a" stroke-width="1"/><rect x="186" y="34" width="14" height="44" rx="4" fill="#f59e0b" stroke="#fde68a" stroke-width="1"/></g>
<rect x="242" y="42" width="40" height="18" rx="2" fill="#e2e8f0" stroke="#94a3b8"/><path d="M248 48 h28 M248 53 h20" stroke="#334155" stroke-width="2"/></svg>'''
    if kind=='shield':
        return common+defs+'''<rect width="320" height="90" fill="#18243c"/><path d="M160 10 L202 23 V46 C202 63 184 75 160 83 C136 75 118 63 118 46 V23 Z" fill="#60a5fa" stroke="#dbeafe" stroke-width="1.5"/>
<path d="M160 20 L190 30 V46 C190 58 177 67 160 73 C143 67 130 58 130 46 V30 Z" fill="#1d4ed8"/><path d="M160 32 v28 M146 46 h28" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
<circle cx="66" cy="44" r="18" fill="#f8fafc"/><circle cx="72" cy="39" r="18" fill="#18243c"/><g fill="#e2e8f0" opacity=".9"><rect x="232" y="22" width="54" height="6"/><rect x="255" y="22" width="8" height="46"/></g></svg>'''
    if kind=='flood':
        return common+defs+'''<rect width="320" height="90" fill="#16324a"/><path d="M0 56 Q40 48 80 56 T160 56 T240 56 T320 56 V90 H0Z" fill="#2563eb"/><path d="M0 68 Q40 61 80 68 T160 68 T240 68 T320 68 V90 H0Z" fill="#60a5fa" opacity=".85"/>
<path d="M28 64 L72 38 L116 64 Z" fill="#64748b" stroke="#cbd5e1"/><rect x="58" y="50" width="28" height="18" fill="#94a3b8" stroke="#e2e8f0"/><rect x="66" y="55" width="10" height="13" fill="#334155"/>
<g fill="#94a3b8" stroke="#e2e8f0"><rect x="206" y="36" width="54" height="28"/><rect x="214" y="42" width="8" height="8" fill="#1e293b"/><rect x="230" y="42" width="8" height="8" fill="#1e293b"/><rect x="246" y="42" width="8" height="8" fill="#1e293b"/></g></svg>'''
    if kind=='vote':
        return common+defs+'''<rect width="320" height="90" fill="#1a2335"/><rect x="70" y="52" width="180" height="28" fill="#cbd5e1" stroke="#94a3b8"/><rect x="86" y="16" width="148" height="42" fill="#f8fafc" stroke="#94a3b8"/>
<rect x="148" y="8" width="24" height="50" fill="#334155"/><path d="M128 36 l12 12 24-26" fill="none" stroke="#16a34a" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
<text x="242" y="36" font-size="16" font-family="Arial" font-weight="700" fill="#1d4ed8">134-0</text></svg>'''
    if kind=='arrest':
        return common+defs+'''<rect width="320" height="90" fill="#202938"/><g fill="#e2e8f0"><circle cx="92" cy="32" r="11"/><circle cx="140" cy="32" r="11"/><circle cx="188" cy="32" r="11"/><circle cx="236" cy="32" r="11"/></g>
<g fill="#475569" stroke="#94a3b8"><rect x="78" y="45" width="28" height="28" rx="8"/><rect x="126" y="45" width="28" height="28" rx="8"/><rect x="174" y="45" width="28" height="28" rx="8"/><rect x="222" y="45" width="28" height="28" rx="8"/></g>
<path d="M72 60 H252" stroke="#f59e0b" stroke-width="5"/><rect x="258" y="22" width="34" height="42" fill="#1d4ed8" stroke="#93c5fd"/><text x="275" y="48" text-anchor="middle" font-size="18" fill="#fff" font-family="Arial" font-weight="700">!</text></svg>'''
    if kind=='press':
        return common+defs+'''<rect width="320" height="90" fill="#182335"/><rect x="62" y="20" width="96" height="54" fill="#f8fafc" stroke="#94a3b8"/><g fill="#334155"><rect x="70" y="28" width="80" height="6"/><rect x="70" y="38" width="74" height="4" fill="#64748b"/><rect x="70" y="46" width="74" height="4" fill="#64748b"/><rect x="70" y="54" width="50" height="4" fill="#64748b"/></g>
<circle cx="214" cy="42" r="22" fill="#0ea5e9" stroke="#e0f2fe" stroke-width="2"/><rect x="209" y="30" width="10" height="18" rx="5" fill="#fff"/><rect x="204" y="50" width="20" height="8" rx="4" fill="#fff"/>
<path d="M186 70 L242 70" stroke="#f59e0b" stroke-width="4"/></svg>'''
    if kind=='parliament':
        return common+defs+'''<rect width="320" height="90" fill="#1a2435"/><path d="M160 12 L236 34 V42 H84 V34 Z" fill="#cbd5e1" stroke="#94a3b8"/>
<g fill="#94a3b8" stroke="#cbd5e1"><rect x="98" y="42" width="12" height="30"/><rect x="122" y="42" width="12" height="30"/><rect x="146" y="42" width="12" height="30"/><rect x="170" y="42" width="12" height="30"/><rect x="194" y="42" width="12" height="30"/><rect x="218" y="42" width="12" height="30"/></g>
<rect x="84" y="72" width="152" height="8" fill="#cbd5e1"/><text x="270" y="56" text-anchor="middle" font-size="28" fill="#f59e0b" font-family="Arial" font-weight="700">850</text></svg>'''
    if kind=='debris':
        return common+defs+'''<rect width="320" height="90" fill="#172033"/><g fill="#94a3b8" stroke="#cbd5e1"><rect x="204" y="14" width="58" height="62"/><rect x="212" y="22" width="10" height="10" fill="#1e293b"/><rect x="228" y="22" width="10" height="10" fill="#1e293b"/><rect x="244" y="22" width="10" height="10" fill="#1e293b"/><rect x="212" y="38" width="10" height="10" fill="#1e293b"/><rect x="228" y="38" width="10" height="10" fill="#1e293b"/><rect x="244" y="38" width="10" height="10" fill="#1e293b"/></g>
<path d="M54 18 L142 46 L132 58 L44 30 Z" fill="#ef4444" stroke="#fecaca"/><path d="M142 46 l20 10 -14 10 -14-14 Z" fill="#f59e0b"/>
<g stroke="#fbbf24" stroke-width="4" stroke-linecap="round" fill="none"><path d="M168 64 l10 10 14-8 10 12"/><path d="M188 58 l6 14"/></g></svg>'''

    if kind=='clash':
        return common+defs+'''<rect width="320" height="90" fill="#1f2937"/><path d="M0 74 H320" stroke="#475569" stroke-width="2"/>
<g fill="#64748b" stroke="#cbd5e1" stroke-width="1"><rect x="30" y="40" width="18" height="34"/><rect x="56" y="34" width="18" height="40"/><rect x="82" y="38" width="18" height="36"/></g>
<g fill="#f59e0b"><path d="M150 60 l18-22 8 6-18 22z"/><path d="M176 52 l18-18 7 7-18 18z"/><path d="M202 48 l14-14 6 6-14 14z"/></g>
<g stroke="#ef4444" stroke-width="3" fill="none"><path d="M236 28 l20 20 M256 28 l-20 20"/><circle cx="246" cy="38" r="16"/></g>
<path d="M120 74 l18-18 18 18" fill="#334155" stroke="#94a3b8"/></svg>'''
    if kind=='probe':
        return common+defs+'''<rect width="320" height="90" fill="#1f2937"/><rect x="64" y="22" width="192" height="50" rx="3" fill="#334155" stroke="#94a3b8" stroke-width="2"/>
<g stroke="#e2e8f0" stroke-width="3" stroke-linecap="round"><path d="M82 38 h54"/><path d="M82 48 h86"/><path d="M82 58 h70"/></g>
<circle cx="224" cy="46" r="18" fill="none" stroke="#f59e0b" stroke-width="5"/><path d="M238 60 l14 14" stroke="#f59e0b" stroke-width="5" stroke-linecap="round"/>
<path d="M224 38 v10 l7 4" fill="none" stroke="#f8fafc" stroke-width="3" stroke-linecap="round"/></svg>'''
    return common+f'<rect width="320" height="90" fill="{c}"/></svg>'

ARTMAP=['kyiv','target','gavel','shield','flood','vote','arrest','press','clash','debris','probe']

def lead_card(item, cls):
    c=REG[item['region']]
    bg=REG2[item['region']]
    art_svg=art(ARTMAP[item['n']-1],c)
    badge_bg='#166534' if item['badge']=='CONFIRMED' else '#92400e'
    return f'''<article class="lead {cls}">
  <div class="art">{art_svg}</div>
  <div class="body">
    <div class="meta"><span class="kicker" style="color:{c}">{E(item['kicker'])}</span><span class="vbadge" style="background:{badge_bg}">{E(item['badge'])}</span></div>
    <h3 class="h">{E(item['headline'])}</h3>
    <p class="sum">{E(item['summary'])}</p>
    <div class="foot"><span class="src">{E(item['source'])}</span><span class="pill" style="background:{bg};color:{c};border:1px solid {c}55">{E(item['pill'])}</span></div>
  </div>
</article>'''

def sec_item(it):
    c=REG[it['region']]
    b='#166534' if it['badge']=='CONFIRMED' else '#92400e'
    return f'''<div class="sec"><span class="dot" style="background:{c}"></span><span class="st">{E(it['headline'])}</span><span class="ss">{E(it['source'])}</span><span class="sb" style="background:{b}">{'CONF' if it['badge']=='CONFIRMED' else 'DISP'}</span></div>'''

# map
def map_svg():
    g=''.join(f'<path d="{p}"/>' for p in paths)
    pins=[]
    labels=[]
    for it in data['leads']:
        x,y=it['pin']
        # transform from 950x530-ish to viewbox 0 0 1000 500
        sx=(x-100)/850*1000
        sy=(y-12)/530*500
        pins.append(f'<g><circle cx="{sx:.1f}" cy="{sy:.1f}" r="14" fill="#dc2626" stroke="#fff" stroke-width="3"/><text x="{sx:.1f}" y="{sy+5:.1f}" text-anchor="middle" font-size="14" font-family="Arial" font-weight="700" fill="#fff">{it["n"]}</text></g>')
        labels.append(f'<div class="lg"><b style="color:#dc2626">{it["n"]}</b> {E(it["place"])}</div>')
    return f'''<svg viewBox="0 0 1000 500" class="map" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="World map with story locations">
<rect width="1000" height="500" fill="#eef4f8"/>
<g fill="#bfd0de" stroke="#f8fafc" stroke-width="0.7">{g}</g>
{''.join(pins)}
</svg>''', ''.join(labels)

map_s, legend = map_svg()
kpis=''.join(f'<div class="kpi"><div class="kn">{E(k["num"])}</div><div class="kl">{E(k["label"])}</div></div>' for k in data['kpi'])
lead_top=''.join(lead_card(x,'top') for x in data['leads'][:3])
lead_mid=''.join(lead_card(x,'mid') for x in data['leads'][3:7])
lead_bot=''.join(lead_card(x,'bot') for x in data['leads'][7:11])
secs=''.join(sec_item(x) for x in data['secondary'])
checks=''.join(f'<div class="dc"><span class="dce">{E(c["event"])}</span><span class="dcd">{E(c["date"])}</span><span class="dcs">{E(c["source"])}</span></div>' for c in data['date_check'])

doc=f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>THE WORLD IN ONE DAY — Thursday 3 December 2026</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1024px;height:1024px;overflow:hidden;background:#f4f1ea;font-family:Arial,Helvetica,sans-serif;color:#142033}}
.page{{width:1024px;height:1024px;padding:10px;display:flex;flex-direction:column;gap:5px}}
.mast{{background:#10243f;color:#fff;padding:8px 12px 6px;border-radius:2px}}
.mast .eyebrow{{font-size:11px;letter-spacing:2px;color:#9fd3ff;font-weight:700}}
.mast h1{{font-family:Georgia,'Times New Roman',serif;font-size:40px;line-height:0.95;letter-spacing:-1px;margin-top:1px}}
.mast .sub{{display:flex;justify-content:space-between;align-items:end;margin-top:4px;border-top:1px solid #ffffff33;padding-top:4px}}
.mast .date{{font-family:Georgia,'Times New Roman',serif;font-size:22px;font-weight:700}}
.mast .note{{font-size:11px;letter-spacing:1px;color:#d7e8f7;text-align:right}}
.kpis{{display:grid;grid-template-columns:repeat(6,1fr);gap:6px}}
.kpi{{background:#fff;border-top:3px solid #b88900;padding:4px 4px;text-align:center;min-height:48px}}
.kn{{font-family:Georgia,'Times New Roman',serif;font-size:26px;line-height:1;font-weight:700;color:#10243f}}
.kl{{font-size:8px;line-height:1.15;font-weight:700;letter-spacing:.3px;margin-top:2px;color:#334155}}
.section{{font-size:9px;font-weight:800;letter-spacing:1.4px;color:#10243f;padding:0 2px}}
.leads-top{{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}}
.leads-mid{{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}}
.leads-bot{{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}}
.lead{{background:#fff;border:1px solid #d6dde5;display:flex;flex-direction:column;min-width:0}}
.art{{width:100%;height:52px;background:#1e293b}}
.art svg{{width:100%;height:100%;display:block}}
.body{{padding:4px 5px;display:flex;flex-direction:column;gap:2px;flex:1}}
.meta{{display:flex;justify-content:space-between;gap:6px;align-items:center}}
.kicker{{font-size:7px;font-weight:800;letter-spacing:.4px;line-height:1.1}}
.vbadge{{font-size:6.5px;color:#fff;padding:1px 3px;font-weight:800;letter-spacing:.3px;white-space:nowrap}}
.h{{font-family:Georgia,'Times New Roman',serif;font-size:13px;line-height:1.02;letter-spacing:-.1px}}
.mid .h,.bot .h{{font-size:11.5px}}
.sum{{font-size:8.6px;line-height:1.2;color:#24364d;flex:1}}
.mid .sum,.bot .sum{{font-size:8px;line-height:1.18}}
.foot{{display:flex;justify-content:space-between;align-items:center;gap:6px;margin-top:2px}}
.src{{font-size:7.5px;font-weight:800;color:#475569;letter-spacing:.3px}}
.pill{{font-size:7px;font-weight:800;padding:1px 4px;white-space:nowrap}}
.bottom{{display:grid;grid-template-columns:1.05fr .95fr;gap:5px;min-height:0;flex:1}}
.panel{{background:#fff;border:1px solid #d6dde5;padding:5px;min-height:0}}
.ptitle{{font-size:10px;font-weight:900;letter-spacing:1.2px;color:#10243f;margin-bottom:4px;border-bottom:2px solid #10243f;padding-bottom:2px}}
.map{{width:100%;height:170px;display:block;border:1px solid #dbe5ee;background:#eef4f8}}
.legend{{display:grid;grid-template-columns:repeat(2,1fr);gap:1px 6px;margin-top:3px}}
.lg{{font-size:8px;color:#24364d;line-height:1.15}}
.lg b{{font-size:9px;margin-right:2px}}
.secs{{display:grid;grid-template-columns:1fr 1fr;gap:2px 8px}}
.sec{{display:flex;gap:4px;align-items:flex-start;font-size:8.3px;line-height:1.15;padding:1px 0;border-bottom:1px solid #edf2f7}}
.dot{{width:7px;height:7px;border-radius:50%;margin-top:3px;flex:0 0 7px}}
.st{{flex:1}}
.ss{{font-size:7px;font-weight:800;color:#64748b;white-space:nowrap}}
.sb{{font-size:6.5px;color:#fff;padding:1px 2px;font-weight:800;letter-spacing:.2px;white-space:nowrap}}
.audit{{background:#fff3cd;border:2px solid #b45309;padding:4px 6px}}
.audit .ptitle{{color:#7c2d12;border-bottom-color:#b45309;margin-bottom:4px}}
.dc{{display:grid;grid-template-columns:1.5fr .7fr .5fr;gap:6px;font-size:7.8px;padding:1px 0;border-bottom:1px dashed #d6a34a}}
.dce{{font-weight:700;color:#7c2d12}} .dcd,.dcs{{color:#92400e;font-weight:700}}
.footnote{{font-size:7px;color:#475569;display:flex;justify-content:space-between;padding:0 2px}}
</style></head><body>
<div class="page">
  <header class="mast">
    <div class="eyebrow">A ONE-DAY GLOBAL NEWS POSTER · VERIFIED 3 DECEMBER 2026 EVENTS ONLY</div>
    <h1>THE WORLD IN ONE DAY</h1>
    <div class="sub"><div class="date">Thursday 3 December 2026</div><div class="note">6 REGIONS · 11 LEAD CARDS · 18 DIGEST ITEMS<br>CONFIRMED / DISPUTED LABELS · NAMED SOURCES</div></div>
  </header>
  <section class="kpis">{kpis}</section>
  <div class="section">LEAD STORIES — VERIFIED THURSDAY 3 DECEMBER 2026</div>
  <section class="leads-top">{lead_top}</section>
  <section class="leads-mid">{lead_mid}</section>
  <section class="leads-bot">{lead_bot}</section>
  <section class="bottom">
    <div class="panel">
      <div class="ptitle">THE DAY ON THE MAP</div>
      {map_s}
      <div class="legend">{legend}</div>
    </div>
    <div class="panel">
      <div class="ptitle">ALSO ON THURSDAY 3 DECEMBER</div>
      <div class="secs">{secs}</div>
    </div>
  </section>
  <section class="audit">
    <div class="ptitle">DATE CHECK — EVENTS NOT FROM 3 DECEMBER (EXCLUDED FROM MAIN SECTIONS)</div>
    {checks}
  </section>
  <div class="footnote"><span>Sources named on cards: AP, Reuters, AFP, The Guardian, Bloomberg, Haitian Times, UN News.</span><span>Built for 300px thumbnail legibility · 1024px canvas</span></div>
</div>
</body></html>'''
(root/'build_v3/poster.html').write_text(doc,encoding='utf-8')
print('html',len(doc))
