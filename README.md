<p align="center">
  <img src="./docs/assets/logo_dark.svg#gh-dark-mode-only" width="440" alt="up.plot logo" />
  <img src="./docs/assets/logo_light.svg#gh-light-mode-only" width="440" alt="up.plot logo" />
</p>

<p align="center">
  Native data visualization for <a href="https://uplang.dev">up</a> with 24 chart geometries, <code>wrapup</code> design-system Light/Dark themes, smooth splines, interactive <code>show()</code> and web/<code>upnote</code> embeds, pure-up PNG rasterization, and inline <a href="https://upterm.uplang.dev">upterm</a> rendering.
</p>

<p align="center">
  <a href="https://github.com/KennethanCeyer/up.plot/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/KennethanCeyer/up.plot/ci.yml?branch=main&style=flat&label=CI&labelColor=222222" alt="CI" /></a>
  <a href="https://github.com/KennethanCeyer/up.plot/releases"><img src="https://img.shields.io/github/v/release/KennethanCeyer/up.plot?style=flat&label=release&labelColor=222222&color=555555" alt="Release" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/github/license/KennethanCeyer/up.plot?style=flat&label=license&labelColor=222222&color=555555" alt="License" /></a>
  <a href="https://plot.uplang.dev"><img src="https://img.shields.io/badge/docs-live-555555?style=flat&labelColor=222222" alt="Live Docs" /></a>
</p>

