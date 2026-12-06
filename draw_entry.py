#!/usr/bin/env python3
"""Draw the front page of The Daily Globe for Sunday 6 December 2026.

Generates an 880x1024 RGB PNG front page programmatically using Pillow
and DejaVu TrueType fonts. Deterministic: no timestamps, no randomness.
"""

import sys
from PIL import Image, ImageDraw, ImageFont

FONT_BOLD_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

BOLD_58 = ImageFont.truetype(FONT_BOLD_PATH, 58)
BOLD_38 = ImageFont.truetype(FONT_BOLD_PATH, 38)
BOLD_22 = ImageFont.truetype(FONT_BOLD_PATH, 22)
BOLD_15 = ImageFont.truetype(FONT_BOLD_PATH, 15)
BOLD_14 = ImageFont.truetype(FONT_BOLD_PATH, 14)

REG_20 = ImageFont.truetype(FONT_REG_PATH, 20)
REG_19 = ImageFont.truetype(FONT_REG_PATH, 18)
REG_15 = ImageFont.truetype(FONT_REG_PATH, 15)
REG_14 = ImageFont.truetype(FONT_REG_PATH, 14)

WIDTH = 880
HEIGHT = 1024

NAVY = "#1a2a4a"
GOLD = "#c9a227"
BODY = "#1a1a1a"
RULE_GREY = "#d8dee6"
LGREY = "#eef1f4"


def wrap(text, font, max_width, first_line_offset=0.0):
    """Wrap *text* on whitespace so every line fits within *max_width*."""
    words = text.split()
    if not words:
        return []
    lines = []
    current = []
    for word in words:
        candidate = " ".join(current + [word])
        limit = max_width - first_line_offset if not lines else max_width
        if not current or font.getlength(candidate) <= limit + 1e-6:
            current.append(word)
        else:
            lines.append(" ".join(current))
            current = [word]
    if current:
        lines.append(" ".join(current))
    return lines


def draw_lines(draw, lines, y, font, fill, canvas_width, x=40, align="left", line_h=None):
    """Draw *lines* starting at *y* and return the y coordinate after the last line."""
    if line_h is None:
        line_h = font.size + 6
    for idx, line in enumerate(lines):
        if align == "center":
            line_x = (canvas_width - font.getlength(line)) / 2
        else:
            line_x = x
        draw.text((line_x, y + idx * line_h), line, fill=fill, font=font)
    return y + len(lines) * line_h


