#!/usr/bin/env python3
"""Render smooth looping animated WebP previews for up.plot charts using ffmpeg (librsvg + libwebp_anim)."""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHARTS = [
    ("chart_line", "sweep_x"),
    ("chart_bar", "rise_y"),
    ("chart_bubble", "sweep_x"),
    ("chart_hist", "rise_y"),
    ("chart_heatmap", "cascade_y"),
    ("chart_candle", "sweep_x"),
    ("chart_radar", "radial_center"),
    ("chart_world", "sweep_x_map"),
    ("chart_funnel", "sweep_x_funnel"),
    ("chart_range", "sweep_x"),
    ("chart_treemap", "sweep_x"),
    ("chart_tree", "sweep_x"),
    ("chart_graph", "sweep_x"),
    ("chart_waterfall", "rise_y"),
    ("chart_violin", "rise_y"),
    ("chart_table", "cascade_y_table"),
    ("custom_bullet", "sweep_x_flat"),
    ("custom_dashboard", "sweep_x_flat"),
]


def parse_dims(svg_text):
    mw = re.search(r'width="(\d+)"', svg_text)
    mh = re.search(r'height="(\d+)"', svg_text)
    w = int(mw.group(1)) if mw else 820
    h = int(mh.group(1)) if mh else 460
    return w, h


def split_static_and_animated(svg_text, mode):
    """Split SVG into (prefix_static, body_animated, suffix) so axes/titles stay rock-solid while data animates."""
    end_idx = svg_text.rfind("</svg>")
    if end_idx < 0:
        return svg_text, "", ""

    if mode in ("sweep_x", "rise_y"):
        m = re.search(r'<g data-series-group="0">', svg_text)
        if m:
            return svg_text[:m.start()], svg_text[m.start():end_idx], "</svg>\n"
    if mode == "sweep_x_map":
        # Keep Robinson globe & graticule static; animate continent paths + labels
        m = re.search(r'<path class="up-mark"', svg_text)
        if m:
            # Find closing </g> before </svg>
            g_end = svg_text.rfind("</g>", 0, end_idx)
            if g_end > m.start():
                return svg_text[:m.start()], svg_text[m.start():g_end], svg_text[g_end:]
    if mode == "sweep_x_funnel":
        m = re.search(r'<path d="M ', svg_text)
        if m:
            return svg_text[:m.start()], svg_text[m.start():end_idx], "</svg>\n"
    if mode == "cascade_y_table":
        m = re.search(r'<g class="up-mark"', svg_text)
        if m:
            return svg_text[:m.start()], svg_text[m.start():end_idx], "</svg>\n"
    if mode == "radial_center":
        m = re.search(r'<g data-series-group="0">', svg_text)
        if m:
            return svg_text[:m.start()], svg_text[m.start():end_idx], "</svg>\n"

    # Generic split after title + subtitle (first two <text> lines after background rect)
    m_sub = re.search(r'(<text x="28" y="53"[^>]*>.*?</text>\n)', svg_text)
    if m_sub:
        return svg_text[:m_sub.end()], svg_text[m_sub.end():end_idx], "</svg>\n"
    m_title = re.search(r'(<text x="2[48]" y="3[46]"[^>]*>.*?</text>\n)', svg_text)
    if m_title:
        return svg_text[:m_title.end()], svg_text[m_title.end():end_idx], "</svg>\n"
    return svg_text[:end_idx], "", "</svg>\n"


