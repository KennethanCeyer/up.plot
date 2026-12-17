<p align="center">
  <img src="./docs/assets/logo_dark.svg#gh-dark-mode-only" width="380" alt="up.plot logo" />
  <img src="./docs/assets/logo_light.svg#gh-light-mode-only" width="380" alt="up.plot logo" />
</p>

<p align="center">
  Native data visualization for <a href="https://uplang.dev">up</a> — 26 chart &amp; table geometries, min/max/mean/trend statistical guides, vertical/horizontal orientation options, diverging diff charts, interactive <code>show()</code> &amp; web/<code>upnote</code> embeds, and <code>wrapup</code> Light/Dark themes.
</p>

<p align="center">
  <a href="https://github.com/KennethanCeyer/up.plot/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/KennethanCeyer/up.plot/ci.yml?branch=main&style=flat&label=CI&labelColor=222222" alt="CI" /></a>
  <a href="https://github.com/KennethanCeyer/up.plot/releases"><img src="https://img.shields.io/github/v/release/KennethanCeyer/up.plot?style=flat&label=release&labelColor=222222&color=555555" alt="Release" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/github/license/KennethanCeyer/up.plot?style=flat&label=license&labelColor=222222&color=555555" alt="License" /></a>
  <a href="https://plot.uplang.dev"><img src="https://img.shields.io/badge/live_demos-plot.uplang.dev-555555?style=flat&labelColor=222222" alt="Live Demos" /></a>
</p>

<p align="center">
  <img src="./docs/assets/demo_dark.webp#gh-dark-mode-only" width="760" alt="up.plot animated chart preview (dark)" />
  <img src="./docs/assets/demo_light.webp#gh-light-mode-only" width="760" alt="up.plot animated chart preview (light)" />
</p>

## Install

