<p align="center">
  <img src="./docs/assets/logo_dark.svg#gh-dark-mode-only" width="440" alt="up.plot logo" />
  <img src="./docs/assets/logo_light.svg#gh-light-mode-only" width="440" alt="up.plot logo" />
</p>

<p align="center">
  Native data visualization for <a href="https://uplang.dev">up</a> with 22 chart geometries, flat Light/Dark design-system themes, interactive HTML and <code>show()</code>, pure-up PNG rasterization, and inline <a href="https://upterm.uplang.dev">upterm</a> rendering.
</p>

<p align="center">
  <a href="https://github.com/KennethanCeyer/up.plot/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/KennethanCeyer/up.plot/ci.yml?branch=main&style=flat&label=CI&labelColor=222222" alt="CI" /></a>
  <a href="https://github.com/KennethanCeyer/up.plot/releases"><img src="https://img.shields.io/github/v/release/KennethanCeyer/up.plot?style=flat&label=release&labelColor=222222&color=555555" alt="Release" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/github/license/KennethanCeyer/up.plot?style=flat&label=license&labelColor=222222&color=555555" alt="License" /></a>
  <a href="https://plot.uplang.dev"><img src="https://img.shields.io/badge/docs-live-555555?style=flat&labelColor=222222" alt="Live Docs" /></a>
</p>

![up.plot demo](./docs/assets/demo_dark.svg#gh-dark-mode-only)
![up.plot demo](./docs/assets/demo_light.svg#gh-light-mode-only)

`up.plot` renders vector SVG, pure-`up` PNG, interactive HTML, and live `upnote` / `upterm` embeds directly from native `up` code without Cairo, Matplotlib, or browser build dependencies. Its default Light and Dark themes follow a flat monochrome aesthetic with restrained editorial pigments, clean spacing, and tabular numeric typography.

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

Compose an animated area chart with a dashed moving-average overlay and peak callout, then export to SVG, PNG, interactive HTML, or terminal graphics:

```up
import up.plot

func main() {
    xs = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    actual = [42.0, 48.0, 55.0, 61.0, 74.0, 88.0]
    smooth = [42.0, 44.4, 48.6, 53.6, 61.7, 72.2]

    fig = figure()
        .setTitle("Monthly Throughput")
        .setXLabel("Month")
        .setYLabel("Jobs (k)")
        .setTheme(themeDark())
        .setAnimated(true)
        .addArea("Actual", xs, actual, "")
        .addDashedLine("EMA", xs, smooth, "")
        .addAnnotation(6.0, 88.0, "88k peak")

    saveSvg("throughput.svg", fig)
    savePng("throughput.png", fig)
    saveHtml("throughput.html", fig)
    print(show(fig))
}
```

Run it natively with:

```bash
up run -O3 examples/quickstart.up
```

## Chart Gallery

Every chart below was generated natively by `up.plot` in both Dark and Light themes:

| Dual-Axis Area and Moving Average | Request Latency Histogram and KDE |
| :---: | :---: |
| <img src="./docs/assets/chart_line_dark.svg#gh-dark-mode-only" width="400" alt="Dual-axis area and moving average chart" /><img src="./docs/assets/chart_line_light.svg#gh-light-mode-only" width="400" alt="Dual-axis area and moving average chart" /> | <img src="./docs/assets/chart_hist_dark.svg#gh-dark-mode-only" width="400" alt="Histogram and KDE chart" /><img src="./docs/assets/chart_hist_light.svg#gh-light-mode-only" width="400" alt="Histogram and KDE chart" /> |

| Diverging Correlation Heatmap | Equity OHLC Candlestick and Volume |
| :---: | :---: |
| <img src="./docs/assets/chart_heatmap_dark.svg#gh-dark-mode-only" width="400" alt="Correlation heatmap" /><img src="./docs/assets/chart_heatmap_light.svg#gh-light-mode-only" width="400" alt="Correlation heatmap" /> | <img src="./docs/assets/chart_candle_dark.svg#gh-dark-mode-only" width="400" alt="Stock OHLC and volume chart" /><img src="./docs/assets/chart_candle_light.svg#gh-light-mode-only" width="400" alt="Stock OHLC and volume chart" /> |

| Polar Radar Profile | Regional Choropleth World Map |
| :---: | :---: |
| <img src="./docs/assets/chart_radar_dark.svg#gh-dark-mode-only" width="400" alt="Radar chart" /><img src="./docs/assets/chart_radar_light.svg#gh-light-mode-only" width="400" alt="Radar chart" /> | <img src="./docs/assets/chart_world_dark.svg#gh-dark-mode-only" width="400" alt="World region choropleth map" /><img src="./docs/assets/chart_world_light.svg#gh-light-mode-only" width="400" alt="World region choropleth map" /> |

Supported geometries: Line, Dashed Line, Area, Scatter, Bubble, Grouped Bar, Stacked Bar, Horizontal Bar, Histogram, Gaussian KDE, Tukey Boxplot, Violin, Heatmap, Pie/Donut, Error Bar, Candlestick, Stock + Volume, Funnel, Range/Dumbbell, Radar, Treemap, Network Graph, Waterfall, and World Map, plus Dual-Axis Combos, Subplots, and `CustomMark` custom charts.

## Peer Comparison and Benchmarks

See [docs/COMPARISON.md](./docs/COMPARISON.md) for the feature matrix against Matplotlib, Plotly, and Rust `plotters` and the isolated Google Cloud `n2-standard-8` benchmark harness (`benchmarks/run_n2.sh`).

## Documentation

| Resource | Link |
| --- | --- |
| Live Website | [plot.uplang.dev](https://plot.uplang.dev) |
| User Guide | [docs/GUIDE.md](./docs/GUIDE.md) |
| Custom Themes and Custom Charts | [docs/CUSTOMIZATION.md](./docs/CUSTOMIZATION.md) |
| Peer Comparison and Benchmarks | [docs/COMPARISON.md](./docs/COMPARISON.md) |
| API Reference (100% Docstring Coverage) | [docs/REFERENCE.md](./docs/REFERENCE.md) |

## License

Apache-2.0. See [LICENSE](./LICENSE).