def build_frame(prefix, body, suffix, w, h, mode, ease):
    if not body:
        return prefix + suffix
    if mode == "radial_center":
        cx = w * 0.44
        cy = h * 0.56
        sc = max(0.04, ease)
        tf = f"translate({cx:.1f},{cy:.1f}) scale({sc:.3f}) translate({-cx:.1f},{-cy:.1f})"
        return f'{prefix}<g transform="{tf}" opacity="{min(1.0, 0.25 + ease * 0.75):.2f}">{body}</g>{suffix}'
    if mode == "rise_y":
        top_y = h - 56.0
        cur_y = top_y - ease * (top_y - 64.0)
        clip_h = h - cur_y
        clip = f'<defs><clipPath id="upAnimC"><rect x="0" y="{cur_y:.1f}" width="{w}" height="{clip_h:.1f}" /></clipPath></defs>'
        return f'{prefix}{clip}<g clip-path="url(#upAnimC)">{body}</g>{suffix}'
    if mode in ("cascade_y", "cascade_y_table"):
        start_y = 114.0 if mode == "cascade_y_table" else 76.0
        cur_h = max(2.0, ease * (h - start_y))
        clip = f'<defs><clipPath id="upAnimC"><rect x="0" y="{start_y:.1f}" width="{w}" height="{cur_h:.1f}" /></clipPath></defs>'
        return f'{prefix}{clip}<g clip-path="url(#upAnimC)">{body}</g>{suffix}'
    # Default smooth left-to-right sweep
    start_x = 48.0 if mode == "sweep_x_map" else (24.0 if mode in ("sweep_x_funnel", "sweep_x_flat") else 64.0)
    cur_w = start_x + ease * (w - start_x)
    clip = f'<defs><clipPath id="upAnimC"><rect x="0" y="0" width="{cur_w:.1f}" height="{h}" /></clipPath></defs>'
    return f'{prefix}{clip}<g clip-path="url(#upAnimC)">{body}</g>{suffix}'


def render_animated_webp(svg_path, webp_path, mode):
    with open(svg_path, encoding="utf-8") as f:
        svg_text = f.read()
    w, h = parse_dims(svg_text)
    prefix, body, suffix = split_static_and_animated(svg_text, mode)

    anim_frames = 18
    hold_frames = 22
    with tempfile.TemporaryDirectory() as td:
        for i in range(anim_frames):
            t = i / float(anim_frames - 1)
            ease = 1.0 - (1.0 - t) ** 3
            frame_svg = build_frame(prefix, body, suffix, w, h, mode, ease)
            with open(os.path.join(td, f"f_{i:03d}.svg"), "w", encoding="utf-8") as out:
                out.write(frame_svg)
        for i in range(anim_frames, anim_frames + hold_frames):
            with open(os.path.join(td, f"f_{i:03d}.svg"), "w", encoding="utf-8") as out:
                out.write(svg_text)
        cmd = [
            "ffmpeg", "-y", "-loglevel", "error",
            "-framerate", "14",
            "-i", os.path.join(td, "f_%03d.svg"),
            "-vcodec", "libwebp_anim",
            "-loop", "0",
            "-preset", "drawing",
            "-quality", "86",
            "-compression_level", "5",
            webp_path,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"ffmpeg failed on {svg_path}: {res.stderr}")


def main():
    docs_assets = os.path.join("docs", "assets")
    web_assets = os.path.join("website", "public", "assets")
    has_web = os.path.isdir(web_assets)
    total_bytes = 0
    count = 0

    for base, mode in CHARTS:
        for suffix in ("dark", "light"):
            svg_path = os.path.join(docs_assets, f"{base}_{suffix}.svg")
            if not os.path.exists(svg_path):
                continue
            webp_name = f"{base}_{suffix}.webp"
            webp_path = os.path.join(docs_assets, webp_name)
            render_animated_webp(svg_path, webp_path, mode)
            sz = os.path.getsize(webp_path)
            total_bytes += sz
            count += 1
            if has_web:
                shutil.copy2(webp_path, os.path.join(web_assets, webp_name))

    # Also copy hero demo animated WebP from chart_line (dual-axis smooth combo)
    for suffix in ("dark", "light"):
        src = os.path.join(docs_assets, f"chart_line_{suffix}.webp")
        dst = os.path.join(docs_assets, f"demo_{suffix}.webp")
        shutil.copy2(src, dst)
        if has_web:
            shutil.copy2(dst, os.path.join(web_assets, f"demo_{suffix}.webp"))

    print(f"Rendered {count} animated WebP charts ({total_bytes / 1024.0:.1f} KB total) + hero demo WebPs.")


if __name__ == "__main__":
    main()
