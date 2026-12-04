"""Build the 1024 x 1024 v4 news plate and render it with Edge headless.

The poster is a full-width broadsheet grid: a navy masthead, a six-box
numbers strip, twelve lead cards (3 rows x 4 columns), then a map, a
two-column digest and a high-contrast date-check banner.  Every lead card
carries a layered inline-SVG editorial illustration so the plate still
reads as news at thumbnail size.
"""

import html
import json
import shutil
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "stories.json").read_text(encoding="utf-8"))
PATHS = json.loads((ROOT / "build_v3/world_paths.min.json").read_text(encoding="utf-8"))
E = html.escape

REG = {
    "EUROPE": "#4B3F91",
    "AMERICAS": "#1B6C9C",
    "MIDDLE EAST": "#A66A00",
    "ASIA-PACIFIC": "#B94E11",
    "AFRICA": "#28734A",
    "WORLD": "#9A2F49",
}
REG_SOFT = {
    "EUROPE": "#EAE6F6",
    "AMERICAS": "#DDEEF8",
    "MIDDLE EAST": "#F7EDCD",
    "ASIA-PACIFIC": "#F8E4D7",
    "AFRICA": "#DDF0E5",
    "WORLD": "#F6DFE5",
}

ART = {
    1: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k1sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d2f4b"/><stop offset="1" stop-color="#0b1220"/></linearGradient>
<radialGradient id="k1boom" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fffbe6"/><stop offset=".35" stop-color="#ffb020"/><stop offset=".75" stop-color="#e23b2e" stop-opacity=".75"/><stop offset="1" stop-color="#e23b2e" stop-opacity="0"/></radialGradient></defs>
<rect width="240" height="76" fill="url(#k1sky)"/>
<circle cx="203" cy="13" r="6" fill="#dbe6f3" opacity=".75"/>
<g fill="#f8fafc" opacity=".65"><circle cx="24" cy="12" r=".8"/><circle cx="54" cy="7" r=".7"/><circle cx="90" cy="14" r=".8"/><circle cx="128" cy="8" r=".7"/><circle cx="168" cy="18" r=".7"/></g>
<g fill="#243652"><rect x="0" y="42" width="22" height="34"/><rect x="26" y="49" width="18" height="27"/><rect x="196" y="46" width="18" height="30"/><rect x="218" y="39" width="22" height="37"/></g>
<g fill="#f6c85f" opacity=".85"><rect x="5" y="49" width="4" height="4"/><rect x="13" y="49" width="4" height="4"/><rect x="5" y="59" width="4" height="4"/><rect x="223" y="47" width="4" height="4"/><rect x="231" y="57" width="4" height="4"/></g>
<rect x="61" y="35" width="118" height="34" rx="2" fill="#33475f"/>
<rect x="57" y="30" width="126" height="7" rx="2" fill="#48617d"/>
<g fill="#9fd8ef" opacity=".9"><rect x="66" y="40" width="22" height="13" rx="1"/><rect x="93" y="40" width="22" height="13" rx="1"/><rect x="120" y="40" width="22" height="13" rx="1"/><rect x="147" y="40" width="22" height="13" rx="1"/></g>
<g fill="#f8fafc" opacity=".35"><rect x="66" y="45" width="22" height="1.3"/><rect x="93" y="45" width="22" height="1.3"/><rect x="120" y="45" width="22" height="1.3"/></g>
<rect x="70" y="60" width="26" height="9" fill="#233548"/><rect x="146" y="60" width="26" height="9" fill="#233548"/>
<path d="M226 2 L176 27" stroke="#f8fafc" stroke-width="3.2" stroke-linecap="round" opacity=".85"/>
<path d="M232 0 L186 24" stroke="#f8b84a" stroke-width="1.6" stroke-linecap="round" opacity=".9"/>
<circle cx="164" cy="33" r="26" fill="url(#k1boom)"/>
<path d="M164 20 L169 29 L179 30 L172 36 L174 46 L164 41 L154 46 L156 36 L149 30 L159 29 Z" fill="#fff3c4"/>
<g fill="#64748b" opacity=".55"><circle cx="139" cy="20" r="7"/><circle cx="128" cy="13" r="5"/><circle cx="185" cy="18" r="6"/><circle cx="196" cy="11" r="4"/></g>
<g><rect x="32" y="30" width="2" height="28" fill="#cbd5e1"/><rect x="34" y="30" width="18" height="12" fill="#2f6fd0"/><rect x="34" y="42" width="18" height="12" fill="#f2c94c"/></g>
<rect x="0" y="68" width="240" height="8" fill="#111b2b"/>
</svg>""",
    2: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k2sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b3b23"/><stop offset=".55" stop-color="#c97b35"/><stop offset="1" stop-color="#e8bd72"/></linearGradient>
<linearGradient id="k2sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c99a5e"/><stop offset="1" stop-color="#8f6234"/></linearGradient></defs>
<rect width="240" height="76" fill="url(#k2sky)"/>
<circle cx="196" cy="18" r="11" fill="#ffe6a8" opacity=".9"/>
<path d="M0 58 C36 48 64 54 96 50 C130 46 168 54 202 48 C216 46 230 48 240 46 L240 76 L0 76 Z" fill="url(#k2sand)"/>
<g fill="#6f4a28"><path d="M0 66 C40 58 73 64 112 61 C151 58 192 64 240 58 L240 76 L0 76 Z" opacity=".8"/></g>
<g fill="#4b3524"><rect x="44" y="46" width="64" height="16" rx="2"/><rect x="52" y="39" width="32" height="9" rx="2"/><rect x="86" y="42" width="18" height="6" rx="1"/></g>
<g fill="#2f241b"><circle cx="56" cy="64" r="6"/><circle cx="94" cy="64" r="6"/><circle cx="86" cy="64" r="6"/></g>
<rect x="104" y="36" width="3" height="24" fill="#e5e7eb"/><rect x="107" y="36" width="18" height="11" fill="#1f7a4d"/><rect x="107" y="47" width="18" height="4" fill="#f8fafc"/><rect x="107" y="51" width="18" height="4" fill="#1b1b1b"/>
<g fill="#c1272d"><path d="M112 39 l1.4 2.4 2.8.4-2 1.9.5 2.7-2.7-1.4-2.7 1.4.5-2.7-2-1.9 2.8-.4z"/><path d="M121 44 l1.2 2 2.4.3-1.7 1.6.4 2.3-2.3-1.2-2.3 1.2.4-2.3-1.7-1.6 2.4-.3z"/></g>
<g fill="#ef4444" opacity=".9"><path d="M140 52 l10 -9 8 9z"/><path d="M152 52 l8 -7 7 7z"/></g>
<g fill="#334155" opacity=".55"><circle cx="158" cy="40" r="8"/><circle cx="169" cy="32" r="6"/><circle cx="178" cy="41" r="5"/></g>
<g fill="#1f2937"><path d="M178 15 l14 4 -4 3 -9 -2 -7 3 -3 -2z"/><rect x="176" y="19" width="5" height="8" rx="2"/><circle cx="195" cy="30" r="2" fill="#f8fafc" opacity=".55"/></g>
<g stroke="#f8fafc" stroke-width="1.4" opacity=".5"><path d="M18 30 L30 15"/><path d="M26 34 L38 19"/></g>
<rect x="0" y="71" width="240" height="5" fill="#5b3a1e" opacity=".6"/>
</svg>""",
    3: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k3wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8e2d2"/><stop offset="1" stop-color="#c6bda8"/></linearGradient>
<linearGradient id="k3wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7b4b2a"/><stop offset="1" stop-color="#4a2a16"/></linearGradient></defs>
<rect width="240" height="76" fill="url(#k3wall)"/>
<rect x="0" y="62" width="240" height="14" fill="#8a7a5f"/>
<g fill="#d9d0bd"><rect x="10" y="8" width="12" height="60"/><rect x="30" y="8" width="8" height="60"/><rect x="202" y="8" width="8" height="60"/><rect x="218" y="8" width="12" height="60"/></g>
<g fill="#b9ad95"><rect x="46" y="6" width="148" height="6"/></g>
<rect x="82" y="56" width="76" height="10" rx="2" fill="url(#k3wood)"/>
<rect x="92" y="14" width="56" height="4" rx="2" fill="#6b4426"/>
<rect x="118" y="18" width="4" height="38" fill="#8a5a32"/>
<path d="M92 26 L118 18 L144 26" fill="none" stroke="#8a5a32" stroke-width="3.2"/>
<g stroke="#3f2a18" stroke-width="1.6"><path d="M92 26 L92 38"/><path d="M144 26 L144 38"/></g>
<path d="M82 38 Q92 48 102 38 Z" fill="#b8863f"/><path d="M134 38 Q144 48 154 38 Z" fill="#b8863f"/>
<g fill="#3f2a18"><circle cx="92" cy="26" r="2.2"/><circle cx="144" cy="26" r="2.2"/></g>
<g transform="rotate(-18 168 52)"><rect x="156" y="49" width="26" height="8" rx="3" fill="#6b3f22"/><rect x="180" y="47" width="9" height="12" rx="3" fill="#4a2a16"/></g>
<rect x="164" y="60" width="34" height="5" rx="2" fill="#5c3a21"/>
<g transform="translate(10,24)"><rect x="188" y="10" width="34" height="22" rx="1" fill="#f8fafc" stroke="#c7bfae"/><circle cx="205" cy="21" r="7" fill="#c8102e"/><path d="M198 21 a7 7 0 0 0 14 0 a3.5 7 0 0 1 -14 0" fill="#003478"/><g fill="#1b1b1b"><rect x="192" y="12" width="7" height="1.6"/><rect x="193" y="14.2" width="7" height="1.6"/><rect x="211" y="12" width="7" height="1.6"/><rect x="211" y="28" width="7" height="1.6"/></g></g>
<g fill="#5b4a33" opacity=".35"><rect x="14" y="66" width="46" height="3"/><rect x="182" y="66" width="44" height="3"/></g>
</svg>""",
    4: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k4sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26476b"/><stop offset=".6" stop-color="#6f93b5"/><stop offset="1" stop-color="#b9cbdb"/></linearGradient>
<linearGradient id="k4sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#275a7a"/><stop offset="1" stop-color="#12384f"/></linearGradient></defs>
<rect width="240" height="76" fill="url(#k4sky)"/>
<circle cx="42" cy="18" r="9" fill="#f3e3b3" opacity=".8"/>
<path d="M0 52 L240 52 L240 76 L0 76 Z" fill="url(#k4sea)"/>
<g stroke="#a8c7dd" stroke-width="1.2" opacity=".45"><path d="M10 58 H70"/><path d="M120 62 H190"/><path d="M30 68 H96"/><path d="M154 70 H226"/></g>
<g><path d="M92 52 L150 52 L158 58 L84 58 Z" fill="#1c2a35"/><rect x="114" y="43" width="22" height="10" rx="3" fill="#263845"/><rect x="120" y="34" width="3" height="10" fill="#263845"/><path d="M120 34 L128 39 L120 41 Z" fill="#c8102e"/></g>
<g fill="none" stroke="#f2c94c" stroke-width="1.4" opacity=".65"><path d="M150 50 a22 22 0 0 1 6 -20"/><path d="M156 52 a30 30 0 0 1 8 -27"/></g>
<g transform="translate(-8,8)" fill="#2d3f4f"><path d="M166 17 l18 4 -6 4 -12 -2 -10 4 -3 -3z"/><path d="M184 21 l6 2 -2 3 -5 -2z"/></g>
<g><rect x="30" y="18" width="2" height="38" fill="#e5e7eb"/><rect x="32" y="18" width="20" height="15" fill="#c8102e"/><rect x="38" y="18" width="4" height="15" fill="#f8fafc"/><rect x="32" y="24" width="20" height="4" fill="#f8fafc"/></g>
<g><rect x="196" y="24" width="2" height="32" fill="#e5e7eb"/><rect x="198" y="24" width="8" height="16" fill="#003478"/><rect x="206" y="24" width="8" height="16" fill="#f8fafc"/><rect x="214" y="24" width="8" height="16" fill="#c8102e"/></g>
<g fill="#dbe7f2" opacity=".6"><circle cx="82" cy="16" r="10"/><circle cx="70" cy="13" r="7"/><circle cx="94" cy="12" r="6"/></g>
<rect x="0" y="73" width="240" height="3" fill="#0f2b3d"/>
</svg>""",
    5: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k5sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b3b50"/><stop offset=".6" stop-color="#55677d"/><stop offset="1" stop-color="#8fa1b3"/></linearGradient>
<linearGradient id="k5water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f6f8f"/><stop offset="1" stop-color="#1d3f57"/></linearGradient></defs>
<rect width="240" height="76" fill="url(#k5sky)"/>
<g fill="#c7d2dd"><path d="M0 44 L34 14 L58 36 L84 8 L116 40 L146 16 L174 44 L202 22 L240 48 L240 60 L0 60 Z"/></g>
<g fill="#eef4f8"><path d="M26 24 L34 14 L42 24 L36 22 L34 28 L32 22 Z"/><path d="M76 20 L84 8 L94 22 L86 19 L84 26 L82 19 Z"/><path d="M138 24 L146 16 L154 25 L148 23 L146 28 L144 23 Z"/><path d="M194 30 L202 22 L210 30 L204 28 L202 33 L200 28 Z"/></g>
<g stroke="#dbe7f0" stroke-width="1.2" opacity=".55"><path d="M18 8 L10 34"/><path d="M44 6 L36 32"/><path d="M108 6 L100 30"/><path d="M168 8 L160 30"/><path d="M224 8 L216 32"/></g>
<rect x="0" y="56" width="240" height="20" fill="url(#k5water)"/>
<g stroke="#9fc3d8" stroke-width="1.2" opacity=".6"><path d="M8 62 H52"/><path d="M78 66 H128"/><path d="M150 62 H200"/><path d="M34 72 H88"/><path d="M142 73 H214"/></g>
<g fill="#7b5c3d"><rect x="58" y="44" width="30" height="16"/><rect x="86" y="48" width="22" height="12"/><rect x="152" y="46" width="28" height="14"/></g>
<g fill="#e5d6bd"><path d="M54 44 L73 34 L92 44 Z"/><path d="M82 48 L97 40 L112 48 Z"/><path d="M148 46 L166 37 L184 46 Z"/></g>
<g fill="#2f4d63"><rect x="62" y="48" width="6" height="8"/><rect x="76" y="48" width="6" height="8"/><rect x="90" y="51" width="5" height="6"/><rect x="158" y="49" width="6" height="7"/></g>
<g fill="#f6e2b0"><circle cx="122" cy="60" r="2.2"/><circle cx="130" cy="60" r="2.2"/><circle cx="138" cy="60" r="2.2"/><rect x="121" y="55" width="2" height="6" fill="#f8fafc"/><rect x="129" y="55" width="2" height="6" fill="#f8fafc"/><rect x="137" y="55" width="2" height="6" fill="#f8fafc"/></g>
<g fill="#eef4f8"><path d="M24 57 L28 50 L32 57 Z"/><path d="M38 58 L42 51 L46 58 Z"/><path d="M196 57 L200 50 L204 57 Z"/></g>
</svg>""",
    6: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k6room" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e3d4"/><stop offset="1" stop-color="#c9bea7"/></linearGradient>
<linearGradient id="k6bench" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f4f86"/><stop offset="1" stop-color="#1c355e"/></linearGradient></defs>
<rect width="240" height="76" fill="url(#k6room)"/>
<rect x="0" y="62" width="240" height="14" fill="#8f7d60"/>
<path d="M56 30 A64 64 0 0 0 184 30" fill="none" stroke="#b7a98f" stroke-width="10"/>
<path d="M66 36 A54 54 0 0 0 174 36" fill="none" stroke="url(#k6bench)" stroke-width="9"/>
<path d="M76 41 A44 44 0 0 0 164 41" fill="none" stroke="#3b5f9c" stroke-width="8"/>
<g fill="#243f6d"><circle cx="88" cy="31" r="2.2"/><circle cx="102" cy="27" r="2.2"/><circle cx="116" cy="25" r="2.2"/><circle cx="130" cy="25" r="2.2"/><circle cx="144" cy="27" r="2.2"/><circle cx="158" cy="31" r="2.2"/><circle cx="80" cy="40" r="2.2"/><circle cx="100" cy="36" r="2.2"/><circle cx="120" cy="34" r="2.2"/><circle cx="140" cy="34" r="2.2"/><circle cx="160" cy="40" r="2.2"/></g>
<g><rect x="104" y="52" width="34" height="14" rx="1" fill="#d9c9a6" stroke="#8f7d60"/><rect x="116" y="47" width="10" height="7" fill="#f8fafc" stroke="#8f7d60"/><rect x="119" y="49" width="4" height="3" fill="#1d4ed8"/><rect x="110" y="56" width="22" height="2" fill="#8f7d60"/></g>
<g><rect x="18" y="20" width="2" height="40" fill="#e5e7eb"/><rect x="20" y="20" width="20" height="14" fill="#003478"/><rect x="26" y="20" width="4" height="14" fill="#f8fafc"/><rect x="20" y="25" width="20" height="4" fill="#f8fafc"/><rect x="32" y="20" width="8" height="14" fill="#c8102e"/></g>
<g transform="translate(0,8)"><rect x="210" y="18" width="2" height="42" fill="#e5e7eb"/><rect x="212" y="18" width="20" height="10" fill="#00209f"/><rect x="212" y="28" width="20" height="10" fill="#d21034"/><rect x="218" y="22" width="8" height="12" fill="#f8fafc"/><rect x="220" y="24" width="4" height="8" fill="#28734a"/></g>
<g fill="#5b4a33" opacity=".3"><rect x="6" y="66" width="54" height="3"/><rect x="178" y="66" width="56" height="3"/></g>
</svg>""",
    7: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k7sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6d8fae"/><stop offset="1" stop-color="#c8d6e0"/></linearGradient>
<linearGradient id="k7stone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8dcc4"/><stop offset="1" stop-color="#b8a582"/></linearGradient></defs>
<rect width="240" height="76" fill="url(#k7sky)"/>
<rect x="0" y="60" width="240" height="16" fill="#9d8c6d"/>
<g fill="#d8c8a8" stroke="#a08d69" stroke-width="1"><rect x="26" y="28" width="132" height="32"/><rect x="32" y="20" width="26" height="40"/><rect x="126" y="20" width="26" height="40"/><rect x="88" y="10" width="24" height="50"/></g>
<g fill="#8f7a58"><path d="M88 10 L100 2 L112 10 Z"/><rect x="96" y="4" width="8" height="6"/></g>
<g fill="#6f5c40"><path d="M38 44 a8 8 0 0 1 16 0 v16 h-16z"/><path d="M62 44 a8 8 0 0 1 16 0 v16 h-16z"/><path d="M86 44 a8 8 0 0 1 16 0 v16 h-16z"/><path d="M110 44 a8 8 0 0 1 16 0 v16 h-16z"/><path d="M134 44 a8 8 0 0 1 16 0 v16 h-16z"/></g>
<g fill="#5f4a2c"><rect x="96" y="30" width="8" height="8" rx="4"/><rect x="97" y="42" width="6" height="10"/></g>
<g><rect x="172" y="40" width="44" height="17" rx="3" fill="#f8fafc" stroke="#64748b"/><rect x="180" y="33" width="28" height="10" rx="2" fill="#dbeafe"/><rect x="176" y="45" width="10" height="5" fill="#1e3a8a"/><circle cx="184" cy="57" r="5" fill="#1f2937"/><circle cx="208" cy="57" r="5" fill="#1f2937"/><rect x="184" y="38" width="6" height="4" fill="#ef4444"/><rect x="192" y="38" width="6" height="4" fill="#2563eb"/></g>
<g fill="#3f2a18"><path d="M196 10 a10 10 0 0 1 14 0 l-3 3 a6 6 0 0 0 -8 0z"/><path d="M202 18 a10 10 0 0 0 14 0 l-3 -3 a6 6 0 0 1 -8 0z"/></g>
<g transform="translate(0,4)"><rect x="218" y="20" width="2" height="40" fill="#e5e7eb"/><rect x="220" y="20" width="16" height="11" fill="#006847"/><rect x="220" y="31" width="16" height="11" fill="#f8fafc"/><rect x="220" y="42" width="16" height="11" fill="#ce1126"/><circle cx="228" cy="36" r="4" fill="#8a6a3a"/></g>
<g fill="#f8fafc" opacity=".55"><circle cx="22" cy="12" r="7"/><circle cx="12" cy="9" r="5"/><circle cx="30" cy="8" r="4"/></g>
</svg>""",
    8: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k8room" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9d4c8"/><stop offset="1" stop-color="#a9a293"/></linearGradient>
<linearGradient id="k8press" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b5563"/><stop offset="1" stop-color="#1f2937"/></linearGradient></defs>
<rect width="240" height="76" fill="url(#k8room)"/>
<rect x="0" y="62" width="240" height="14" fill="#7d7568"/>
<g fill="#c7c1b4"><rect x="10" y="8" width="90" height="52"/></g>
<g fill="url(#k8press)"><rect x="20" y="24" width="66" height="34" rx="2"/><rect x="26" y="30" width="24" height="20" rx="2" fill="#6b7280"/><rect x="54" y="30" width="26" height="20" rx="2" fill="#6b7280"/><circle cx="38" cy="40" r="7" fill="#111827"/><circle cx="66" cy="40" r="7" fill="#111827"/><rect x="26" y="16" width="54" height="6" fill="#9ca3af"/></g>
<g fill="#f8fafc"><rect x="24" y="50" width="18" height="12" rx="1"/><rect x="45" y="50" width="18" height="12" rx="1"/><rect x="66" y="50" width="18" height="12" rx="1"/></g>
<g fill="#4b5563"><rect x="27" y="53" width="12" height="1.4"/><rect x="27" y="56" width="10" height="1.4"/><rect x="48" y="53" width="12" height="1.4"/><rect x="48" y="56" width="9" height="1.4"/><rect x="69" y="53" width="12" height="1.4"/></g>
<g fill="#374151"><rect x="104" y="46" width="52" height="20" rx="3"/><rect x="112" y="36" width="36" height="12" rx="2" fill="#1f2937"/><rect x="118" y="40" width="24" height="5" fill="#93c5fd"/><rect x="110" y="30" width="2" height="9" fill="#111827"/><rect x="120" y="28" width="16" height="6" rx="2" fill="#111827"/><rect x="124" y="52" width="12" height="2" fill="#9ca3af"/></g>
<g fill="#111827"><rect x="166" y="57" width="2" height="12"/><rect x="162" y="55" width="10" height="3" rx="1"/><path d="M168 58 a5 5 0 0 1 10 0 v2 h-10z"/></g>
<g fill="#4b5563"><rect x="186" y="6" width="4" height="66"/><rect x="200" y="6" width="4" height="66"/><rect x="214" y="6" width="4" height="66"/></g>
<g><rect x="128" y="6" width="44" height="18" rx="1" fill="#f8fafc" stroke="#6b7280"/><rect x="132" y="10" width="14" height="3" fill="#111827"/><rect x="132" y="15" width="30" height="2" fill="#6b7280"/><rect x="132" y="19" width="24" height="2" fill="#6b7280"/></g>
<g transform="translate(0,8)"><rect x="178" y="16" width="2" height="38" fill="#e5e7eb"/><rect x="180" y="16" width="16" height="11" fill="#008751"/><rect x="180" y="27" width="16" height="11" fill="#f8fafc"/><rect x="180" y="38" width="16" height="11" fill="#008751"/></g>
</svg>""",
    9: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k9sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f5f6f"/><stop offset=".55" stop-color="#b08a55"/><stop offset="1" stop-color="#e5c17a"/></linearGradient>
<linearGradient id="k9hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f6b45"/><stop offset="1" stop-color="#123f28"/></linearGradient></defs>
<rect width="240" height="76" fill="url(#k9sky)"/>
<circle cx="174" cy="14" r="9" fill="#ffe2a0" opacity=".85"/>
<g fill="#5b7a63"><path d="M0 50 L40 22 L76 50 Z"/><path d="M52 50 L96 18 L142 50 Z"/><path d="M116 52 L162 26 L208 52 Z"/><path d="M178 52 L216 30 L240 48 L240 56 L178 56 Z"/></g>
<path d="M0 54 C40 44 82 50 122 46 C164 42 202 50 240 44 L240 76 L0 76 Z" fill="url(#k9hill)"/>
<g fill="#1f5134"><path d="M0 68 C38 58 74 64 114 60 C154 56 198 64 240 58 L240 76 L0 76 Z"/></g>
<g fill="#6b4e2c"><path d="M40 58 L52 48 L64 58 Z"/><rect x="44" y="58" width="16" height="10"/><path d="M78 60 L90 50 L102 60 Z"/><rect x="82" y="60" width="16" height="9"/></g>
<g fill="#f8fafc" opacity=".7"><rect x="48" y="60" width="4" height="5"/><rect x="86" y="62" width="4" height="4"/></g>
<g fill="#334155"><path d="M112 30 L142 26 L150 32 L144 38 L116 40 Z"/><rect x="126" y="24" width="16" height="4" rx="2"/><path d="M144 39 L160 44 L154 46 L140 42 Z"/><rect x="118" y="40" width="24" height="3" rx="1"/><circle cx="136" cy="34" r="3" fill="#94a3b8"/></g>
<g fill="none" stroke="#e2e8f0" stroke-width="1.5" opacity=".7"><path d="M110 28 a8 8 0 0 1 0 -14"/><path d="M106 30 a13 13 0 0 1 0 -22"/></g>
<g fill="#1f2937"><rect x="158" y="56" width="44" height="16" rx="2"/><rect x="166" y="50" width="26" height="8" rx="2"/><rect x="170" y="58" width="20" height="5" fill="#475569"/><circle cx="169" cy="72" r="5" fill="#0f172a"/><circle cx="191" cy="72" r="5" fill="#0f172a"/><rect x="158" y="55" width="44" height="2" fill="#64748b"/></g>
<g fill="#64748b" opacity=".55"><circle cx="132" cy="54" r="7"/><circle cx="144" cy="50" r="5"/><circle cx="151" cy="55" r="4"/></g>
<g stroke="#cbd5e1" stroke-width="1.2" opacity=".6"><path d="M10 36 L24 28"/><path d="M16 42 L30 34"/></g>
</svg>""",
    10: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k10sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16243a"/><stop offset=".6" stop-color="#3d5470"/><stop offset="1" stop-color="#b08a5e"/></linearGradient>
<linearGradient id="k10glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7f97ad"/><stop offset="1" stop-color="#2e4055"/></linearGradient></defs>
<rect width="240" height="76" fill="url(#k10sky)"/>
<circle cx="30" cy="16" r="7" fill="#e6edf5" opacity=".8"/>
<g fill="#26374d"><rect x="8" y="34" width="18" height="42"/><rect x="30" y="26" width="14" height="50"/><rect x="48" y="40" width="16" height="36"/><rect x="190" y="30" width="20" height="46"/><rect x="214" y="38" width="16" height="38"/></g>
<g fill="#f4c95d" opacity=".75"><rect x="12" y="40" width="3" height="3"/><rect x="19" y="40" width="3" height="3"/><rect x="12" y="50" width="3" height="3"/><rect x="34" y="32" width="3" height="3"/><rect x="39" y="40" width="3" height="3"/><rect x="196" y="38" width="3" height="3"/><rect x="203" y="46" width="3" height="3"/><rect x="220" y="44" width="3" height="3"/></g>
<g><rect x="86" y="16" width="44" height="60" fill="url(#k10glass)"/><rect x="94" y="10" width="28" height="66" fill="#6d8399"/><g fill="#a9c2d6" opacity=".7"><rect x="89" y="22" width="38" height="2"/><rect x="89" y="32" width="38" height="2"/><rect x="89" y="42" width="38" height="2"/><rect x="89" y="52" width="38" height="2"/><rect x="89" y="62" width="38" height="2"/></g><rect x="98" y="14" width="6" height="6" fill="#c8102e"/></g>
<g fill="#1f2937"><path d="M126 22 L146 30 L136 54 L126 60 Z"/><path d="M136 18 L150 24 L144 42 L136 48 Z"/></g>
<g fill="#84705a" opacity=".7"><circle cx="140" cy="20" r="8"/><circle cx="150" cy="13" r="6"/><circle cx="128" cy="14" r="5"/><circle cx="158" cy="24" r="5"/></g>
<g fill="#d8b06a"><path d="M118 44 l5 -3 3 6 -5 3z"/><path d="M132 52 l5 -3 3 6 -5 3z"/><path d="M146 38 l5 -3 3 6 -5 3z"/></g>
<g transform="translate(0,6)"><rect x="170" y="22" width="2" height="42" fill="#e5e7eb"/><rect x="172" y="22" width="14" height="9" fill="#006c35"/><rect x="177" y="25" width="6" height="1.4" fill="#f8fafc"/><rect x="176" y="27.5" width="7" height="1" fill="#f8fafc"/></g>
<g stroke="#e2e8f0" stroke-width="1.2" opacity=".5"><path d="M170 16 L162 6"/><path d="M178 18 L176 4"/></g>
<rect x="0" y="70" width="240" height="6" fill="#1b2533"/>
</svg>""",
    11: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k11sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f7f8b"/><stop offset="1" stop-color="#c4cbc9"/></linearGradient>
<linearGradient id="k11grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5f7a4b"/><stop offset="1" stop-color="#304628"/></linearGradient></defs>
<rect width="240" height="76" fill="url(#k11sky)"/>
<g fill="#dbe1df"><circle cx="34" cy="12" r="10"/><circle cx="48" cy="10" r="7"/><circle cx="20" cy="10" r="6"/><circle cx="194" cy="14" r="9"/><circle cx="210" cy="12" r="6"/></g>
<rect x="0" y="50" width="240" height="26" fill="url(#k11grass)"/>
<g fill="#9b8b74" stroke="#6f6252" stroke-width="1"><rect x="76" y="22" width="52" height="30"/><path d="M72 22 L102 6 L132 22 Z"/><rect x="96" y="4" width="12" height="18"/><path d="M94 4 L102 -2 L110 4 Z"/></g>
<g fill="#4b3a29"><path d="M86 34 a6 6 0 0 1 12 0 v18 H86z"/><path d="M106 34 a6 6 0 0 1 12 0 v18 h-12z"/><rect x="98" y="26" width="8" height="8" rx="4"/></g>
<g fill="#e8e3d7"><rect x="22" y="50" width="4" height="16"/><rect x="18" y="50" width="12" height="4"/><rect x="44" y="54" width="4" height="14"/><rect x="40" y="54" width="12" height="4"/><rect x="66" y="50" width="4" height="16"/><rect x="62" y="50" width="12" height="4"/></g>
<g fill="#d8d2c3"><rect x="150" y="52" width="5" height="16" rx="1"/><rect x="162" y="52" width="5" height="16" rx="1"/><rect x="174" y="52" width="5" height="16" rx="1"/><rect x="186" y="52" width="5" height="16" rx="1"/><rect x="198" y="52" width="5" height="16" rx="1"/></g>
<g fill="#f0c75e"><circle cx="152" cy="48" r="2"/><circle cx="164" cy="48" r="2"/><circle cx="176" cy="48" r="2"/><circle cx="188" cy="48" r="2"/><circle cx="200" cy="48" r="2"/></g>
<g transform="translate(0,6)"><rect x="214" y="20" width="2" height="40" fill="#e5e7eb"/><path d="M216 20 h18 v6 h-18z" fill="#e03c31"/><path d="M216 26 h18 v6 h-18z" fill="#001489"/><path d="M216 32 h18 v6 h-18z" fill="#007749"/><path d="M216 38 h18 v6 h-18z" fill="#ffb81c"/><path d="M216 44 h18 v6 h-18z" fill="#1b1b1b"/><path d="M218 20 h5 v30 h-5z" fill="#f8fafc"/><path d="M226 20 h5 v30 h-5z" fill="#f8fafc"/></g>
<g fill="#f2c94c" opacity=".8"><rect x="8" y="54" width="8" height="2"/><rect x="134" y="34" width="10" height="2"/></g>
<g fill="none" stroke="#f2c94c" stroke-width="2.2" opacity=".8"><path d="M6 62 H64"/><path d="M138 58 H210"/></g>
</svg>""",
    12: """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 76" preserveAspectRatio="xMidYMid slice">
<defs><linearGradient id="k12sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f7f8e"/><stop offset=".6" stop-color="#c7b393"/><stop offset="1" stop-color="#e2cfa8"/></linearGradient>
<linearGradient id="k12sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8c39b"/><stop offset="1" stop-color="#a88f69"/></linearGradient></defs>
<rect width="240" height="76" fill="url(#k12sky)"/>
<circle cx="158" cy="12" r="8" fill="#f6e6c4" opacity=".85"/>
<path d="M0 54 C40 46 80 52 120 48 C160 44 200 52 240 46 L240 76 L0 76 Z" fill="url(#k12sand)"/>
<g fill="#8f7b60"><path d="M8 44 L30 30 L52 44 L52 58 L8 58 Z"/><path d="M46 38 L68 26 L90 38 L90 58 L46 58 Z"/><path d="M148 40 L170 28 L192 40 L192 58 L148 58 Z"/></g>
<g fill="#6f5d47"><rect x="18" y="48" width="8" height="10"/><rect x="32" y="48" width="8" height="10"/><rect x="48" y="44" width="10" height="14"/><rect x="66" y="44" width="8" height="14"/><rect x="156" y="44" width="8" height="12"/><rect x="172" y="44" width="8" height="12"/></g>
<g fill="#4f4232"><path d="M30 30 L38 22 L46 30 Z"/><path d="M68 26 L76 18 L84 26 Z"/><path d="M170 28 L178 20 L186 28 Z"/></g>
<g fill="#3d4a3f"><rect x="98" y="48" width="50" height="20" rx="2"/><rect x="106" y="40" width="30" height="10" rx="2"/><rect x="110" y="52" width="24" height="5" fill="#cbd5e1"/><circle cx="110" cy="68" r="5" fill="#1f2937"/><circle cx="136" cy="68" r="5" fill="#1f2937"/><rect x="104" y="44" width="34" height="2" fill="#f8fafc"/></g>
<g fill="#f8fafc"><rect x="116" y="47" width="14" height="9" rx="1"/><text x="123" y="54" text-anchor="middle" font-family="Arial" font-size="6" font-weight="700" fill="#1d4f91">UN</text></g>
<g fill="#a4713d"><rect x="158" y="62" width="12" height="9" rx="1"/><rect x="172" y="62" width="12" height="9" rx="1"/><rect x="158" y="53" width="12" height="8" rx="1"/></g>
<g fill="#2f3a44"><circle cx="218" cy="58" r="3"/><path d="M214 61 h8 v10 h-8z"/><circle cx="228" cy="60" r="2.5"/><path d="M225 62 h6 v8 h-6z"/></g>
<g fill="#4b5563"><rect x="230" y="38" width="3" height="30"/><rect x="220" y="38" width="20" height="4" fill="#9ca3af"/></g>
<g fill="none" stroke="#64748b" stroke-width="1.2" opacity=".5"><path d="M114 34 L120 24"/><path d="M130 34 L126 22"/></g>
</svg>""",
}


def art_for(lead: dict) -> str:
    return ART.get(lead["n"], ART[12])


def card(lead: dict) -> str:
    color = REG.get(lead["region"], "#334155")
    soft = REG_SOFT.get(lead["region"], "#eef2f7")
    return f"""<article class="lead">
  <div class="art">{art_for(lead)}<span class="stat" style="background:{color}">{E(lead['pill'])}</span></div>
  <div class="body">
    <div class="kicker" style="color:{color}">{E(lead['kicker'])}</div>
    <h2>{E(lead['headline'])}</h2>
    <p>{E(lead['summary'])}</p>
    <div class="meta">
      <span class="src" style="background:{soft};color:{color}">{E(lead['source'])}</span>
      <span class="ok">{E(lead['badge'])}</span>
    </div>
  </div>
</article>"""


def kpi_box(item: dict, last: bool) -> str:
    cls = "kpi last" if last else "kpi"
    return f'<div class="{cls}"><div class="num">{E(item["num"])}</div><div class="lbl">{E(item["label"])}</div></div>'


def digest_item(item: dict) -> str:
    return (
        f'<div class="dig"><span class="dn">{item["n"]}</span>'
        f'<span class="dt">{E(item["text"])}</span>'
        f'<span class="ds">{E(item["source"])}</span></div>'
    )


def date_item(item: dict) -> str:
    return (
        f'<div class="dc"><span class="dd">{E(item["date"])}</span>'
        f'<span class="de">{E(item["event"])}</span></div>'
    )


def build_page() -> str:
    kpis = "".join(kpi_box(k, i == 5) for i, k in enumerate(DATA["kpi"]))
    cards = "".join(card(l) for l in DATA["leads"])
    digest = DATA["secondary"]
    left = "".join(digest_item(s) for s in digest[:6])
    right = "".join(digest_item(s) for s in digest[6:])

    world = "".join(f'<path d="{p}"/>' for p in PATHS)
    pins = []
    for lead in DATA["leads"]:
        x, y = lead["pin"]
        x, y = x / 2, y / 2
        color = REG.get(lead["region"], "#334155")
        pins.append(
            f'<g><circle cx="{x}" cy="{y}" r="10.5" fill="{color}" stroke="#ffffff" stroke-width="2"/>'
            f'<text x="{x}" y="{y + 4}" text-anchor="middle" font-family="Arial" '
            f'font-size="11.5" font-weight="700" fill="#ffffff">{lead["n"]}</text></g>'
        )

    legend_rows = []
    for lead in DATA["leads"]:
        color = REG.get(lead["region"], "#334155")
        legend_rows.append(
            f'<span class="lg"><i style="background:{color}">{lead["n"]}</i>{E(lead["place"])}</span>'
        )
    legend = "".join(legend_rows)
    dates = "".join(date_item(d) for d in DATA["date_check"])

    css = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1024px;height:1024px;overflow:hidden}
body{background:#f2ede2;color:#142033;font-family:Arial,Helvetica,sans-serif}
.page{width:1024px;height:1024px;padding:8px;display:flex;flex-direction:column;gap:4px;background:#f2ede2}
.mast{flex:none;background:#0f2340;color:#fff;padding:5px 12px 6px;border-bottom:4px solid #c9a227}
.mast .top{display:flex;justify-content:space-between;align-items:center;font-size:10px;font-weight:700;letter-spacing:1.4px;color:#9fc6ef}
.mast h1{font-family:Georgia,'Times New Roman',serif;font-size:31px;line-height:1.02;letter-spacing:-.5px;margin-top:2px;white-space:nowrap}
.mast h1 em{font-style:normal;color:#f2cf6b}
.kpis{flex:none;display:grid;grid-template-columns:repeat(6,1fr);gap:4px;height:72px}
.kpi{background:#fff;border:1px solid #c9d2dc;border-top:4px solid #0f2340;padding:3px 3px 2px;text-align:center;display:flex;flex-direction:column;justify-content:center}
.kpi.last{border-top-color:#c9a227}
.kpi .num{font-family:Georgia,'Times New Roman',serif;font-size:34px;line-height:1;font-weight:700;color:#0f2340;letter-spacing:-1px}
.kpi .lbl{font-size:13px;line-height:1.02;font-weight:700;letter-spacing:.2px;color:#334155;margin-top:2px;text-transform:uppercase}
.leads{flex:1;min-height:0;display:grid;grid-template-areas:"h1 h2 h3 ." "a b c d" "e f g h";grid-template-columns:repeat(4,1fr);grid-template-rows:auto auto 1fr;gap:4px}
.lead{position:relative;min-height:0;background:#fff;border:1px solid #c9d2dc;display:flex;flex-direction:column;overflow:hidden;}
.leads .lead:nth-child(1){grid-area:h1;}
.leads .lead:nth-child(2){grid-area:h2;}
.leads .lead:nth-child(3){grid-area:h3;}
.leads .lead:nth-child(4){grid-area:a;}
.leads .lead:nth-child(5){grid-area:b;}
.leads .lead:nth-child(6){grid-area:c;}
.leads .lead:nth-child(7){grid-area:d;}
.leads .lead:nth-child(8){grid-area:e;}
.leads .lead:nth-child(9){grid-area:f;}
.leads .lead:nth-child(10){grid-area:g;}
.leads .lead:nth-child(11){grid-area:h;}
/* Hero card text enhancements: 18.5px bold headlines, 14.5px high-contrast summaries */
.leads .lead:nth-child(-n+3) h2{font-size:18.5px;line-height:1.0;letter-spacing:-.3px;color:#0F2340;}
.leads .lead:nth-child(-n+3) p{font-size:14.5px;line-height:1.1;color:#0B1220;}
.art{position:relative;flex:none;height:76px;background:#243652;border-bottom:1px solid #c9d2dc}
.art svg{display:block;width:100%;height:100%}
.stat{position:absolute;top:4px;right:4px;color:#fff;font-size:14px;font-weight:700;letter-spacing:.5px;padding:3px 8px;border:1px solid #ffffffcc;border-radius:2px;text-transform:uppercase;box-shadow:0 2px 4px #0006}
.body{flex:1;min-height:0;padding:3px 4px 3px;display:flex;flex-direction:column;gap:2px;overflow:hidden}
.kicker{font-size:10px;line-height:1.1;font-weight:700;letter-spacing:.55px;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lead h2{font-family:Georgia,'Times New Roman',serif;font-size:17px;line-height:1.0;letter-spacing:-.3px;color:#0f2340;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.lead p{font-size:14px;line-height:1.1;color:#0B1220;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.meta{margin-top:auto;display:flex;align-items:center;gap:4px;min-width:0}
.src{font-size:10.5px;line-height:1.1;font-weight:700;letter-spacing:.35px;padding:2px 5px;border-radius:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ok{font-size:9.5px;line-height:1.1;font-weight:700;letter-spacing:.4px;color:#166534;background:#e8f5ec;border:1px solid #b7dcc3;padding:2px 5px;border-radius:2px;white-space:nowrap}
.bottom{flex:none;height:230px;display:grid;grid-template-columns:42% 1fr;gap:4px}
.panel{background:#fff;border:1px solid #c9d2dc;display:flex;flex-direction:column;min-height:0;overflow:hidden}
.ptitle{flex:none;background:#0f2340;color:#fff;font-size:12px;font-weight:700;letter-spacing:1.1px;padding:4px 7px;text-transform:uppercase}
.panel.map .ptitle{background:#155e86}
.mapwrap{flex:1;min-height:0;background:#cfe9f7;padding:2px 4px 0}
.mapwrap svg{display:block;width:100%;height:100%}
.legend{flex:none;padding:4px 5px 5px;display:grid;grid-template-columns:repeat(4,1fr);gap:3px 4px}
.lg{font-size:12.5px;line-height:1.15;font-weight:700;color:#1f3248;display:flex;align-items:center;gap:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lg i{flex:none;width:14px;height:14px;border-radius:50%;color:#fff;font-style:normal;font-size:9.5px;line-height:14px;text-align:center;font-weight:700}
.digest{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(6,1fr);column-gap:8px;padding:4px 6px 5px}
.dig{display:flex;align-items:center;gap:4px;border-bottom:1px solid #e6ecf2;min-width:0;padding:0 1px}
.dn{flex:none;width:15px;font-size:11px;font-weight:700;color:#155e86;text-align:right}
.dt{flex:1 1 auto;min-width:0;font-size:14px;line-height:1.06;font-weight:700;color:#0B1220;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ds{flex:none;font-size:14px;line-height:1.05;font-weight:700;color:#0B1220;background:#fbe6b7;border:1px solid #e7bd63;padding:1px 4px;border-radius:8px;white-space:nowrap;text-transform:uppercase;letter-spacing:.1px}
.datebar{flex:none;height:58px;background:linear-gradient(180deg,#ffd24a,#f2b400);border:2px solid #6b4700;padding:4px 8px 5px;color:#241700}
.dtitle{display:flex;align-items:baseline;gap:8px;font-size:14px;line-height:1.1;font-weight:700;letter-spacing:1.1px;text-transform:uppercase}
.dtitle span{font-size:11.5px;letter-spacing:.7px;color:#4d3200;font-weight:700}
.ditems{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:3px}
.dc{display:flex;align-items:center;gap:5px;min-width:0;background:#fff7db;border:1px solid #9a6a00;padding:2px 4px}
.dd{flex:none;background:#3a2500;color:#ffe28a;font-size:14px;line-height:1.05;font-weight:700;letter-spacing:.3px;padding:2px 4px;border-radius:2px;white-space:nowrap}
.de{font-size:14px;line-height:1.05;font-weight:700;color:#0B1220;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
"""

    body = f"""<div class="page">
  <header class="mast">
    <div class="top"><span>GLOBAL DAILY BRIEFING · SIX REGIONS · TWELVE LEAD STORIES</span><span>VERIFIED 3 DEC 2026 · ALL SOURCES NAMED</span></div>
    <h1>THE WORLD IN ONE DAY <em>— Thursday 3 December 2026</em></h1>
  </header>
  <section class="kpis">{kpis}</section>
  <section class="leads">{cards}</section>
  <section class="bottom">
    <div class="panel map">
      <div class="ptitle">THE DAY ON THE MAP</div>
      <div class="mapwrap"><svg viewBox="0 0 500 250" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" aria-label="World map with twelve numbered story pins"><rect width="500" height="250" fill="#cfe9f7"/><g transform="scale(0.5)" fill="#fbfaf4" stroke="#7fa3bf" stroke-width="1.5">{world}</g>{''.join(pins)}</svg></div>
      <div class="legend">{legend}</div>
    </div>
    <div class="panel">
      <div class="ptitle">ALSO ON THURSDAY 3 DECEMBER</div>
      <div class="digest">{left}{right}</div>
    </div>
  </section>
  <section class="datebar">
    <div class="dtitle">DATE CHECK — NOT 3 DECEMBER <span>EXCLUDED NON-3 DEC EVENTS</span></div>
    <div class="ditems">{dates}</div>
  </section>
</div>"""

    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=1024,initial-scale=1">'
        "<title>THE WORLD IN ONE DAY — Thursday 3 December 2026</title>"
        f"<style>{css}</style></head><body>{body}</body></html>"
    )


def render() -> None:
    poster = ROOT / "build_v4/poster.html"
    poster.parent.mkdir(parents=True, exist_ok=True)
    poster.write_text(build_page(), encoding="utf-8")

    edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    shot = ROOT / "build_v4/_shot.png"
    url = poster.resolve().as_uri()
    subprocess.run(
        [edge, "--headless=new", "--disable-gpu", "--hide-scrollbars",
         f"--screenshot={shot}", "--window-size=1024,1024", url],
        check=True, capture_output=True,
    )

    image = Image.open(shot).convert("RGB")
    target = ROOT / "entry.png"
    image.save(target, "PNG", optimize=True)
    if target.stat().st_size > 260_000:
        quantized = image.quantize(colors=256, method=Image.Quantize.MEDIANCUT)
        quantized.save(target, "PNG", optimize=True)
    shot.unlink(missing_ok=True)
    print("wrote", poster)
    print("wrote", target, target.stat().st_size, "bytes")


if __name__ == "__main__":
    render()