def draw_hormuz_jet_sea(img, cx, cy, half_size, primary_color, accent_color):
    """Draw a 4x-supersampled fighter jet and sea rescue line diagram at (cx, cy)."""
    scale = 4
    pad = 8
    box_size = (half_size + pad) * 2
    hi = Image.new("RGB", (box_size * scale, box_size * scale), color="white")
    hd = ImageDraw.Draw(hi)

    hcx = (half_size + pad) * scale
    hcy = (half_size + pad) * scale
    hr = half_size * scale
    lw = int(round(2.5 * scale))
    thin_lw = int(round(1.5 * scale))

    def pt(nx, ny):
        return (int(round(hcx + nx * hr)), int(round(hcy + ny * hr)))

    # Framing box with subtle navigation grid lines
    frame_r = int(round(hr * 0.92))
    hd.rounded_rectangle(
        [hcx - frame_r, hcy - frame_r, hcx + frame_r, hcy + frame_r],
        radius=8 * scale,
        fill="#f7f9fb",
        outline=RULE_GREY,
        width=thin_lw,
    )
    for g in (-0.45, 0.0, 0.45):
        gx = int(round(hcx + g * hr))
        gy = int(round(hcy + g * hr))
        hd.line([(gx, hcy - frame_r), (gx, hcy + frame_r)], fill=RULE_GREY, width=scale)
        hd.line([(hcx - frame_r, gy), (hcx + frame_r, gy)], fill=RULE_GREY, width=scale)

    # Stylized fighter jet silhouette in upper-left / center-sky tilting downward
    jet_pts = [
        pt(0.18, -0.34),   # nose tip
        pt(-0.04, -0.38),  # forward fuselage top
        pt(-0.14, -0.45),  # canopy peak
        pt(-0.26, -0.40),  # canopy rear
        pt(-0.42, -0.60),  # swept vertical tail top
        pt(-0.52, -0.60),  # tail trailing edge
        pt(-0.48, -0.38),  # rear fuselage top
        pt(-0.62, -0.35),  # exhaust nozzle top
        pt(-0.60, -0.25),  # exhaust nozzle bottom
        pt(-0.34, -0.27),  # rear ventral fuselage
        pt(-0.18, -0.14),  # delta wingtip
        pt(-0.06, -0.27),  # wing root leading
        pt(0.06, -0.29),   # intake chin
    ]
    hd.polygon(jet_pts, fill="#e4eaf2", outline=primary_color, width=lw)

    # Cockpit accent
    canopy_pts = [
        pt(-0.05, -0.38),
        pt(-0.14, -0.43),
        pt(-0.23, -0.39),
        pt(-0.09, -0.36),
    ]
    hd.polygon(canopy_pts, fill=accent_color, outline=primary_color, width=thin_lw)

    # Parachute descent arc and canopy to the right
    chute_cx, chute_cy = 0.42, -0.28
    chute_box = [
        pt(chute_cx - 0.19, chute_cy - 0.16),
        pt(chute_cx + 0.19, chute_cy + 0.14),
    ]
    hd.chord(chute_box, start=180, end=360, fill=accent_color, outline=primary_color, width=lw)
    hd.line([pt(chute_cx - 0.17, chute_cy - 0.01), pt(chute_cx, chute_cy + 0.22)], fill=primary_color, width=thin_lw)
    hd.line([pt(chute_cx + 0.17, chute_cy - 0.01), pt(chute_cx, chute_cy + 0.22)], fill=primary_color, width=thin_lw)
    hd.line([pt(chute_cx, chute_cy - 0.01), pt(chute_cx, chute_cy + 0.22)], fill=primary_color, width=thin_lw)
    # Pilot dot below harness
    px, py = pt(chute_cx, chute_cy + 0.25)
    pr = int(round(3.5 * scale))
    hd.ellipse([px - pr, py - pr, px + pr, py + pr], fill=primary_color)

    # Sea surface waves in lower band
    wave_y_base = 0.36
    sea_poly = [pt(-0.88, 0.88), pt(-0.88, wave_y_base)]
    steps = 28
    for i in range(steps + 1):
        nx = -0.88 + (1.76 * i) / steps
        # Alternating gentle wave crests
        ny = wave_y_base + (0.04 if i % 2 == 0 else -0.04)
        sea_poly.append(pt(nx, ny))
    sea_poly.append(pt(0.88, 0.88))
    hd.polygon(sea_poly, fill="#dce5f0")

    # Crisp horizontal wave lines
    for row_idx, (wy, x_start, x_end) in enumerate([
        (0.36, -0.82, 0.82),
        (0.54, -0.74, 0.74),
        (0.70, -0.58, 0.58),
    ]):
        pts = []
        seg = 12 if row_idx == 0 else 10
        for i in range(seg + 1):
            nx = x_start + ((x_end - x_start) * i) / seg
            ny = wy + (0.03 if i % 2 == 0 else -0.03)
            pts.append(pt(nx, ny))
        hd.line(pts, fill=primary_color, width=lw if row_idx == 0 else thin_lw)

    # Unmanned rescue drone boat silhouette riding the top wave
    boat_hull = [
        pt(-0.22, 0.35),
        pt(0.24, 0.35),
        pt(0.34, 0.23),
        pt(-0.16, 0.23),
    ]
    hd.polygon(boat_hull, fill=primary_color, outline=primary_color, width=thin_lw)
    boat_mast = [
        pt(-0.04, 0.23),
        pt(0.08, 0.23),
        pt(0.04, 0.14),
        pt(-0.02, 0.14),
    ]
    hd.polygon(boat_mast, fill=accent_color, outline=primary_color, width=thin_lw)
    # Rescue beacon dot on mast
    bx, by = pt(0.01, 0.10)
    br = int(round(2.5 * scale))
    hd.ellipse([bx - br, by - br, bx + br, by + br], fill=accent_color)

    # Small compass cross in top-right corner of frame
    comp_x, comp_y = pt(0.72, -0.70)
    comp_r = int(round(hr * 0.10))
    hd.line([(comp_x, comp_y - comp_r), (comp_x, comp_y + comp_r)], fill=primary_color, width=thin_lw)
    hd.line([(comp_x - comp_r, comp_y), (comp_x + comp_r, comp_y)], fill=primary_color, width=thin_lw)
    hd.ellipse(
        [comp_x - 3 * scale, comp_y - 3 * scale, comp_x + 3 * scale, comp_y + 3 * scale],
        fill=accent_color,
    )

    smooth = hi.resize((box_size, box_size), Image.Resampling.LANCZOS)
    img.paste(smooth, (cx - half_size - pad, cy - half_size - pad))


