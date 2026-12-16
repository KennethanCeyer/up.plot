# User Guide

This guide walks through creating publication-ready charts in `up.plot`, switching between Light and Dark themes, combining multiple geometries, and displaying interactive figures in a browser, `upnote`, or `upterm`.

## Choosing a Chart Geometry

`up.plot` supports 22 built-in chart geometries organized into 5 families:

| Family | Methods | Best Used For |
| --- | --- | --- |
| Trends and Comparisons | `addLine`, `addDashedLine`, `addArea`, `addBar`, `addStackedBar`, `addHorizontalBar`, `addRightLine` | Time series, moving averages, dual-axis combos, category rankings |
| Distributions | `addHistogram`, `addKde`, `addBox`, `addViolin`, `addErrorBar` | Latency tails, density curves, quartile spreads, confidence intervals |
| Relationships | `addScatter`, `addBubble`, `addHeatmap`, `addGraph` | Correlation matrices, 3 variable bubbles, DAG and network topologies |
| Financial and Part-to-Whole | `addCandlestick`, `addStock`, `addWaterfall`, `addPie`, `addFunnel`, `addTreemap` | OHLC price + volume, cashflow bridges, conversion stages, hierarchical share |
| Specialized and Spatial | `addRange`, `addRadar`, `addWorldMap` | Min-max dumbbell ranges, multi-axis scorecards, regional choropleths |

## Dual-Axis Combo Charts and Animation

Overlay bar or area metrics on the primary left Y axis with a rate or ratio line on the secondary right Y axis, and enable pure-CSS entrance animations with `setAnimated(true)`:

```up
import up.plot

func main() {
    xs = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    jobs = [42.0, 48.0, 55.0, 61.0, 74.0, 88.0]
    rate = [2.1, 2.4, 2.7, 3.1, 3.5, 3.9]

    fig = figure()
        .setTitle("Throughput and Conversion")
        .setXLabel("Month")
        .setYLabel("Jobs (k)")
        .setRightYLabel("Conversion (%)")
        .setTheme(themeDark())
        .setAnimated(true)
        .addArea("Jobs", xs, jobs, "")
        .addRightLine("Conversion", xs, rate, "")

    saveSvg("combo.svg", fig)
    saveHtml("combo.html", fig)
}
```

## Multi-Panel Subplots

Combine independent `Figure` objects into a single synchronized dashboard using `subplots(rows, cols, width, height)`:

```up
import up.plot

func main() {
    left = figureSize(440, 320)
        .setTitle("Latency Trend")
        .addLine("p95", [1.0, 2.0, 3.0, 4.0], [18.0, 15.0, 13.0, 11.5], "")

    right = figureSize(440, 320)
        .setTitle("Regional Share")
        .addWorldMap(["NA", "EU", "AS", "OC"], [82.0, 74.0, 91.0, 46.0])

    grid = subplots(1, 2, 920, 380)
        .setTitle("Service Telemetry")
        .setTheme(themeDark())
        .addPanel(left)
        .addPanel(right)

    print(renderSubplotsSvg(grid))
}
```

## Interactive Display with `show()`

Call `show(fig)` to adapt automatically to your runtime environment:

1. Inside `upnote` (`UPNOTE_SESSION=1`), `show(fig)` emits an `UPNOTE_MIME:application/vnd.up.plot+json` envelope containing both the SVG and structured series coordinates for hover inspection.
2. Inside `upterm` (`TERM_PROGRAM=upterm`), `show(fig)` emits an `OSC 7770` rich protocol sequence so `upterm` renders the interactive chart inline inside the terminal pane.
3. In standard shells, `show(fig)` writes a self-contained interactive HTML viewer (with hover crosshair, zoom/reset controls, and 1 click SVG download) and returns its path.