![up.plot demo](./docs/assets/demo_dark.svg#gh-dark-mode-only)
![up.plot demo](./docs/assets/demo_light.svg#gh-light-mode-only)

`up.plot` renders vector SVG, pure-`up` PNG, self-contained interactive HTML embeds, and live `upnote` / `upterm` visualizations directly from native `up` code without Cairo, Matplotlib, or browser build dependencies. Its themes lock directly to the `wrapup` v0.2.4 flat minimalist design system (`#000000` / `#ffffff`, crisp `12px` card radius, tabular `Roboto Mono` numerals, and perceptually calibrated accents and colormaps).

## Install

Install `up.plot` with [upkg](https://upkg.uplang.dev):

```bash
up pkg add up.plot
```

Or declare it in `upkg.toml` and run `up pkg install`:

```toml
[dependencies]
"up.plot" = "0.2.0"
```

## Quick Start

Compose a smooth animated dual-axis combo chart with a target reference line and peak callout, then export to SVG, PNG, drop-in interactive web embed, or live `show()`:

```up
import up.plot

func main() {
    xs = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    actual = [42.0, 49.0, 54.0, 63.0, 76.0, 88.0]
    ema = [42.0, 44.8, 48.5, 54.3, 62.9, 71.2]
    rate = [2.1, 2.4, 2.6, 3.0, 3.4, 3.9]

    fig = figure()
        .setTitle("Monthly Throughput and Conversion")
        .setXLabel("Month")
        .setYLabel("Jobs (k)")
        .setRightYLabel("Rate (%)")
        .setTheme(themeDark())
        .setSmooth(true)
        .setPoints(true)
        .setAnimated(true)
        .addArea("Actual", xs, actual, "")
        .addDashedLine("EMA", xs, ema, "")
        .addRightLine("Rate", xs, rate, "")
        .addReferenceLine(80.0, "Target 80k", "")
        .addAnnotation(6.0, 88.0, "88k peak")

    saveSvg("throughput.svg", fig)
    savePng("throughput.png", fig)
    saveEmbed("throughput_embed.html", fig)
    saveHtml("throughput.html", fig)
    print(show(fig))
}
```

Run it natively with:

```bash
up run -O3 examples/quickstart.up
```

## Chart Gallery

Every chart below was generated natively by `up.plot` in both Dark and Light design-system themes:

| Dual-Axis Smooth Area & Conversion Combo | Inference Efficiency Bubble Frontier |
| :---: | :---: |
| <img src="./docs/assets/chart_line_dark.svg#gh-dark-mode-only" width="400" alt="Dual-axis smooth area combo chart" /><img src="./docs/assets/chart_line_light.svg#gh-light-mode-only" width="400" alt="Dual-axis smooth area combo chart" /> | <img src="./docs/assets/chart_bubble_dark.svg#gh-dark-mode-only" width="400" alt="Bubble efficiency chart" /><img src="./docs/assets/chart_bubble_light.svg#gh-light-mode-only" width="400" alt="Bubble efficiency chart" /> |

| Diverging Correlation Heatmap | Equity OHLC Stock & Volume |
| :---: | :---: |
| <img src="./docs/assets/chart_heatmap_dark.svg#gh-dark-mode-only" width="400" alt="Correlation heatmap" /><img src="./docs/assets/chart_heatmap_light.svg#gh-light-mode-only" width="400" alt="Correlation heatmap" /> | <img src="./docs/assets/chart_candle_dark.svg#gh-dark-mode-only" width="400" alt="Stock OHLC and volume chart" /><img src="./docs/assets/chart_candle_light.svg#gh-light-mode-only" width="400" alt="Stock OHLC and volume chart" /> |

| Polar Radar Profile | Multi-Polygon World Map |
| :---: | :---: |
| <img src="./docs/assets/chart_radar_dark.svg#gh-dark-mode-only" width="400" alt="Radar chart" /><img src="./docs/assets/chart_radar_light.svg#gh-light-mode-only" width="400" alt="Radar chart" /> | <img src="./docs/assets/chart_world_dark.svg#gh-dark-mode-only" width="400" alt="World region choropleth map" /><img src="./docs/assets/chart_world_light.svg#gh-light-mode-only" width="400" alt="World region choropleth map" /> |

| Conversion Funnel | Tail Latency Range (Dumbbell) |
| :---: | :---: |
| <img src="./docs/assets/chart_funnel_dark.svg#gh-dark-mode-only" width="400" alt="Conversion funnel chart" /><img src="./docs/assets/chart_funnel_light.svg#gh-light-mode-only" width="400" alt="Conversion funnel chart" /> | <img src="./docs/assets/chart_range_dark.svg#gh-dark-mode-only" width="400" alt="Latency range dumbbell chart" /><img src="./docs/assets/chart_range_light.svg#gh-light-mode-only" width="400" alt="Latency range dumbbell chart" /> |

| Hierarchical Node-Link Tree | Directed Network Graph |
| :---: | :---: |
| <img src="./docs/assets/chart_tree_dark.svg#gh-dark-mode-only" width="400" alt="Hierarchical node-link tree" /><img src="./docs/assets/chart_tree_light.svg#gh-light-mode-only" width="400" alt="Hierarchical node-link tree" /> | <img src="./docs/assets/chart_graph_dark.svg#gh-dark-mode-only" width="400" alt="Directed network graph" /><img src="./docs/assets/chart_graph_light.svg#gh-light-mode-only" width="400" alt="Directed network graph" /> |

| Weight-Balanced Treemap | Executive Subplots Dashboard |
| :---: | :---: |
| <img src="./docs/assets/chart_treemap_dark.svg#gh-dark-mode-only" width="400" alt="Balanced treemap" /><img src="./docs/assets/chart_treemap_light.svg#gh-light-mode-only" width="400" alt="Balanced treemap" /> | <img src="./docs/assets/custom_dashboard_dark.svg#gh-dark-mode-only" width="400" alt="Subplots dashboard" /><img src="./docs/assets/custom_dashboard_light.svg#gh-light-mode-only" width="400" alt="Subplots dashboard" /> |

Supported 24 geometries: Line/Spline, Dashed Line, Gradient Area, Scatter, Bubble, Grouped Bar, Stacked Bar, Horizontal Bar, Histogram, Gaussian KDE, Tukey Boxplot, Mirrored Violin, Heatmap, Pie/Donut, Error Bar, Candlestick, Stock + Volume, Funnel, Range/Dumbbell, Polar Radar, Balanced Treemap, Hierarchical Tree, Directed Network Graph, Waterfall, World Choropleth Map, and Radial KPI Gauge — plus Dual-Axis Combos, Reference Lines, Multi-Panel `Subplots`, and `CustomMark` custom charts.

## Benchmarks (GCP `n2-standard-8`, Intel Ice Lake)

Measured head-to-head on an isolated ephemeral Google Cloud **`n2-standard-8`** VM (`Intel(R) Xeon(R) CPU @ 2.60GHz`, Intel Ice Lake, 8 vCPU, 31.3 GB RAM, Ubuntu 24.04.5 LTS, Linux `7.0.0-1021-gcp`, OS page caches dropped, 1 warmup + median of 5 runs, valid SVG/PNG output verified across all 5 engines — [CI Run #49962046011](https://github.com/KennethanCeyer/up/actions/runs/49962046011)):

![up.plot vs Peer Libraries — Vector SVG Rendering](./docs/assets/bench_svg_dark.svg#gh-dark-mode-only)
![up.plot vs Peer Libraries — Vector SVG Rendering](./docs/assets/bench_svg_light.svg#gh-light-mode-only)

![up.plot vs Peer Libraries — PNG Export, Cold Start & Peak RSS](./docs/assets/bench_png_rss_dark.svg#gh-dark-mode-only)
![up.plot vs Peer Libraries — PNG Export, Cold Start & Peak RSS](./docs/assets/bench_png_rss_light.svg#gh-light-mode-only)

| Workload (Lower is better) | `up.plot` (`-O3`) | Rust `plotters` (`--release`) | Matplotlib `3.11.2` | Seaborn `0.13.2` | Plotly `7.2` + Kaleido | `up.plot` vs Matplotlib |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **100k-Point Line (SVG)** | **12.49 ms** | 8.77 ms | 42.28 ms | 90.73 ms | 1,835.56 ms | **3.4x faster** |
| **25k-Point Scatter (SVG)** | **2.46 ms** | 11.07 ms | 254.43 ms | 275.56 ms | 2,808.75 ms | **103x faster** |
| **Multi-Series Bar 12x4 (SVG)** | **0.29 ms** | 0.15 ms | 85.92 ms | 136.16 ms | 1,653.11 ms | **296x faster** |
| **20x20 Matrix Heatmap (SVG)** | **1.70 ms** | 0.27 ms | 80.74 ms | 210.02 ms | 1,683.56 ms | **47.5x faster** |
| **2x2 Dashboard Subplots (SVG)** | **7.57 ms** | 1.57 ms | 168.39 ms | 353.64 ms | 1,829.21 ms | **22.2x faster** |
| **10k-Point Line (PNG 820x460)** | **13.07 ms** | 2.60 ms | 57.48 ms | 74.70 ms | 1,687.60 ms | **4.4x faster** |
| **10k-Point Scatter (PNG 820x460)** | **25.24 ms** | 7.68 ms | 60.86 ms | 77.32 ms | 2,178.95 ms | **2.4x faster** |
| **Cold Start (Spawn -> 1k SVG)** | **1.58 ms** | 11.39 ms | 635.57 ms | 983.97 ms | 2,001.39 ms | **401x faster** |
| **Peak Process RSS (Isolated Suite)** | **11.8 MB** | 13.6 MB | 107.5 MB | 219.3 MB | 193.0 MB | **9.1x leaner** |

Reproduce on an isolated ephemeral GCP `n2-standard-8` VM:

```bash
gh workflow run bench-n2-gcp.yml -R KennethanCeyer/up --ref main \
  -f ref=main -f suite=repo -f target_repo=up.plot -f target_ref=main -f bench_profile=data-plot
```

See [docs/COMPARISON.md](./docs/COMPARISON.md), [benchmarks/results.json](./benchmarks/results.json), and [plot.uplang.dev/benchmarks](https://plot.uplang.dev/benchmarks) for full methodology, output byte verification, and interactive charts.

## Documentation

| Resource | Link |
| --- | --- |
| Live Website & Interactive Studio | [plot.uplang.dev](https://plot.uplang.dev) |
| User Guide & Full Chart Gallery | [docs/GUIDE.md](./docs/GUIDE.md) |
| Themes, Palettes & Custom Chart Authoring Guide | [docs/CUSTOMIZATION.md](./docs/CUSTOMIZATION.md) |
| Peer Comparison and Benchmarks | [docs/COMPARISON.md](./docs/COMPARISON.md) |
| API Reference (100% Docstring Coverage) | [docs/REFERENCE.md](./docs/REFERENCE.md) |

## License

Apache-2.0. See [LICENSE](./LICENSE).