def draw_front_page(output_path):
    """Render the complete 880x1024 front page and save it to *output_path*."""
    img = Image.new("RGB", (WIDTH, HEIGHT), color="white")
    draw = ImageDraw.Draw(img)

    # 1. Masthead band (navy #1a2a4a, 120px tall, gold bottom border #c9a227)
    mast_h = 120
    draw.rectangle([0, 0, WIDTH, mast_h], fill=NAVY)
    draw_lines(draw, ["THE DAILY GLOBE"], 14, BOLD_58, "white", WIDTH, align="center", line_h=64)
    draw_lines(
        draw,
        ["SUNDAY 6 DECEMBER 2026"],
        84,
        REG_20,
        "white",
        WIDTH,
        align="center",
        line_h=24,
    )
    draw.rectangle([0, mast_h - 3, WIDTH, mast_h], fill=GOLD)

    y = mast_h + 24

    # 2. Lead story (text left, fighter jet & sea diagram right)
    lead_top = y
    lead_max_w = 570

    y = draw_lines(draw, ["HORMUZ \u00b7 MIDDLE EAST"], y, BOLD_14, NAVY, WIDTH, x=40, line_h=20)
    y += 5

    lead_headline = "F-16 DOWN NEAR HORMUZ, PILOT RESCUED"
    lead_h_lines = wrap(lead_headline, BOLD_38, lead_max_w)
    y = draw_lines(draw, lead_h_lines, y, BOLD_38, NAVY, WIDTH, x=40, line_h=44)
    y += 9

    lead_summary = (
        "A US F-16 goes down near the Strait of Hormuz and its pilot is rescued by "
        "an unmanned drone boat; the cause is under investigation, CENTCOM says."
    )
    lead_s_lines = wrap(lead_summary, REG_20, lead_max_w)
    y = draw_lines(draw, lead_s_lines, y, REG_20, BODY, WIDTH, x=40, line_h=26)

    graphic_half = 88
    graphic_cx = 740
    graphic_cy = max(lead_top + graphic_half, (lead_top + y) // 2)
    draw_hormuz_jet_sea(img, graphic_cx, graphic_cy, graphic_half, NAVY, GOLD)

    y = max(y, graphic_cy + graphic_half) + 22
    draw.rectangle([40, y, WIDTH - 40, y + 2], fill=GOLD)
    y += 22

    # 3. Four secondary stories
    stories = [
        {
            "headline": "RUSSIAN STRIKES KILL AT LEAST 12 IN UKRAINE",
            "summary": (
                "Russian missiles target Kyiv and the Kaniv hydroelectric dam on the "
                "Dnipro river, killing at least 12 people across Ukraine, officials say."
            ),
        },
        {
            "headline": "FORT HOOD GUNMAN EXECUTED BY FIRING SQUAD",
            "summary": (
                "The US Army executes former Maj. Nidal Hasan by firing squad at Fort Hood, "
                "17 years after he killed 13 people there; the first military firing squad "
                "since the Second World War."
            ),
        },
        {
            "headline": "CHINA SAMPLES ASTEROID KAMO'OALEWA",
            "summary": (
                "China's Tianwen-2 probe collects its first samples from near-Earth asteroid "
                "Kamo'oalewa, a first for China; the samples are due back on Earth in late 2027."
            ),
        },
        {
            "headline": "TUNNEL FIRE KILLS 26 IN CHINA",
            "summary": (
                "A truck tyre fire in the Jikeng tunnel in Fujian traps a bus and other "
                "vehicles, killing 26 people, state media say."
            ),
        },
    ]

    story_max_w = WIDTH - 80
    for idx, story in enumerate(stories):
        hl_lines = wrap(story["headline"], BOLD_22, story_max_w)
        y = draw_lines(draw, hl_lines, y, BOLD_22, NAVY, WIDTH, x=40, line_h=28)
        y += 4

        sl_lines = wrap(story["summary"], REG_19, story_max_w)
        y = draw_lines(draw, sl_lines, y, REG_19, BODY, WIDTH, x=40, line_h=23)

        if idx < len(stories) - 1:
            y += 18
            draw.line([(40, y), (WIDTH - 40, y)], fill=RULE_GREY, width=1)
            y += 19
        else:
            y += 20

    # 4. ALSO IN THE NEWS band (#eef1f4)
    also_prefix = "ALSO IN THE NEWS \u2014 "
    also_body = (
        "Trump names Mike Waltz press secretary \u00b7 "
        "Migrant boat sinks off Tunisia, 23 dead \u00b7 "
        "MI6 chief warns of \"potentially catastrophic\" AI risks \u00b7 "
        "Gunmen kill eight at Pakistan's Reko Diq mine, take hostages \u00b7 "
        "Nvidia misses SEC filing deadline"
    )
    also_pad_x = 16
    also_pad_y = 12
    also_line_h = 21
    prefix_w = BOLD_15.getlength(also_prefix)
    also_text_w = story_max_w - 2 * also_pad_x
    also_body_lines = wrap(also_body, REG_15, also_text_w, first_line_offset=prefix_w)
    band_h = also_pad_y * 2 + len(also_body_lines) * also_line_h - 4

    footer_h = 50
    footer_gap = 14
    band_y = max(y, HEIGHT - footer_h - footer_gap - band_h)
    assert band_y + band_h + footer_gap + footer_h <= HEIGHT, (
        f"Content overflows canvas: band ends at {band_y + band_h}, content_y={y}"
    )

    draw.rectangle([40, band_y, WIDTH - 40, band_y + band_h], fill=LGREY)
    draw.rectangle([40, band_y, 44, band_y + band_h], fill=NAVY)
    for idx, line in enumerate(also_body_lines):
        ly = band_y + also_pad_y + idx * also_line_h
        if idx == 0:
            draw.text((40 + also_pad_x, ly), also_prefix, fill=NAVY, font=BOLD_15)
            draw.text((40 + also_pad_x + prefix_w, ly), line, fill=BODY, font=REG_15)
        else:
            draw.text((40 + also_pad_x, ly), line, fill=BODY, font=REG_15)

    # 5. Footer band (navy #1a2a4a)
    footer_y = band_y + band_h + footer_gap
    draw.rectangle([0, footer_y, WIDTH, footer_y + footer_h], fill=NAVY)
    footer_txt = "SUNDAY 6 DECEMBER 2026 \u2014 THE DAILY GLOBE \u00b7 catballdev News Image Entry"
    ftw = REG_14.getlength(footer_txt)
    draw.text(((WIDTH - ftw) / 2, footer_y + 17), footer_txt, fill="white", font=REG_14)

    final_y = footer_y + footer_h
    assert final_y <= 1024, f"Final y={final_y} exceeds 1024"

    img.save(output_path)
    print(f"Saved {output_path}: {WIDTH}x{HEIGHT}, content_y={y}, band_y={band_y}, final_y={final_y}")


if __name__ == "__main__":
    out_file = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    draw_front_page(out_file)
