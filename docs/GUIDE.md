# Cookbook & Step-by-Step Guide

Requires `up` v0.5.14 or newer (`[toolchain] up = "0.5.14"` in `upkg.toml`). Every chart in `up.plot` follows the same 3-step fluent pattern:

1. **Create a canvas**: `figure()` (default `820x460`) or `figureSize(w, h)`
2. **Configure & add layers**: `.setTitle(...)`, `.setTheme(...)`, `.addLine(...)` / `.addBar(...)` / `.addTable(...)` / etc.
3. **Export or display**: `saveSvg(...)`, `savePng(...)`, `saveEmbed(...)`, `saveHtml(...)`, or `show(fig)`

Build charts visually with live preview and runnable `up.plot` code (`Ctrl+Enter`) at **[plot.uplang.dev/editor](https://plot.uplang.dev/editor)**, or explore 13 interactive demos at **[plot.uplang.dev/playground](https://plot.uplang.dev/playground)**.

---

## 0. Statistical Guides, Orientation Options & Diverging Diff Charts

Any Cartesian chart (`addScatter`, `addLine`, `addArea`, `addBar`, `addStackedBar`), `addRange`, or `addDiff` can overlay descriptive statistical guides and switch orientation with single fluent options:

| Option | Purpose |
| --- | --- |
| `.setStatGuides(min, max, mean, median)` | Overlay collision-free min, max, arithmetic mean, and median threshold lines + mono badges |
| `.addStatSummary()` | Convenience shorthand for `.setStatGuides(true, true, true, false)` |
| `.setStatBand(true)` | Shade the `+/- 1σ` standard-deviation band around the arithmetic mean |
| `.setTrendline(true)` | Fit an OLS linear regression line (`y = a·x + b`) with `R²` readout on scatter/line plots |
| `.setHorizontal(true)` / `.setVertical(true)` | Flip layout orientation for `addBar`, `addStackedBar`, `addRange`, and `addDiff` |

<p align="center">
  <img src="./assets/chart_scatter_stats_dark.webp#gh-dark-mode-only" width="680" alt="Scatter with min/max/mean guides and OLS trendline" />
  <img src="./assets/chart_scatter_stats_light.webp#gh-light-mode-only" width="680" alt="Scatter with min/max/mean guides and OLS trendline" />
</p>

```up
import { figure, saveSvg, themeDark } from up.plot

func main() {
    xs = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0]
    ys = [14.2, 18.6, 16.4, 23.1, 27.8, 25.4, 31.2, 36.8, 34.5, 41.2]

    fig = figure()
        .setTitle("Batch Size vs Tail Latency (Stat Guides)")
        .setXLabel("Batch Size (k)").setYLabel("Latency (ms)")
        .setTheme(themeDark())
        .addScatter("Observations", xs, ys, "")
        .setStatGuides(true, true, true, false)  # min, max, mean lines + badges
        .setStatBand(true)                       # +/- 1 sigma shaded band
        .setTrendline(true)                      # OLS regression line + R^2 pill
    saveSvg("scatter_stats.svg", fig)
}
```

### Diverging Diff Charts & Horizontal/Vertical Bar or Range

<p align="center">
  <img src="./assets/chart_diff_dark.webp#gh-dark-mode-only" width="400" alt="Diverging diff chart" />
  <img src="./assets/chart_diff_light.webp#gh-light-mode-only" width="400" alt="Diverging diff chart" />
  <img src="./assets/chart_hbar_stats_dark.webp#gh-dark-mode-only" width="400" alt="Horizontal bar with statistical guides" />
  <img src="./assets/chart_hbar_stats_light.webp#gh-light-mode-only" width="400" alt="Horizontal bar with statistical guides" />
</p>

```up
import { figure, saveSvg, themeDark } from up.plot

func main() {
    cats = ["Parser", "Planner", "Cache", "Codec", "Vector"]
    v1 = [18.4, 24.0, 9.5, 31.2, 42.0]
    v2 = [12.2, 27.6, 6.1, 21.8, 29.4]

    # Signed before-vs-after diff (chain .setHorizontal(true) to flip sideways)
    diffFig = figure()
        .setTitle("Engine Latency Diff (v2 vs v1)")
        .setTheme(themeDark())
        .addDiff("v2 vs v1", cats, v1, v2)
        .setStatGuides(true, true, true, false)
    saveSvg("diff.svg", diffFig)

    # Horizontal bar or vertical range using unified orientation options
    hbarFig = figure()
        .setTitle("P99 Latency (Horizontal Bar + Stats)")
        .setTheme(themeDark())
        .addBar("P99", cats, v2, "")
        .setHorizontal(true)
        .addStatSummary()
        .setStatBand(true)
    saveSvg("hbar_stats.svg", hbarFig)
}
```

---

## 1. Line, Area & Dual-Axis Combo

Combine an area trend, a dashed moving average, a secondary right Y axis (`addRightLine`), a horizontal threshold (`addReferenceLine`), and a peak callout (`addAnnotation`). Passing `""` as the color argument auto-picks the next design-system palette color.

<p align="center">
  <img src="./assets/chart_line_dark.webp#gh-dark-mode-only" width="680" alt="Dual-axis smooth area combo" />
  <img src="./assets/chart_line_light.webp#gh-light-mode-only" width="680" alt="Dual-axis smooth area combo" />
</p>

```up
import { figure, saveSvg, show, themeDark } from up.plot

func main() {
    xs = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]
    actual = [42.0, 49.0, 54.0, 63.0, 76.0, 82.0, 91.0, 98.0]
    ema = [42.0, 44.8, 48.5, 54.3, 62.9, 70.6, 78.7, 86.4]
    rate = [2.1, 2.4, 2.6, 3.0, 3.4, 3.6, 3.9, 4.3]

    fig = figure()
        .setTitle("Monthly Throughput and Conversion")
        .setXLabel("Month")
        .setYLabel("Jobs (k)")
        .setRightYLabel("Rate (%)")
        .setTheme(themeDark())
        .setSmooth(true)                         # smooth cubic Bezier curves
        .setPoints(true)                         # haloed dots on every point
        .addArea("Actual", xs, actual, "")
        .addDashedLine("EMA", xs, ema, "")
        .addRightLine("Rate", xs, rate, "")      # uses right Y axis
        .addReferenceLine(80.0, "Target 80k", "")
        .addAnnotation(8.0, 98.0, "98k peak")

    saveSvg("combo.svg", fig)
    print(show(fig))
}
```

---

## 2. Grouped, Stacked & Horizontal Bars

Call `addBar` multiple times with shared categories for grouped comparisons, `addStackedBar` for compositions, or `addHorizontalBar` for rankings.

<p align="center">
  <img src="./assets/chart_bar_dark.webp#gh-dark-mode-only" width="680" alt="Grouped vertical bar chart" />
  <img src="./assets/chart_bar_light.webp#gh-light-mode-only" width="680" alt="Grouped vertical bar chart" />
</p>

```up
import { figure, saveSvg, themeDark } from up.plot

func main() {
    quarters = ["Q1", "Q2", "Q3", "Q4"]
    fig = figure()
        .setTitle("Quarterly Pipeline Throughput")
        .setXLabel("Quarter")
        .setYLabel("Jobs (k)")
        .setTheme(themeDark())
        .addBar("Core", quarters, [42.0, 56.0, 68.0, 84.0], "")
        .addBar("Edge", quarters, [28.0, 39.0, 51.0, 66.0], "")
        .addBar("Batch", quarters, [19.0, 24.0, 29.0, 35.0], "")

    saveSvg("bars.svg", fig)
}
```

---

## 3. Scatter, Bubble Frontier & Diverging Heatmap

Use `addBubble(label, xs, ys, sizes, color)` to map a third numeric dimension to circle area, and `addHeatmap(rowLabels, colLabels, flatMatrix)` with `setColormap("diverging")` for correlation or confusion matrices.

| Bubble Frontier (`addBubble`) | Diverging Heatmap (`addHeatmap`) |
| :---: | :---: |
| <img src="./assets/chart_bubble_dark.webp#gh-dark-mode-only" width="400" alt="Bubble frontier" /><img src="./assets/chart_bubble_light.webp#gh-light-mode-only" width="400" alt="Bubble frontier" /> | <img src="./assets/chart_heatmap_dark.webp#gh-dark-mode-only" width="400" alt="Diverging heatmap" /><img src="./assets/chart_heatmap_light.webp#gh-light-mode-only" width="400" alt="Diverging heatmap" /> |

```up
import { figure, saveSvg, themeDark } from up.plot

func main() {
    # Bubble: (x = latency, y = quality score, sizes = model parameters)
    bubbleFig = figure()
        .setTitle("Inference Efficiency Frontier")
        .setXLabel("Latency (ms)")
        .setYLabel("Score")
        .setTheme(themeDark())
        .addBubble("Native up", [4.2, 7.8, 12.4, 18.0], [82.0, 88.5, 93.2, 96.4], [18.0, 42.0, 78.0, 124.0], "")
        .addBubble("Runtime B", [9.5, 15.2, 22.8, 31.0], [76.0, 83.0, 89.4, 93.8], [32.0, 64.0, 110.0, 160.0], "")
    saveSvg("bubble.svg", bubbleFig)

    # Heatmap: row-major flat values; contrastTextColor picks readable cell ink automatically
    labels = ["Latency", "CPU", "Memory", "Cache"]
    matrix = [1.0, 0.76, 0.42, -0.68, 0.76, 1.0, 0.54, -0.49, 0.42, 0.54, 1.0, -0.22, -0.68, -0.49, -0.22, 1.0]
    heatFig = figure()
        .setTitle("Telemetry Correlation Matrix")
        .setTheme(themeDark())
        .setColormap("diverging")
        .setCellLabels(true)
        .addHeatmap(labels, labels, matrix)
    saveSvg("heatmap.svg", heatFig)
}
```

---

## 4. Executive Conversion Funnel

`addFunnel(stages, values)` renders stage columns with top KPI totals, smooth cubic-Bezier flow ribbons, step-to-step conversion pills, and drop-off percentages. (Automatically switches to aligned horizontal bars when `len(stages) > 6`.)

<p align="center">
  <img src="./assets/chart_funnel_dark.webp#gh-dark-mode-only" width="680" alt="Executive conversion funnel" />
  <img src="./assets/chart_funnel_light.webp#gh-light-mode-only" width="680" alt="Executive conversion funnel" />
</p>

```up
import { figure, saveSvg, themeDark } from up.plot

func main() {
    fig = figure()
        .setTitle("Developer Activation Funnel")
        .setSubtitle("Stage retention, smooth conversion flow, and step-to-step drop-off")
        .setTheme(themeDark())
        .addFunnel(
            ["Landing", "CLI Install", "First Build", "Embed", "Weekly Active"],
            [12400.0, 6820.0, 4390.0, 2610.0, 1580.0]
        )

    saveSvg("funnel.svg", fig)
}
```

---

## 5. Styled Data Tables (`addTable`)

Render structured metrics tables directly as vector SVG, PNG, interactive embeds, or panels inside `Subplots`. Columns auto-size, numeric cells right-align in `Roboto Mono`, and signed `+` / `-` deltas automatically inherit semantic gain/loss colors.

<p align="center">
  <img src="./assets/chart_table_dark.webp#gh-dark-mode-only" width="680" alt="Styled data table" />
  <img src="./assets/chart_table_light.webp#gh-light-mode-only" width="680" alt="Styled data table" />
</p>

```up
import { figureSize, saveSvg, themeDark } from up.plot

func main() {
    fig = figureSize(820, 340)
        .setTitle("Regional Telemetry Summary")
        .setSubtitle("Tabular numerals and semantic QoQ deltas")
        .setTheme(themeDark())
        .addTable(
            ["Region", "Requests", "P95 Latency", "Availability", "QoQ Delta"],
            [
                ["North America", "4.82M", "11.4 ms", "99.98%", "+14.2%"],
                ["Europe",        "3.41M", "13.8 ms", "99.95%", "+9.6%"],
                ["Asia Pacific",  "5.19M", "10.2 ms", "99.99%", "+21.8%"],
                ["South America", "1.14M", "19.5 ms", "99.87%", "-2.1%"],
                ["Oceania",       "0.78M", "14.1 ms", "99.94%", "+6.4%"]
            ]
        )

    saveSvg("table.svg", fig)
}
```

---

## 6. Natural Earth 50m Robinson World Map (`addWorldMap`)

`addWorldMap(codes, values)` renders **174 Natural Earth 50m sovereign countries** on a curved Robinson projection with exact topological country borders, ocean graticule, focal peak badge, and a flat 5-step discrete legend. It accepts either **6 continent codes** (`"NA"`, `"SA"`, `"EU"`, `"AF"`, `"AS"`, `"OC"`) or **ISO 3166-1 alpha-2 country codes** (`"US"`, `"KR"`, `"JP"`, `"DE"`, `"GB"`, `"FR"`, `"BR"`, `"AU"`, etc.).

<p align="center">
  <img src="./assets/chart_world_dark.webp#gh-dark-mode-only" width="680" alt="Robinson world choropleth map" />
  <img src="./assets/chart_world_light.webp#gh-light-mode-only" width="680" alt="Robinson world choropleth map" />
</p>

```up
import { figure, saveSvg, themeDark } from up.plot

func main() {
    # Continent-level choropleth (or pass ISO-A2 country codes like ["US", "KR", "JP", "DE"])
    fig = figure()
        .setTitle("Global Edge Node Distribution")
        .setTheme(themeDark())
        .setColormap("slate")            # or "sage", "amber", "diverging", "ink"
        .addWorldMap(
            ["NA", "SA", "EU", "AF", "AS", "OC"],
            [84.0, 38.0, 76.0, 22.0, 92.0, 51.0]
        )

    saveSvg("world.svg", fig)
}
```

---

## 7. Financial Stock + Volume & Cashflow Waterfall

Use `addStock(ticker, opens, highs, lows, closes, volumes)` for a dual-pane OHLC candlestick + volume chart with a live last-close price badge, and `addWaterfall(labels, deltas)` for cumulative bridges.

| Stock OHLC + Volume (`addStock`) | Margin Waterfall (`addWaterfall`) |
| :---: | :---: |
| <img src="./assets/chart_candle_dark.webp#gh-dark-mode-only" width="400" alt="Stock OHLC and volume" /><img src="./assets/chart_candle_light.webp#gh-light-mode-only" width="400" alt="Stock OHLC and volume" /> | <img src="./assets/chart_waterfall_dark.webp#gh-dark-mode-only" width="400" alt="Margin waterfall" /><img src="./assets/chart_waterfall_light.webp#gh-light-mode-only" width="400" alt="Margin waterfall" /> |

```up
import { figure, saveSvg, themeDark } from up.plot

func main() {
    stockFig = figure()
        .setTitle("Equity OHLC and Volume")
        .setTheme(themeDark())
        .setCategories(["M01", "M02", "M03", "M04"])
        .addStock("UPX", [102.0, 106.0, 104.5, 108.0], [108.0, 109.0, 110.0, 114.5],
                         [100.5, 103.0, 103.0, 106.5], [106.0, 104.5, 108.0, 112.0],
                         [1400.0, 1120.0, 1650.0, 2100.0])
    saveSvg("stock.svg", stockFig)

    bridgeFig = figure()
        .setTitle("Quarterly Operating Margin Bridge")
        .setTheme(themeDark())
        .addWaterfall(["Q1 Base", "New ARR", "Expansion", "Infra", "Churn", "Q2 Net"],
                      [120.0, 48.0, 22.0, -19.0, -14.0, 157.0])
    saveSvg("waterfall.svg", bridgeFig)
}
```

---

## 8. Distributions, Range, Radar, Tree, Graph & Treemap

| Latency Range (`addRange`) | Polar Radar (`addRadar`) |
| :---: | :---: |
| <img src="./assets/chart_range_dark.webp#gh-dark-mode-only" width="400" alt="Latency range" /><img src="./assets/chart_range_light.webp#gh-light-mode-only" width="400" alt="Latency range" /> | <img src="./assets/chart_radar_dark.webp#gh-dark-mode-only" width="400" alt="Polar radar" /><img src="./assets/chart_radar_light.webp#gh-light-mode-only" width="400" alt="Polar radar" /> |

| Hierarchical Tree (`addTree`) | Directed Graph (`addGraph`) |
| :---: | :---: |
| <img src="./assets/chart_tree_dark.webp#gh-dark-mode-only" width="400" alt="Hierarchical tree" /><img src="./assets/chart_tree_light.webp#gh-light-mode-only" width="400" alt="Hierarchical tree" /> | <img src="./assets/chart_graph_dark.webp#gh-dark-mode-only" width="400" alt="Directed graph" /><img src="./assets/chart_graph_light.webp#gh-light-mode-only" width="400" alt="Directed graph" /> |

| Balanced Treemap (`addTreemap`) | Mirrored Violin (`addViolin`) |
| :---: | :---: |
| <img src="./assets/chart_treemap_dark.webp#gh-dark-mode-only" width="400" alt="Balanced treemap" /><img src="./assets/chart_treemap_light.webp#gh-light-mode-only" width="400" alt="Balanced treemap" /> | <img src="./assets/chart_violin_dark.webp#gh-dark-mode-only" width="400" alt="Violin distribution" /><img src="./assets/chart_violin_light.webp#gh-light-mode-only" width="400" alt="Violin distribution" /> |

```up
import { figure, saveSvg, themeDark } from up.plot

func main() {
    th = themeDark()
    vals = [1.8, 2.1, 2.4, 2.5, 2.7, 2.9, 3.1, 3.3, 3.6, 4.0, 4.4, 5.1]

    # Range (dumbbell): low & high arrays per category
    rangeFig = figure().setTheme(th).setXLabel("Latency (ms)").addRange("p10-p99", ["API", "DB", "Cache"], [4.2, 6.4, 0.8], [18.6, 26.8, 3.6], "")
    saveSvg("range.svg", rangeFig)

    # Radar: shared perimeter axes
    radarFig = figure().setTheme(th).addRadar("Native up", ["Speed", "Memory", "Startup", "Safety", "DX"], [94.0, 96.0, 98.0, 95.0, 88.0], "")
    saveSvg("radar.svg", radarFig)

    # Tree: parent index per node (-1 = root)
    treeFig = figure().setTheme(th).addTree(["up.plot", "theme", "svg", "export"], [-1, 0, 0, 0], [100.0, 20.0, 48.0, 32.0])
    saveSvg("tree.svg", treeFig)

    # Graph: normalized [0, 1] node coords + directed edge index lists
    graphFig = figure().setTheme(th).addGraph(["Ingest", "Train", "Export"], [0.1, 0.5, 0.9], [0.5, 0.5, 0.5], [0.0, 1.0], [1.0, 2.0])
    saveSvg("graph.svg", graphFig)

    # Treemap, Histogram + KDE, Gauge
    treemapFig = figure().setTheme(th).addTreemap(["Core", "SVG", "PNG", "Themes"], [44.0, 26.0, 14.0, 16.0])
    saveSvg("treemap.svg", treemapFig)

    histFig = figure().setTheme(th).setSmooth(true).addHistogram("Samples", vals, 8, true, "").addKde("KDE", vals, 48, "")
    saveSvg("hist_kde.svg", histFig)

    gaugeFig = figure().setTheme(th).addGauge("Uptime %", 99.4, 95.0, 100.0, 99.0)
    saveSvg("gauge.svg", gaugeFig)
}
```

---

## 9. Interactive `show()`, Web Embeds, `upnote` & `upterm`

| Function | What it does |
| --- | --- |
| `show(fig)` | Auto-adapts: emits `upnote` MIME JSON when `UPNOTE_SESSION=1`, `upterm` OSC 7770 when `TERM_PROGRAM=upterm`, or writes a standalone interactive HTML viewer |
| `renderEmbed(fig)` / `saveEmbed(path, fig)` | Self-contained drop-in HTML widget with hover tooltips across all 25 chart types, crosshair snapping, SVG `viewBox` zoom & drag pan, clickable legend toggles, animation replay, and SVG/2x PNG download |
| `saveHtml(path, fig)` / `saveSubplotsHtml(path, sp)` | Full responsive HTML document ready for browser sharing |
| `renderTerminal(fig, mode)` | Explicit terminal output (`"auto"`, `"upterm"`, `"kitty"`, `"braille"`) |

For theme tokens, colormaps, `CustomMark` authoring, and `Subplots` dashboards, see [docs/CUSTOMIZATION.md](./CUSTOMIZATION.md).
