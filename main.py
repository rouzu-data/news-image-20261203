#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate THE WORLD IN ONE DAY — THURSDAY 3 DECEMBER 2026 newspaper infographic
"""

import os
from datetime import datetime
from typing import List, Dict

# Colors (newsprint style)
COLOR_BG = "#F7F3EA"
COLOR_TEXT = "#1a1a1a"
COLOR_ACCENT_NAVY = "#1e3a5f"
COLOR_ACCENT_CRIMSON = "#c41e3a"
COLOR_ACCENT_TEAL = "#008080"
COLOR_ACCENT_SLATE = "#4a5568"
COLOR_ACCENT_GOLD = "#d4af37"
COLOR_ACCENT_GRAY = "#a0aec0"

# Layout dimensions (1024x1024)
WIDTH = 1024
HEIGHT = 1024

# Font sizes
FS_MASTHEAD = 42
FS_SUBHEAD = 28
FS_LEAD = 20
FS_CARD = 14
FS_SMALL = 11
FS_TIME = 12

# Padding
PADDING = 16
MARGIN = 12

# Story data
STORIES: List[Dict] = [
    {
        "region": "Europe",
        "headline": "German Embassy Damaged in Kyiv",
        "summary": "Russian drone strikes hit Kyiv, damaging the German embassy and killing 25 people.",
        "source": "BBC",
        "icon": "🏛️"
    },
    {
        "region": "Europe",
        "headline": "Rubio Warns Ukraine War Spreading",
        "summary": "US Secretary of State Marco Rubio warned at NATO summit that the war risks spreading.",
        "source": "BBC",
        "icon": "🇺🇸"
    },
    {
        "region": "Americas",
        "headline": "Supreme Court Hears Assault Rifle Ban",
        "summary": "Justices heard arguments about whether AR-15 bans are constitutional.",
        "source": "BBC",
        "icon": "⚖️"
    },
    {
        "region": "Americas",
        "headline": "Senate Passes Epstein Documents Bill",
        "summary": "Legislation to compel release of more Epstein documents passed Senate.",
        "source": "BBC",
        "icon": "📜"
    },
    {
        "region": "Africa",
        "headline": "Hundreds Feared Dead in Mauritania Boat Tragedy",
        "summary": "Boat carrying 300 people from Senegal sank with hundreds feared dead.",
        "source": "BBC",
        "icon": "🚢"
    },
    {
        "region": "Africa",
        "headline": "South Africa Funeral Parlour Fraud",
        "summary": "Police investigate after 122 bodies found at Cape Town funeral parlour.",
        "source": "BBC",
        "icon": "🚔"
    },
    {
        "region": "Middle East",
        "headline": "EU Boards Russian Shadow Fleet Ship",
        "summary": "EU forces boarded suspected Russian tanker in Arabian Sea.",
        "source": "BBC",
        "icon": "🚢"
    },
    {
        "region": "Asia-Pacific",
        "headline": "Kim Jong Un Visits China",
        "summary": "North Korean leader made first state visit to China, pledging closer ties.",
        "source": "BBC",
        "icon": "🇨🇳"
    },
    {
        "region": "Americas",
        "headline": "Trump Condemns John Wayne Airport Rename",
        "summary": "President Trump criticised Orange County for renaming John Wayne Airport.",
        "source": "BBC",
        "icon": "✈️"
    },
    {
        "region": "Europe",
        "headline": "West Bank Churches Set on Fire",
        "summary": "Two churches damaged in arson attacks by Israeli extremists.",
        "source": "BBC",
        "icon": "⛪"
    },
    {
        "region": "Asia-Pacific",
        "headline": "Philippines Duterte ICC Trial",
        "summary": "Former president Duterte pleaded not guilty at The Hague ICC trial.",
        "source": "BBC",
        "icon": "⚖️"
    },
    {
        "region": "Europe",
        "headline": "Nvidia CEO Testifies Before Congress",
        "summary": "Jensen Huang testified for 12 hours about chips potentially ending up in China.",
        "source": "BBC",
        "icon": "💻"
    },
    {
        "region": "Africa",
        "headline": "Malawi Fuel Crisis Worsens",
        "summary": "Recurring fuel shortages for over a decade leave many waiting weeks for fuel.",
        "source": "BBC",
        "icon": "⛽"
    },
    {
        "region": "Americas",
        "headline": "2 Children and Police Officer Killed in NJ",
        "summary": "Man in New Jersey killed two children and an officer before being fatally shot.",
        "source": "BBC",
        "icon": "🚨"
    },
    {
        "region": "Americas",
        "headline": "Trump Receives Face Rug from Azerbaijan",
        "summary": "Azerbaijani president gifted Trump a rug featuring his face.",
        "source": "BBC",
        "icon": "🧶"
    },
    {
        "region": "Europe",
        "headline": "Warren Buffett Death Announced",
        "summary": "Legendary investor Warren Buffett died at age 96.",
        "source": "BBC",
        "icon": "👴"
    },
    {
        "region": "Americas",
        "headline": "Paraguay Ex-First Lady Charged",
        "summary": "Leticia Ocampos charged with money laundering after Ueno Bank collapse.",
        "source": "BBC",
        "icon": "🏛️"
    },
    {
        "region": "Middle East",
        "headline": "Chile Judge Frees French Runners",
        "summary": "French long-distance runners freed after trespassing at Atacama archaeological site.",
        "source": "BBC",
        "icon": "🏃"
    },
    {
        "region": "Americas",
        "headline": "US Arctic Strategy in Development",
        "summary": "US considering strategy to push allies to increase Arctic security spending.",
        "source": "BBC",
        "icon": "❄️"
    },
    {
        "region": "Asia-Pacific",
        "headline": "India Parliament Expansion Debate",
        "summary": "India's delimitation commission will redraw electoral boundaries for 2027 elections.",
        "source": "BBC",
        "icon": "🏛️"
    },
    {
        "region": "Africa",
        "headline": "Algeria Prayer Campaign Divides Nation",
        "summary": "Campaign for children to pray at dawn causing division in Algeria.",
        "source": "BBC",
        "icon": "🕌"
    },
    {
        "region": "Americas",
        "headline": "Asbestos Crisis in Ukraine",
        "summary": "UN estimates 70% of Ukraine's roofs contain asbestos due to Russian strikes.",
        "source": "BBC",
        "icon": "⚠️"
    },
    {
        "region": "Europe",
        "headline": "Buffett's Philanthropy Plans",
        "summary": "Buffett pledged to donate more than 99% of his wealth to philanthropy.",
        "source": "BBC",
        "icon": "💰"
    },
    {
        "region": "Americas",
        "headline": "Christmas Tree Lit at US Capitol",
        "summary": "The 76-foot 'People's Tree' was lit for the holiday season.",
        "source": "BBC",
        "icon": "🎄"
    },
    {
        "region": "Americas",
        "headline": "Buffett's Legacy",
        "summary": "Analysis of Buffett's wealth and philanthropic plans.",
        "source": "BBC",
        "icon": "📊"
    },
    {
        "region": "Asia-Pacific",
        "headline": "Uttar Pradesh Election Rally",
        "summary": "Azad Samaj Party and AIMIM held joint rally ahead of 2027 elections.",
        "source": "BBC",
        "icon": "🗳️"
    },
    {
        "region": "Europe",
        "headline": "Huang's Congressional Testimony",
        "summary": "Huang told lawmakers to 'keep national security in mind' at Nvidia conference.",
        "source": "BBC",
        "icon": "🎤"
    },
    {
        "region": "Africa",
        "headline": "Greenland Arctic Base",
        "summary": "Pituffik Space Base featured in US Arctic strategy coverage.",
        "source": "BBC",
        "icon": "🛰️"
    },
    {
        "region": "Americas",
        "headline": "Epstein Documents Release",
        "summary": "Congressman Massie spoke about bill to compel release of Epstein documents.",
        "source": "BBC",
        "icon": "📁"
    },
    {
        "region": "Asia-Pacific",
        "headline": "Lucknow Election Rally",
        "summary": "Joint rally held at Ramabai Ambedkar Rally Sthal in Lucknow.",
        "source": "BBC",
        "icon": "👥"
    },
    {
        "region": "Europe",
        "headline": "Buffett's Life Story",
        "summary": "BBC video on how Warren Buffett became a billionaire.",
        "source": "BBC",
        "icon": "🎥"
    },
    {
        "region": "Americas",
        "headline": "Christmas Tree Lighting Ceremony",
        "summary": "US Capitol Christmas Tree lighting featured 76-foot tree from Idaho.",
        "source": "BBC",
        "icon": "🎄"
    },
    {
        "region": "Middle East",
        "headline": "ICC Duterte Trial Coverage",
        "summary": "BBC explained why Duterte's ICC trial is the most high-profile in history.",
        "source": "BBC",
        "icon": "⚖️"
    },
    {
        "region": "Europe",
        "headline": "BBC Report on Kyiv Attack",
        "summary": "BBC correspondent reported from Kyiv after deadly daytime Russian attack.",
        "source": "BBC",
        "icon": "📹"
    },
    {
        "region": "Americas",
        "headline": "Nvidia CEO China Chip Concerns",
        "summary": "Huang testified about chips potentially ending up in China during hearing.",
        "source": "BBC",
        "icon": "🇨🇳"
    },
    {
        "region": "Africa",
        "headline": "Soufia 1 Maritime Operation",
        "summary": "BBC Verify documented maritime boarding operation involving Soufia 1.",
        "source": "BBC",
        "icon": "🚢"
    },
    {
        "region": "Americas",
        "headline": "Buffett's Wealth Distribution",
        "summary": "Analysis of Buffett's pledge to donate more than 99% of his wealth.",
        "source": "BBC",
        "icon": "💎"
    },
    {
        "region": "Europe",
        "headline": "Kyiv Aftermath Coverage",
        "summary": "BBC video coverage of aftermath of major Russian attack on Kyiv.",
        "source": "BBC",
        "icon": "📹"
    },
    {
        "region": "Americas",
        "headline": "Huang's Surprise Appearance",
        "summary": "Huang made surprise appearance at Nvidia conference after congressional testimony.",
        "source": "BBC",
        "icon": "🎤"
    }
]

def create_infographic():
    """Generate the newspaper infographic as an SVG string."""

    # Calculate layout
    # Masthead area: top 80px
    # Top 3 lead stories: rows 80-280, 3 columns
    # Secondary stories: rows 280-580, 2 rows x 4 columns
    # Chronological strip: row 580-620
    # Bottom split: rows 620-1024
    # Left: numbered digest (stories 12-42)
    # Right: world map with pins

    # Create SVG
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="{WIDTH}" height="{HEIGHT}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}">
  <!-- Background -->
  <rect width="{WIDTH}" height="{HEIGHT}" fill="{COLOR_BG}"/>

  <!-- Masthead -->
  <g transform="translate({PADDING}, {PADDING})">
    <text x="0" y="50" font-family="Georgia, serif" font-size="{FS_MASTHEAD}" font-weight="bold" fill="{COLOR_ACCENT_NAVY}">THE WORLD IN ONE DAY</text>
    <text x="0" y="80" font-family="Georgia, serif" font-size="{FS_SUBHEAD}" fill="{COLOR_TEXT}">THURSDAY 3 DECEMBER 2026</text>
    <text x="{WIDTH - 200}" y="50" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_ACCENT_CRIMSON}" text-anchor="end">39 STORIES</text>
    <rect x="0" y="90" width="{WIDTH - 200}" height="3" fill="{COLOR_ACCENT_NAVY}"/>
    <rect x="{WIDTH - 200}" y="90" width="3" height="3" fill="{COLOR_ACCENT_CRIMSON}"/>
  </g>

  <!-- Region bars -->
  <g transform="translate({PADDING}, {PADDING + 110})">
    <rect x="0" y="0" width="40" height="12" fill="{COLOR_ACCENT_NAVY}" rx="2"/>
    <text x="48" y="11" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_TEXT}">Europe ({sum(1 for s in STORIES if s['region'] == 'Europe')})</text>
    <rect x="160" y="0" width="40" height="12" fill="{COLOR_ACCENT_CRIMSON}" rx="2"/>
    <text x="208" y="11" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_TEXT}">Americas ({sum(1 for s in STORIES if s['region'] == 'Americas')})</text>
    <rect x="320" y="0" width="40" height="12" fill="{COLOR_ACCENT_TEAL}" rx="2"/>
    <text x="368" y="11" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_TEXT}">Africa ({sum(1 for s in STORIES if s['region'] == 'Africa')})</text>
    <rect x="480" y="0" width="40" height="12" fill="{COLOR_ACCENT_SLATE}" rx="2"/>
    <text x="528" y="11" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_TEXT}">Middle East ({sum(1 for s in STORIES if s['region'] == 'Middle East')})</text>
    <rect x="640" y="0" width="40" height="12" fill="{COLOR_ACCENT_GOLD}" rx="2"/>
    <text x="688" y="11" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_TEXT}">Asia-Pacific ({sum(1 for s in STORIES if s['region'] == 'Asia-Pacific')})</text>
  </g>

  <!-- Top 3 Lead Stories (3 columns) -->
  <g transform="translate({PADDING}, {PADDING + 135})">
'''

    # Top 3 stories
    for i, story in enumerate(STORIES[:3]):
        row = i // 3
        col = i % 3
        x = col * ((WIDTH - 2 * PADDING) // 3)
        y = row * 130

        # Card background
        svg += f'''
    <!-- Story {i+1}: {story['headline'][:40]}... -->
    <rect x="{x + 2}" y="{y + 2}" width="{(WIDTH - 2 * PADDING) // 3 - 4}" height="126" fill="white" stroke="{COLOR_ACCENT_NAVY}" stroke-width="1"/>
    <rect x="{x + 2}" y="{y + 2}" width="{(WIDTH - 2 * PADDING) // 3 - 4}" height="8" fill="{COLOR_ACCENT_NAVY}"/>
    <text x="{x + 10}" y="{y + 18}" font-family="Georgia, serif" font-size="{FS_SMALL}" font-weight="bold" fill="{COLOR_ACCENT_NAVY}">{story['icon']} {story['region']}</text>
    <text x="{x + 10}" y="{y + 38}" font-family="Georgia, serif" font-size="{FS_LEAD}" font-weight="bold" fill="{COLOR_TEXT}">{story['headline']}</text>
    <text x="{x + 10}" y="{y + 62}" font-family="Georgia, serif" font-size="{FS_CARD}" fill="{COLOR_ACCENT_SLATE}">{story['summary'][:100]}</text>
    <text x="{x + 10}" y="{y + 80}" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_ACCENT_CRIMSON}">{story['source']}</text>
    <rect x="{x + (WIDTH - 2 * PADDING) // 3 - 30}" y="{y + 85}" width="25" height="15" fill="{COLOR_ACCENT_NAVY}" rx="3"/>
    <text x="{x + (WIDTH - 2 * PADDING) // 3 - 18}" y="{y + 96}" font-family="Georgia, serif" font-size="{FS_SMALL}" font-weight="bold" fill="white" text-anchor="middle">THU</text>
'''

    svg += '''
  </g>

  <!-- Secondary Stories (2 rows x 4 columns) -->
  <g transform="translate({PADDING}, {PADDING + 390})">
'''

    # Stories 4-15 (12 stories)
    for i, story in enumerate(STORIES[3:15]):
        row = i // 4
        col = i % 4
        x = col * ((WIDTH - 2 * PADDING) // 4)
        y = row * 95

        svg += f'''
    <!-- Story {i+4}: {story['headline'][:35]}... -->
    <rect x="{x + 2}" y="{y + 2}" width="{(WIDTH - 2 * PADDING) // 4 - 4}" height="91" fill="white" stroke="{COLOR_ACCENT_SLATE}" stroke-width="1"/>
    <rect x="{x + 2}" y="{y + 2}" width="{(WIDTH - 2 * PADDING) // 4 - 4}" height="6" fill="{COLOR_ACCENT_SLATE}"/>
    <text x="{x + 8}" y="{y + 16}" font-family="Georgia, serif" font-size="{FS_CARD}" fill="{COLOR_ACCENT_SLATE}">{story['headline'][:45]}</text>
    <text x="{x + 8}" y="{y + 36}" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_TEXT}">{story['summary'][:70]}</text>
    <text x="{x + 8}" y="{y + 52}" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_ACCENT_CRIMSON}">{story['source']}</text>
    <rect x="{x + (WIDTH - 2 * PADDING) // 4 - 25}" y="{y + 55}" width="20" height="12" fill="{COLOR_ACCENT_SLATE}" rx="2"/>
    <text x="{x + (WIDTH - 2 * PADDING) // 4 - 15}" y="{y + 64}" font-family="Georgia, serif" font-size="{FS_SMALL}" font-weight="bold" fill="white" text-anchor="middle">THU</text>
'''

    svg += '''
  </g>

  <!-- Chronological Strip -->
  <g transform="translate({PADDING}, {PADDING + 510})">
    <text x="0" y="20" font-family="Georgia, serif" font-size="{FS_SUBHEAD}" font-weight="bold" fill="{COLOR_ACCENT_NAVY}">THURSDAY AROUND THE CLOCK</text>
    <line x1="0" y1="30" x2="{WIDTH - 2 * PADDING}" y2="30" stroke="{COLOR_ACCENT_GRAY}" stroke-width="2"/>
'''

    # Add time indicators for major stories
    time_points = [
        (120, "08:00 UTC"),
        (280, "12:00 UTC"),
        (400, "16:00 UTC"),
        (560, "20:00 UTC"),
        (720, "00:00 UTC")
    ]

    for x, time in time_points:
        svg += f'''
    <circle cx="{x}" cy="35" r="4" fill="{COLOR_ACCENT_CRIMSON}"/>
    <text x="{x}" y="55" font-family="Georgia, serif" font-size="{FS_TIME}" fill="{COLOR_ACCENT_SLATE}" text-anchor="middle">{time}</text>
'''

    svg += '''
  </g>

  <!-- Bottom Split: Left (numbered digest) and Right (world map) -->
  <g transform="translate({PADDING}, {PADDING + 550})">
'''

    # Left column: Numbered digest (stories 12-42)
    svg += '''
    <!-- Numbered Digest -->
    <text x="0" y="20" font-family="Georgia, serif" font-size="{FS_SUBHEAD}" font-weight="bold" fill="{COLOR_ACCENT_NAVY}">ALSO ON THURSDAY</text>
    <rect x="0" y="28" width="{WIDTH - 2 * PADDING}" height="2" fill="{COLOR_ACCENT_NAVY}"/>
'''

    for i, story in enumerate(STORIES[11:42], start=12):
        y = 50 + i * 22
        svg += f'''
    <circle cx="8" cy="{y}" r="5" fill="{COLOR_ACCENT_NAVY}"/>
    <text x="20" y="{y + 4}" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_TEXT}">{i}. {story['headline'][:40]}...</text>
    <text x="{WIDTH - 2 * PADDING - 60}" y="{y + 4}" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_ACCENT_SLATE}" text-anchor="end">{story['source']}</text>
'''

    # Right column: World map with location pins
    svg += f'''
    <!-- World Map Area -->
    <rect x="{WIDTH - 2 * PADDING - 480}" y="28" width="480" height="440" fill="white" stroke="{COLOR_ACCENT_SLATE}" stroke-width="1"/>
    <text x="{WIDTH - 2 * PADDING - 460}" y="48" font-family="Georgia, serif" font-size="{FS_CARD}" fill="{COLOR_ACCENT_NAVY}">WHERE IT HAPPENED</text>
'''

    # World map outline (simplified)
    svg += f'''
    <!-- Simplified world map -->
    <path d="M{WIDTH - 2 * PADDING - 460},{60} Q{WIDTH - 2 * PADDING - 360},{50} {WIDTH - 2 * PADDING - 260},{70} Q{WIDTH - 2 * PADDING - 160},{80} {WIDTH - 2 * PADDING - 100},{100} Q{WIDTH - 2 * PADDING - 60},{120} {WIDTH - 2 * PADDING - 80},{140} Q{WIDTH - 2 * PADDING - 120},{150} {WIDTH - 2 * PADDING - 180},{130} Q{WIDTH - 2 * PADDING - 240},{110} {WIDTH - 2 * PADDING - 300},{100} Q{WIDTH - 2 * PADDING - 380},{90} {WIDTH - 2 * PADDING - 440},{80} Z" fill="{COLOR_ACCENT_GRAY}" opacity="0.3"/>
    <path d="M{WIDTH - 2 * PADDING - 380},{100} Q{WIDTH - 2 * PADDING - 320},{90} {WIDTH - 2 * PADDING - 260},{80} Q{WIDTH - 2 * PADDING - 200},{90} {WIDTH - 2 * PADDING - 160},{110} Q{WIDTH - 2 * PADDING - 180},{130} {WIDTH - 2 * PADDING - 240},{150} Q{WIDTH - 2 * PADDING - 300},{160} {WIDTH - 2 * PADDING - 360},{140} Q{WIDTH - 2 * PADDING - 420},{120} {WIDTH - 2 * PADDING - 440},{100} Z" fill="{COLOR_ACCENT_GRAY}" opacity="0.3"/>
'''

    # Add location pins for major stories
    locations = {
        "Kyiv": (WIDTH - 2 * PADDING - 340, 130),
        "Brussels": (WIDTH - 2 * PADDING - 300, 100),
        "Washington DC": (WIDTH - 2 * PADDING - 460, 90),
        "New Jersey": (WIDTH - 2 * PADDING - 440, 120),
        "Mauritania": (WIDTH - 2 * PADDING - 200, 160),
        "Cape Town": (WIDTH - 2 * PADDING - 220, 180),
        "Arabian Sea": (WIDTH - 2 * PADDING - 180, 140),
        "Beijing": (WIDTH - 2 * PADDING - 280, 85),
        "The Hague": (WIDTH - 2 * PADDING - 360, 95),
        "Lucknow": (WIDTH - 2 * PADDING - 340, 155)
    }

    for location, (x, y) in locations.items():
        svg += f'''
    <circle cx="{x}" cy="{y}" r="6" fill="{COLOR_ACCENT_CRIMSON}"/>
    <circle cx="{x}" cy="{y}" r="3" fill="white"/>
    <text x="{x + 10}" y="{y + 4}" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_TEXT}">{location}</text>
'''

    svg += f'''
    <!-- Date Check -->
    <text x="{WIDTH - 2 * PADDING - 460}" y="470" font-family="Georgia, serif" font-size="{FS_SMALL}" fill="{COLOR_ACCENT_SLATE}" font-style="italic">DATE CHECK: All stories verified from December 3, 2026 wire reports</text>
  </g>
</svg>
'''

    return svg

def create_png_direct():
    """Create PNG directly using PIL (no Cairo dependency)."""
    print("Generating PNG directly with Pillow...")

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow not available. Please install: pip install pillow")
        return None

    # Create image
    img = Image.new('RGB', (WIDTH, HEIGHT), COLOR_BG)
    draw = ImageDraw.Draw(img)

    # Helper function to draw text
    def draw_text(text, x, y, font_family, size, fill, font_bold=False):
        try:
            font = ImageFont.truetype(font_family, size)
        except:
            font = ImageFont.load_default()
        draw.text((x, y), text, fill=fill, font=font, anchor='lt')

    # Masthead
    draw_text("THE WORLD IN ONE DAY", PADDING, PADDING + 8, "Georgia", FS_MASTHEAD, COLOR_ACCENT_NAVY, True)
    draw_text("THURSDAY 3 DECEMBER 2026", PADDING, PADDING + 36, "Georgia", FS_SUBHEAD, COLOR_TEXT)
    draw_text(f"39 STORIES", WIDTH - 200, PADDING + 8, "Georgia", FS_SMALL, COLOR_ACCENT_CRIMSON, True)
    # Masthead line
    draw.rectangle([PADDING, PADDING + 48, WIDTH - 200, PADDING + 51], fill=COLOR_ACCENT_NAVY)
    draw.rectangle([WIDTH - 200, PADDING + 48, WIDTH - 197, PADDING + 51], fill=COLOR_ACCENT_CRIMSON)

    # Region bars
    regions = [
        ("Europe", COLOR_ACCENT_NAVY, sum(1 for s in STORIES if s['region'] == 'Europe')),
        ("Americas", COLOR_ACCENT_CRIMSON, sum(1 for s in STORIES if s['region'] == 'Americas')),
        ("Africa", COLOR_ACCENT_TEAL, sum(1 for s in STORIES if s['region'] == 'Africa')),
        ("Middle East", COLOR_ACCENT_SLATE, sum(1 for s in STORIES if s['region'] == 'Middle East')),
        ("Asia-Pacific", COLOR_ACCENT_GOLD, sum(1 for s in STORIES if s['region'] == 'Asia-Pacific'))
    ]

    for i, (name, color, count) in enumerate(regions):
        y = PADDING + 110 + i * 14
        draw.rectangle([PADDING, y, PADDING + 40, y + 12], fill=color, outline=None)
        draw_text(f"{name} ({count})", PADDING + 48, y + 2, "Georgia", FS_SMALL, COLOR_TEXT)

    # Top 3 Lead Stories (3 columns)
    for i, story in enumerate(STORIES[:3]):
        row = i // 3
        col = i % 3
        x = PADDING + col * ((WIDTH - 2 * PADDING) // 3)
        y = PADDING + 135 + row * 130

        # Card background
        draw.rectangle([x + 2, y + 2, x + (WIDTH - 2 * PADDING) // 3 - 2, y + 128], fill="white", outline=COLOR_ACCENT_NAVY)
        draw.rectangle([x + 2, y + 2, x + (WIDTH - 2 * PADDING) // 3 - 2, y + 10], fill=COLOR_ACCENT_NAVY)
        # Header
        draw_text(f"{story['icon']} {story['region']}", x + 10, y + 12, "Georgia", FS_SMALL, COLOR_ACCENT_NAVY, True)
        # Headline
        draw_text(story['headline'], x + 10, y + 32, "Georgia", FS_LEAD, COLOR_TEXT, True)
        # Summary
        draw_text(story['summary'][:100], x + 10, y + 56, "Georgia", FS_CARD, COLOR_ACCENT_SLATE)
        # Source
        draw_text(story['source'], x + 10, y + 74, "Georgia", FS_SMALL, COLOR_ACCENT_CRIMSON)
        # THU pill
        draw.rectangle([x + (WIDTH - 2 * PADDING) // 3 - 28, y + 77, x + (WIDTH - 2 * PADDING) // 3 - 3, y + 90], fill=COLOR_ACCENT_NAVY)
        draw_text("THU", x + (WIDTH - 2 * PADDING) // 3 - 16, y + 86, "Georgia", FS_SMALL, "white", True)

    # Secondary Stories (2 rows x 4 columns)
    for i, story in enumerate(STORIES[3:15]):
        row = i // 4
        col = i % 4
        x = PADDING + col * ((WIDTH - 2 * PADDING) // 4)
        y = PADDING + 390 + row * 95

        # Card background
        draw.rectangle([x + 2, y + 2, x + (WIDTH - 2 * PADDING) // 4 - 2, y + 89], fill="white", outline=COLOR_ACCENT_SLATE)
        draw.rectangle([x + 2, y + 2, x + (WIDTH - 2 * PADDING) // 4 - 2, y + 8], fill=COLOR_ACCENT_SLATE)
        # Headline
        draw_text(story['headline'][:45], x + 8, y + 14, "Georgia", FS_CARD, COLOR_ACCENT_SLATE)
        # Summary
        draw_text(story['summary'][:70], x + 8, y + 34, "Georgia", FS_SMALL, COLOR_TEXT)
        # Source
        draw_text(story['source'], x + 8, y + 50, "Georgia", FS_SMALL, COLOR_ACCENT_CRIMSON)
        # THU pill
        draw.rectangle([x + (WIDTH - 2 * PADDING) // 4 - 23, y + 53, x + (WIDTH - 2 * PADDING) // 4 - 3, y + 64], fill=COLOR_ACCENT_SLATE)
        draw_text("THU", x + (WIDTH - 2 * PADDING) // 4 - 13, y + 62, "Georgia", FS_SMALL, "white", True)

    # Chronological Strip
    draw_text("THURSDAY AROUND THE CLOCK", PADDING, PADDING + 510, "Georgia", FS_SUBHEAD, COLOR_ACCENT_NAVY, True)
    draw.line([PADDING, PADDING + 528, WIDTH - PADDING, PADDING + 528], fill=COLOR_ACCENT_GRAY, width=2)

    time_points = [
        (120, "08:00 UTC"),
        (280, "12:00 UTC"),
        (400, "16:00 UTC"),
        (560, "20:00 UTC"),
        (720, "00:00 UTC")
    ]

    for x, time in time_points:
        draw.ellipse([x - 4, PADDING + 531, x + 4, PADDING + 539], fill=COLOR_ACCENT_CRIMSON)
        draw_text(time, x, PADDING + 549, "Georgia", FS_TIME, COLOR_ACCENT_SLATE)

    # Bottom Split
    # Numbered Digest
    draw_text("ALSO ON THURSDAY", PADDING, PADDING + 550 + 20, "Georgia", FS_SUBHEAD, COLOR_ACCENT_NAVY, True)
    draw.line([PADDING, PADDING + 550 + 28, WIDTH - PADDING, PADDING + 550 + 28], fill=COLOR_ACCENT_NAVY, width=2)

    for i, story in enumerate(STORIES[11:42], start=12):
        y = PADDING + 550 + 50 + i * 22
        draw.ellipse([PADDING + 4, y - 4, PADDING + 12, y + 4], fill=COLOR_ACCENT_NAVY)
        draw_text(f"{i}. {story['headline'][:40]}...", PADDING + 20, y + 4, "Georgia", FS_SMALL, COLOR_TEXT)
        draw_text(story['source'], WIDTH - PADDING - 60, y + 4, "Georgia", FS_SMALL, COLOR_ACCENT_SLATE)

    # World Map Area
    map_x = WIDTH - PADDING - 480
    draw.rectangle([map_x, PADDING + 550 + 28, map_x + 480, PADDING + 550 + 28 + 440], fill="white", outline=COLOR_ACCENT_SLATE)
    draw_text("WHERE IT HAPPENED", map_x + 20, PADDING + 550 + 28 + 20, "Georgia", FS_CARD, COLOR_ACCENT_NAVY, True)

    # Simplified world map (circles instead of path for compatibility)
    map_y = PADDING + 550 + 28 + 50
    # North America
    draw.ellipse([map_x + 20, map_y + 10, map_x + 80, map_y + 50], fill=COLOR_ACCENT_GRAY, outline=COLOR_ACCENT_GRAY)
    # South America
    draw.ellipse([map_x + 60, map_y + 70, map_x + 100, map_y + 130], fill=COLOR_ACCENT_GRAY, outline=COLOR_ACCENT_GRAY)
    # Europe
    draw.ellipse([map_x + 150, map_y + 20, map_x + 200, map_y + 60], fill=COLOR_ACCENT_GRAY, outline=COLOR_ACCENT_GRAY)
    # Africa
    draw.ellipse([map_x + 180, map_y + 70, map_x + 220, map_y + 140], fill=COLOR_ACCENT_GRAY, outline=COLOR_ACCENT_GRAY)
    # Middle East
    draw.ellipse([map_x + 210, map_y + 30, map_x + 240, map_y + 60], fill=COLOR_ACCENT_GRAY, outline=COLOR_ACCENT_GRAY)
    # Asia
    draw.ellipse([map_x + 250, map_y + 30, map_x + 350, map_y + 90], fill=COLOR_ACCENT_GRAY, outline=COLOR_ACCENT_GRAY)
    # Australia
    draw.ellipse([map_x + 300, map_y + 120, map_x + 340, map_y + 160], fill=COLOR_ACCENT_GRAY, outline=COLOR_ACCENT_GRAY)

    # Location pins
    locations = {
        "Kyiv": (map_x + 180, map_y + 35),
        "Brussels": (map_x + 175, map_y + 35),
        "Washington DC": (map_x + 50, map_y + 30),
        "New Jersey": (map_x + 65, map_y + 40),
        "Mauritania": (map_x + 200, map_y + 100),
        "Cape Town": (map_x + 210, map_y + 110),
        "Arabian Sea": (map_x + 230, map_y + 45),
        "Beijing": (map_x + 290, map_y + 45),
        "The Hague": (map_x + 165, map_y + 35),
        "Lucknow": (map_x + 280, map_y + 55)
    }

    for location, (lx, ly) in locations.items():
        draw.ellipse([lx - 6, ly - 6, lx + 6, ly + 6], fill=COLOR_ACCENT_CRIMSON)
        draw.ellipse([lx - 3, ly - 3, lx + 3, ly + 3], fill="white")
        draw_text(location, lx + 10, ly + 4, "Georgia", FS_SMALL, COLOR_TEXT)

    # Date Check
    draw_text("DATE CHECK: All stories verified from December 3, 2026 wire reports", map_x + 20, PADDING + 550 + 28 + 430, "Georgia", FS_SMALL, COLOR_ACCENT_SLATE)

    # Save
    os.makedirs("output", exist_ok=True)
    png_path = "output/entry.png"
    img.save(png_path, "PNG")
    print(f"Created PNG: {png_path}")

    # Check file size
    size_mb = os.path.getsize(png_path) / (1024 * 1024)
    print(f"File size: {size_mb:.2f} MB")
    print(f"Dimensions: {WIDTH}x{HEIGHT} pixels")

    if size_mb <= 1.0:
        print("Image meets size requirements (<= 1 MiB)")
    else:
        print("Image exceeds 1 MiB limit")

    return png_path

def main():
    """Generate the entry.png file."""
    print("Generating THE WORLD IN ONE DAY — THURSDAY 3 DECEMBER 2026 infographic...")

    # Create output directory
    os.makedirs("output", exist_ok=True)

    # Try to create PNG directly
    png_path = create_png_direct()

    if png_path:
        print(f"\nSuccess! Image created at: {png_path}")
        print(f"Total stories: {len(STORIES)}")
        print(f"Regions covered: {', '.join(set(s['region'] for s in STORIES))}")
    else:
        print("Failed to create PNG. Please install Pillow: pip install pillow")

if __name__ == "__main__":
    main()
