#!/usr/bin/env python3
"""Pure monochrome Light/Dark benchmark SVG chart generator aligned with `repos/up/benchmarks/render_charts.up`."""
import html
import json
import os
import shutil
import sys

ENGINE_ORDER = [
    ("up.plot", "up.plot (LLVM -O3)"),
    ("rust_plotters", "Rust (plotters)"),
    ("matplotlib", "Matplotlib 3.11"),
    ("seaborn", "Seaborn 0.13"),
    ("plotly_kaleido", "Plotly + Kaleido"),
]


def fmt_val(v, unit_mode):
    if unit_mode == "mb":
        return f"{v:.1f} MB"
    if unit_mode == "ms_fine":
        return f"{v:.2f} ms"
    if v >= 1000.0:
        return f"{v / 1000.0:.2f} s"
    if v < 10.0:
        return f"{v:.2f} ms"
    return f"{v:.1f} ms"


def render_up_style_svg(title, subtitle, panels, dark, out_path):
    """Render monochrome Light/Dark SVG matching `repos/up/benchmarks/render_charts.up`."""
    if dark:
        bg = "#000000"
        fg = "#ffffff"
        muted = "#a1a1aa"
        grid = "#262626"
        axis = "#ffffff"
        bar_hi = "#ffffff"
        bar_bg1 = "#111111"
        bar_bg2 = "#1c1c1e"
        bar_stroke = "#71717a"
    else:
        bg = "#ffffff"
        fg = "#101216"
        muted = "#52525b"
        grid = "#eaeaea"
        axis = "#101216"
        bar_hi = "#101216"
        bar_bg1 = "#fafafa"
        bar_bg2 = "#f0f0f2"
        bar_stroke = "#52525b"

    cols = 2 if len(panels) > 1 else 1
    rows = (len(panels) + cols - 1) // cols
    width = 972
    panel_w = (width - 48 - (cols - 1) * 24) // cols
    max_items = max((len(p["rows"]) for p in panels), default=5)
    panel_h = max(136, 48 + max_items * 24)
    height = 92 + rows * panel_h

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title)}">',
        "  <style>",
        f"    .title {{ font: 700 18px 'Gilroy', 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; fill: {fg}; }}",
        f"    .sub {{ font: 400 12px 'Gilroy', 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; fill: {muted}; }}",
        f"    .panel {{ font: 700 13px 'Gilroy', 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; fill: {fg}; }}",
        f"    .lbl {{ font: 500 11px 'Roboto Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: {muted}; }}",
        f"    .lbl-hi {{ font: 700 11px 'Roboto Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: {fg}; }}",
        f"    .val {{ font: 500 11px 'Roboto Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: {muted}; font-variant-numeric: tabular-nums; }}",
        f"    .val-hi {{ font: 700 11px 'Roboto Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: {fg}; font-variant-numeric: tabular-nums; }}",
        "  </style>",
        f'  <rect width="{width}" height="{height}" rx="10" fill="{bg}"/>',
        f'  <text x="24" y="34" class="title">{html.escape(title)}</text>',
        f'  <text x="24" y="54" class="sub">{html.escape(subtitle)}</text>',
    ]

    grid_fracs = (0.25, 0.5, 0.75, 1.0)
    for idx, p in enumerate(panels):
        c = idx % cols
        r = idx // cols
        tx = 24 + c * (panel_w + 24)
        ty = 80 + r * panel_h
        p_rows = p["rows"]
        max_v = max((row["value"] for row in p_rows), default=1.0)
        if max_v <= 0.0:
            max_v = 1.0

        axis_x = 148
        bar_max = float(panel_w - axis_x - 84)
        y_end = 26 + len(p_rows) * 24

        parts.append(f'  <g transform="translate({tx},{ty})">')
        parts.append(f'    <text x="0" y="14" class="panel">{html.escape(p["title"])}</text>')
        for gf in grid_fracs:
            gx = float(axis_x) + gf * bar_max
            parts.append(f'    <line x1="{gx:.1f}" y1="24" x2="{gx:.1f}" y2="{y_end}" stroke="{grid}" stroke-width="1"/>')
        parts.append(f'    <line x1="{axis_x}" y1="24" x2="{axis_x}" y2="{y_end}" stroke="{axis}" stroke-width="1.5"/>')

        for bi, row in enumerate(p_rows):
            name = row["label"]
            val = row["value"]
            y = 30 + bi * 24
            w = max(4.0, (val / max_v) * bar_max)
            is_up = row["key"] == "up.plot"
            lcls = "lbl-hi" if is_up else "lbl"
            vcls = "val-hi" if is_up else "val"
            fill = bar_hi if is_up else (bar_bg1 if (bi % 2) == 0 else bar_bg2)
            stroke = bar_hi if is_up else bar_stroke
            y_txt = y + 10.5
            val_x = axis_x + w + 8.0
            parts.append(f'    <text x="{axis_x - 10}" y="{y_txt:.1f}" text-anchor="end" class="{lcls}">{html.escape(name)}</text>')
            parts.append(f'    <rect x="{axis_x}" y="{y}" width="{w:.1f}" height="14" rx="3" ry="3" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
            parts.append(f'    <text x="{val_x:.1f}" y="{y_txt:.1f}" class="{vcls}">{html.escape(fmt_val(val, p["unit"]))}</text>')
        parts.append("  </g>")

    parts.append("</svg>\n")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


def main():
    res_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join("benchmarks", "results.json")
    with open(res_path, encoding="utf-8") as f:
        data = json.load(f)

    env = data.get("environment", {})
    engines = data.get("engines", {})
    mt = env.get("machineType", "n2-standard-8")
    cp = env.get("cpuPlatform", "Intel Ice Lake")
    vcpus = env.get("vcpus", 8)
    mem_gb = env.get("memoryGb", 31.3)
    subtitle = f"Isolated GCP {mt} ({cp}, {vcpus} vCPU, {mem_gb} GiB RAM, Ubuntu 24.04, page cache dropped per run)"

    def rows_for(wk):
        out = []
        for key, lbl in ENGINE_ORDER:
            if key in engines and wk in engines[key]["workloads"]:
                out.append({"key": key, "label": lbl, "value": float(engines[key]["workloads"][wk]["median_ms"])})
        return out

    def rows_cold():
        return [
            {"key": key, "label": lbl, "value": float(engines[key]["cold_start"]["median_ms"])}
            for key, lbl in ENGINE_ORDER if key in engines
        ]

    def rows_rss():
        return [
            {"key": key, "label": lbl, "value": float(engines[key]["peak_rss_mb"])}
            for key, lbl in ENGINE_ORDER if key in engines
        ]

    svg_panels = [
        {"title": "100k-point line SVG (lower is faster)", "unit": "ms", "rows": rows_for("line_100k_svg")},
        {"title": "25k-point scatter SVG (lower is faster)", "unit": "ms", "rows": rows_for("scatter_25k_svg")},
        {"title": "Multi-series bar 12x4 SVG (lower is faster)", "unit": "ms", "rows": rows_for("bar_grouped_svg")},
        {"title": "2x2 dashboard subplots SVG (lower is faster)", "unit": "ms", "rows": rows_for("subplots_dashboard_svg")},
    ]

    png_rss_panels = [
        {"title": "10k-point line PNG 820x460 (lower is faster)", "unit": "ms", "rows": rows_for("line_10k_png")},
        {"title": "10k-point scatter PNG 820x460 (lower is faster)", "unit": "ms", "rows": rows_for("scatter_10k_png")},
        {"title": "Cold start spawn -> 1k SVG (lower is faster)", "unit": "ms", "rows": rows_cold()},
        {"title": "Peak process RSS (lower is better)", "unit": "mb", "rows": rows_rss()},
    ]

    os.makedirs("docs/assets", exist_ok=True)
    web_assets = os.path.join("website", "public", "assets")
    has_web = os.path.isdir(web_assets)

    generated = []
    for dark, suffix in ((True, "dark"), (False, "light")):
        p1 = os.path.join("docs", "assets", f"bench_svg_{suffix}.svg")
        render_up_style_svg("Vector SVG Rendering Time", subtitle, svg_panels, dark, p1)
        generated.append(p1)

        p2 = os.path.join("docs", "assets", f"bench_png_rss_{suffix}.svg")
        render_up_style_svg("PNG Raster Export, Cold Start, and Peak Memory (RSS)", subtitle, png_rss_panels, dark, p2)
        generated.append(p2)

        if has_web:
            shutil.copy2(p1, os.path.join(web_assets, os.path.basename(p1)))
            shutil.copy2(p2, os.path.join(web_assets, os.path.basename(p2)))

    print("Rendered monochrome up-style benchmark SVGs:", ", ".join(generated))


if __name__ == "__main__":
    main()