Requires `up` v0.3.0 or newer (see [uplang.dev](https://uplang.dev)):

```bash
up pkg add up.plot
```

Or declare it in `upkg.toml` and run `up pkg install`:

```toml
[toolchain]
up = "0.3.0"

[dependencies]
"up.plot" = "0.2.0"
```

## Quick Start (30 Seconds)

Chain `.setTitle()`, `.setTheme()`, and one or more `.add*()` layers, then export to SVG, PNG, interactive HTML embed, or live `show()`:

```up
import { figure, saveEmbed, savePng, saveSvg, show, themeDark } from up.plot

func main() {
    xs = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    actual = [42.0, 49.0, 54.0, 63.0, 76.0, 88.0]
    rate = [2.1, 2.4, 2.6, 3.0, 3.4, 3.9]

    fig = figure()
        .setTitle("Monthly Throughput and Conversion")
        .setTheme(themeDark())           # or themeLight(), themeEditorialDark()
        .setSmooth(true)                 # Catmull-Rom cubic Bezier splines
        .setPoints(true)                 # haloed vertex markers
        .addArea("Actual", xs, actual, "")
        .addRightLine("Rate", xs, rate, "")
        .addReferenceLine(80.0, "Target 80k", "")

    saveSvg("chart.svg", fig)            # standalone vector SVG
    savePng("chart.png", fig)            # pure-up RGBA PNG (zero C deps)
    saveEmbed("embed.html", fig)         # interactive web widget (zoom/pan/hover)
    print(show(fig))                     # auto: upnote / upterm / browser HTML
}
```

Design charts visually with live preview and real-time `up.plot` code at **[plot.uplang.dev/editor](https://plot.uplang.dev/editor)**, or explore interactive demos at **[plot.uplang.dev/playground](https://plot.uplang.dev/playground)**.

## Chart Showcase

Every preview below is an animated WebP rendered directly from native `up.plot` SVG output in Dark and Light themes. See [docs/GUIDE.md](./docs/GUIDE.md) for copy-paste runnable snippets and parameter explanations for every chart.

| Scatter + Stat Guides &amp; Trendline (`setStatGuides` + `setTrendline`) | Diverging Diff Chart (`addDiff` + `setHorizontal`) |
| :---: | :---: |
| <img src="./docs/assets/chart_scatter_stats_dark.webp#gh-dark-mode-only" width="400" alt="Scatter chart with min/max/mean guides and OLS trendline" /><img src="./docs/assets/chart_scatter_stats_light.webp#gh-light-mode-only" width="400" alt="Scatter chart with min/max/mean guides and OLS trendline" /> | <img src="./docs/assets/chart_diff_dark.webp#gh-dark-mode-only" width="400" alt="Diverging diff comparison chart" /><img src="./docs/assets/chart_diff_light.webp#gh-light-mode-only" width="400" alt="Diverging diff comparison chart" /> |

| Horizontal Bar + Stat Guides (`setHorizontal(true)` + `addStatSummary`) | Latency Range + Stats (`addRange` + `setVertical`/`setHorizontal`) |
| :---: | :---: |
| <img src="./docs/assets/chart_hbar_stats_dark.webp#gh-dark-mode-only" width="400" alt="Horizontal bar with stat guides" /><img src="./docs/assets/chart_hbar_stats_light.webp#gh-light-mode-only" width="400" alt="Horizontal bar with stat guides" /> | <img src="./docs/assets/chart_range_dark.webp#gh-dark-mode-only" width="400" alt="Latency range dumbbell chart with stat guides" /><img src="./docs/assets/chart_range_light.webp#gh-light-mode-only" width="400" alt="Latency range dumbbell chart with stat guides" /> |

| Dual-Axis Area Combo (`addArea` + `addRightLine`) | Natural Earth 50m World Map (`addWorldMap`) |
| :---: | :---: |
| <img src="./docs/assets/chart_line_dark.webp#gh-dark-mode-only" width="400" alt="Dual-axis smooth area combo" /><img src="./docs/assets/chart_line_light.webp#gh-light-mode-only" width="400" alt="Dual-axis smooth area combo" /> | <img src="./docs/assets/chart_world_dark.webp#gh-dark-mode-only" width="400" alt="Robinson world map" /><img src="./docs/assets/chart_world_light.webp#gh-light-mode-only" width="400" alt="Robinson world map" /> |

| Equity Stock OHLC + Volume (`addStock`) | Diverging Heatmap (`addHeatmap`) |
| :---: | :---: |
| <img src="./docs/assets/chart_candle_dark.webp#gh-dark-mode-only" width="400" alt="Stock OHLC and volume" /><img src="./docs/assets/chart_candle_light.webp#gh-light-mode-only" width="400" alt="Stock OHLC and volume" /> | <img src="./docs/assets/chart_heatmap_dark.webp#gh-dark-mode-only" width="400" alt="Diverging heatmap" /><img src="./docs/assets/chart_heatmap_light.webp#gh-light-mode-only" width="400" alt="Diverging heatmap" /> |

<details>
<summary>More charts: Grouped Bar, Bubble, Radar, Range, Tree, Graph, Treemap, Waterfall, Violin &amp; Subplots</summary>

| Grouped Bar (`addBar`) | Bubble Frontier (`addBubble`) |
| :---: | :---: |
| <img src="./docs/assets/chart_bar_dark.webp#gh-dark-mode-only" width="400" alt="Grouped bar chart" /><img src="./docs/assets/chart_bar_light.webp#gh-light-mode-only" width="400" alt="Grouped bar chart" /> | <img src="./docs/assets/chart_bubble_dark.webp#gh-dark-mode-only" width="400" alt="Bubble frontier chart" /><img src="./docs/assets/chart_bubble_light.webp#gh-light-mode-only" width="400" alt="Bubble frontier chart" /> |

| Polar Radar (`addRadar`) | Latency Range (`addRange`) |
| :---: | :---: |
| <img src="./docs/assets/chart_radar_dark.webp#gh-dark-mode-only" width="400" alt="Polar radar chart" /><img src="./docs/assets/chart_radar_light.webp#gh-light-mode-only" width="400" alt="Polar radar chart" /> | <img src="./docs/assets/chart_range_dark.webp#gh-dark-mode-only" width="400" alt="Latency range dumbbell chart" /><img src="./docs/assets/chart_range_light.webp#gh-light-mode-only" width="400" alt="Latency range dumbbell chart" /> |

| Hierarchical Tree (`addTree`) | Directed Graph (`addGraph`) |
| :---: | :---: |
| <img src="./docs/assets/chart_tree_dark.webp#gh-dark-mode-only" width="400" alt="Hierarchical tree" /><img src="./docs/assets/chart_tree_light.webp#gh-light-mode-only" width="400" alt="Hierarchical tree" /> | <img src="./docs/assets/chart_graph_dark.webp#gh-dark-mode-only" width="400" alt="Directed network graph" /><img src="./docs/assets/chart_graph_light.webp#gh-light-mode-only" width="400" alt="Directed network graph" /> |

| Margin Waterfall (`addWaterfall`) | 2x2 Dashboard (`subplots`) |
| :---: | :---: |
| <img src="./docs/assets/chart_waterfall_dark.webp#gh-dark-mode-only" width="400" alt="Cashflow waterfall" /><img src="./docs/assets/chart_waterfall_light.webp#gh-light-mode-only" width="400" alt="Cashflow waterfall" /> | <img src="./docs/assets/custom_dashboard_dark.webp#gh-dark-mode-only" width="400" alt="Subplots dashboard" /><img src="./docs/assets/custom_dashboard_light.webp#gh-light-mode-only" width="400" alt="Subplots dashboard" /> |

</details>

## Benchmarks

> [!NOTE]
> **Benchmarking environment:** Collected on an isolated, fixed-spec **GCP `n2-standard-8` (Intel Ice Lake Xeon @ 2.60 GHz, 8 vCPU, 31.3 GiB RAM, Ubuntu 24.04 LTS)** provisioned solely for benchmarking and torn down afterward. Linux page caches (`sync && echo 3 > /proc/sys/vm/drop_caches`) are cleared before runs; every workload measures 1 warmup + median of 5 runs with verified SVG/PNG outputs (`all_valid = true`). Full harness, raw JSON baselines, and [CI Run #49962046011](https://github.com/KennethanCeyer/up/actions/runs/49962046011) live in [benchmarks/](./benchmarks/).
>
> **Empirical validation posture:** Performance numbers reflect these specific isolated workloads and toolchains; we encourage running the reproducible harness on your own chart densities and reporting edge cases via [issues](https://github.com/KennethanCeyer/up.plot/issues).

Toolchains compared: **`up.plot`** (LLVM 18 `-O3`), **Rust `plotters 0.3.7`** (`rustc 1.100.1 --release`), **Matplotlib `3.11.2`**, **Seaborn `0.13.2`**, and **Plotly `7.2.0` + Kaleido**.

![Vector SVG Rendering Time](./docs/assets/bench_svg_dark.svg#gh-dark-mode-only)
![Vector SVG Rendering Time](./docs/assets/bench_svg_light.svg#gh-light-mode-only)

![PNG Raster Export, Cold Start, and Peak Memory (RSS)](./docs/assets/bench_png_rss_dark.svg#gh-dark-mode-only)
![PNG Raster Export, Cold Start, and Peak Memory (RSS)](./docs/assets/bench_png_rss_light.svg#gh-light-mode-only)

<details>
<summary>Full 9-workload latency &amp; RSS table and GCP reproduction command</summary>

| Workload (Lower is better) | `up.plot` (`-O3`) | Rust `plotters` | Matplotlib `3.11` | Seaborn `0.13` | Plotly + Kaleido |
| --- | ---: | ---: | ---: | ---: | ---: |
| **100k-Point Line (SVG)** | **12.49 ms** | 8.77 ms | 42.28 ms | 90.73 ms | 1,835.56 ms |
| **25k-Point Scatter (SVG)** | **2.46 ms** | 11.07 ms | 254.43 ms | 275.56 ms | 2,808.75 ms |
| **Multi-Series Bar 12×4 (SVG)** | **0.29 ms** | 0.15 ms | 85.92 ms | 136.16 ms | 1,653.11 ms |
| **20×20 Heatmap (SVG)** | **1.70 ms** | 0.27 ms | 80.74 ms | 210.02 ms | 1,683.56 ms |
| **2×2 Subplots Dashboard (SVG)** | **7.57 ms** | 1.57 ms | 168.39 ms | 353.64 ms | 1,829.21 ms |
| **10k-Point Line (PNG 820×460)** | **13.07 ms** | 2.60 ms | 57.48 ms | 74.70 ms | 1,687.60 ms |
| **10k-Point Scatter (PNG 820×460)** | **25.24 ms** | 7.68 ms | 60.86 ms | 77.32 ms | 2,178.95 ms |
| **Cold Start (Spawn → 1k SVG)** | **1.58 ms** | 11.39 ms | 635.57 ms | 983.97 ms | 2,001.39 ms |
| **Peak Process RSS (Suite)** | **11.8 MB** | 13.6 MB | 107.5 MB | 219.3 MB | 193.0 MB |

```bash
gh workflow run bench-n2-gcp.yml -R KennethanCeyer/up --ref main \
  -f ref=main -f suite=repo -f target_repo=up.plot -f target_ref=main -f bench_profile=data-plot
```

</details>

## Documentation

| Guide | What it covers |
| --- | --- |
| [Visual Chart Editor &amp; Runner](https://plot.uplang.dev/editor) | Visual inspector (Vertical/Horizontal orientation, min/max/mean/trend guides, Natural Earth 50m maps) + runnable `up.plot` code editor (`Ctrl+Enter`) |
| [Live Interactive Studio](https://plot.uplang.dev/playground) | Try 13 live interactive charts with runnable `up` snippets and hover inspection |
| [Cookbook &amp; Chart Guide](./docs/GUIDE.md) | Step-by-step runnable snippets, parameter notes, and animated previews for every chart |
| [Themes &amp; Custom Charts](./docs/CUSTOMIZATION.md) | Theme tokens, colormaps, `CustomMark` primitives, and `Subplots` dashboards |
| [Comparison &amp; Benchmarks](./docs/COMPARISON.md) | Feature matrix vs Matplotlib, Seaborn, Plotly, Rust `plotters`, and GCP `n2-standard-8` audit |
| [API Reference](./docs/REFERENCE.md) | Auto-generated complete symbol reference (100% docstring coverage) |

## License

Apache-2.0. See [LICENSE](./LICENSE).
