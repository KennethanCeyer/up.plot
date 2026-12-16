<p align="center">
  <img src="./docs/assets/logo_dark.svg#gh-dark-mode-only" width="440" alt="up.plot logo" />
  <img src="./docs/assets/logo_light.svg#gh-light-mode-only" width="440" alt="up.plot logo" />
</p>

<p align="center">
  Native data visualization for <a href="https://uplang.dev">up</a> with publication-grade vector SVG, pure-up PNG rasterization, interactive HTML, and inline <a href="https://upterm.uplang.dev">upterm</a> rendering.
</p>

<p align="center">
  <a href="https://github.com/KennethanCeyer/up.plot/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/KennethanCeyer/up.plot/ci.yml?branch=main&style=flat&label=CI&labelColor=222222" alt="CI" /></a>
  <a href="https://github.com/KennethanCeyer/up.plot/releases"><img src="https://img.shields.io/github/v/release/KennethanCeyer/up.plot?style=flat&label=release&labelColor=222222&color=555555" alt="Release" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/github/license/KennethanCeyer/up.plot?style=flat&label=license&labelColor=222222&color=555555" alt="License" /></a>
  <a href="https://plot.uplang.dev"><img src="https://img.shields.io/badge/docs-live-555555?style=flat&labelColor=222222" alt="Live Docs" /></a>
</p>

![up.plot demo](./docs/assets/demo_dark.svg#gh-dark-mode-only)
![up.plot demo](./docs/assets/demo_light.svg#gh-light-mode-only)

`up.plot` renders charts directly from native `up` code with zero Cairo, Matplotlib, or browser dependencies. Build composable multi-layer figures from raw lists or [up.data](https://github.com/KennethanCeyer/up.data) columns, then export to vector SVG (1.38 ms for 1,000 points), pure-`up` compressed PNG, standalone HTML, or inline terminal graphics in `upterm` via the Kitty Graphics Protocol.

## Installation

Install `up.plot` with [upkg](https://upkg.uplang.dev):

```bash
up pkg add up.plot
```

Or declare it in `upkg.toml` and run `up pkg install`:

```toml
[dependencies]
"up.plot" = "0.1.0"
```

## Quick Start

Compose an area chart with a dashed moving-average overlay and peak callout:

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
        .addArea("Actual", xs, actual, "#38bdf8")
        .addDashedLine("EMA", xs, smooth, "#f59e0b")
        .addAnnotation(6.0, 88.0, "88k peak")

    saveSvg("throughput.svg", fig)
    savePng("throughput.png", fig)
    print(renderTerminal(fig, "auto"))
}
```

Run it with:

```bash
up run -O3 examples/quickstart.up
```

## Chart Gallery

Every chart below was rendered natively by `up.plot` in both dark and light themes:

| Area + EWMA Trend | Histogram + Gaussian KDE |
| :---: | :---: |
| <img src="./docs/assets/chart_line_dark.svg#gh-dark-mode-only" width="400" alt="Area and EWMA chart" /><img src="./docs/assets/chart_line_light.svg#gh-light-mode-only" width="400" alt="Area and EWMA chart" /> | <img src="./docs/assets/chart_hist_dark.svg#gh-dark-mode-only" width="400" alt="Histogram and KDE chart" /><img src="./docs/assets/chart_hist_light.svg#gh-light-mode-only" width="400" alt="Histogram and KDE chart" /> |

| Correlation Heatmap (`up.data` + `up.plot`) | OHLC Candlestick Series |
| :---: | :---: |
| <img src="./docs/assets/chart_heatmap_dark.svg#gh-dark-mode-only" width="400" alt="Correlation heatmap" /><img src="./docs/assets/chart_heatmap_light.svg#gh-light-mode-only" width="400" alt="Correlation heatmap" /> | <img src="./docs/assets/chart_candle_dark.svg#gh-dark-mode-only" width="400" alt="Candlestick chart" /><img src="./docs/assets/chart_candle_light.svg#gh-light-mode-only" width="400" alt="Candlestick chart" /> |

Supported geometries: Line, Dashed Line, Area, Scatter, Grouped Bar, Horizontal Bar, Histogram, Gaussian KDE, Tukey Boxplot, Heatmap, Pie/Donut, Error Bar, and Candlestick, with linear/log10 Y scales and 4 built-in themes (`themeDark`, `themeLight`, `themeMonochromeDark`, `themeMonochromeLight`).

## Documentation

| Resource | Link |
| --- | --- |
| Live Website | [plot.uplang.dev](https://plot.uplang.dev) |
| Runnable Example | [examples/quickstart.up](./examples/quickstart.up) |
| API Reference (100% Coverage) | [docs/REFERENCE.md](./docs/REFERENCE.md) |
| Companion DataFrames | [up.data](https://github.com/KennethanCeyer/up.data) |
| Interactive Notebooks | [upnote](https://github.com/KennethanCeyer/upnote) |

## License

Apache-2.0. See [LICENSE](./LICENSE).
