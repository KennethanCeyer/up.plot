# Customizing Themes, Styling, and Authoring Custom Charts

This handbook explains how `up.plot` harmonizes with the `wrapup` v0.2.4 design system, how to customize palettes, colormaps, curves, animations, and interactive embeds, and how to build brand-new reusable chart types from scratch with `CustomMark` primitives.

---

## 1. Design-System Palettes and Colormaps

Every default theme in `up.plot` is locked to the `wrapup` v0.2.4 flat minimalist design system: pure `#000000` / `#ffffff` canvases, crisp `12px` card rounding, zero drop shadows, tabular monospace numerals (`Roboto Mono`), and perceptually balanced series accents paired with high-contrast monochrome anchors.

<p align="center">
  <img src="./assets/custom_palettes_dark.svg#gh-dark-mode-only" width="760" alt="up.plot design-system color palettes and colormaps (dark)" />
  <img src="./assets/custom_palettes_light.svg#gh-light-mode-only" width="760" alt="up.plot design-system color palettes and colormaps (light)" />
</p>

### Built-in Themes

| Theme Function | Canvas (`bg`) | Primary Ink (`fg`) | Semantic Gain / Loss | Palette Character | Best Used For |
| --- | --- | --- | --- | --- | --- |
| `themeDark()` | `#000000` | `#ffffff` | `#34d399` / `#fb7185` | Pure white anchor + cobalt, emerald, amber, violet, rose, cyan | Default dark UI, `upnote`, `upterm`, dashboards |
| `themeLight()` | `#ffffff` | `#101216` | `#059669` / `#e11d48` | Deep ink anchor + Swiss cobalt, emerald, amber, violet, rose, teal | Default light UI, web docs, print-ready reports |
| `themeMonochromeDark()` | `#000000` | `#ffffff` | `#ffffff` / `#71717a` | Pure grayscale luminance steps | Dense technical telemetry and minimalist specs |
| `themeMonochromeLight()` | `#ffffff` | `#101216` | `#101216` / `#71717a` | Pure ink-to-zinc tonal steps | Academic papers, monochrome PDF exports |
| `themeEditorialDark()` | `#09090b` | `#fafafa` | `#4ade80` / `#f87171` | Zinc dark surface + indigo, teal, amber, rose, sky | Financial journals, executive briefings |
| `themeEditorialLight()` | `#fcfcfb` | `#111317` | `#15803d` / `#dc2626` | Warm paper surface + deep indigo, teal, ochre, magenta | Editorial articles and presentation decks |

### Complete `PlotTheme` Token Mapping

Every visual attribute on a `Figure` reads from a `PlotTheme` token so custom themes stay cohesive across all 24 chart geometries:

| Field | `themeDark()` | `themeLight()` | `wrapup` CSS Token | Visual Role |
| --- | --- | --- | --- | --- |
| `bg` | `#000000` | `#ffffff` | `--bg-canvas` | Outer card background and marker halo strokes |
| `panelBg` | `#111111` | `#fafafa` | `--bg-subtle` | Callout pills, tooltips, graph node centers, interactive toolbar buttons |
| `fg` | `#ffffff` | `#101216` | `--text-primary` | Titles, primary labels, waterfall totals, active callouts |
| `muted` | `#a1a1aa` | `#52525b` | `--text-secondary` | Subtitles, axis ticks, axis captions, colorbar labels |
| `grid` | `#1f1f23` | `#ececef` | hairline grid | Dashed horizontal/vertical gridlines and radar rings |
| `axis` | `#3f3f46` | `#d4d4d8` | `--border-strong` | Baseline axes, tick marks, tree/graph connectors, crosshair |
| `border` | `#262626` | `#eaeaea` | `--border-subtle` | Outer `12px` card border, pill borders, legend dividers |
| `positive` | `#34d399` | `#059669` | semantic gain | Bullish candles, positive waterfall deltas, SLA target met |
| `negative` | `#fb7185` | `#e11d48` | semantic loss | Bearish candles, negative waterfall deltas, alert thresholds |
| `palette` | 8 hex stops | 8 hex stops | series accents | Auto-cycled via `theme.seriesColor(i)` when series `color == ""` |
| `fontFamily` | Gilroy / Pretendard | Gilroy / Pretendard | `--font-sans` | Titles, category names, axis captions |
| `monoFamily` | Roboto Mono | Roboto Mono | `--font-mono` | Numeric ticks, legends, percentages, badges |

### Calibrated Multi-Stop Colormaps

Heatmaps, funnels, treemaps, and world choropleth maps sample calibrated multi-stop ramps via `setColormap(name)`. Text placed over filled regions automatically adapts using WCAG Rec. 709 luminance (`contrastTextColor(hex)`):

| Colormap Name | Ramp Type | Dark Stops (`0.0 -> 1.0`) | Light Stops (`0.0 -> 1.0`) | Recommended Charts |
| --- | --- | --- | --- | --- |
| `"cobalt"` (default, alias `"slate"`) | Sequential | `#11131a -> #1d3b66 -> #3b82f6 -> #93c5fd` | `#f1f5fb -> #bfdbfe -> #3b82f6 -> #1d4ed8` | World maps, treemaps, funnels, volume heatmaps |
| `"diverging"` | Diverging | `#3b82f6 -> #18181b -> #fb7185` | `#1d4ed8 -> #f4f4f5 -> #e11d48` | Correlation matrices, signed deltas, anomaly maps |
| `"emerald"` (alias `"sage"`) | Sequential | `#0f1916 -> #065f46 -> #10b981 -> #6ee7b7` | `#ecfdf5 -> #a7f3d0 -> #10b981 -> #047857` | Conversion rates, uptime matrices, retention |
| `"amber"` | Sequential | `#181512 -> #78350f -> #f59e0b -> #fde68a` | `#fffbeb -> #fde68a -> #f59e0b -> #b45309` | Latency density, thermal load, alert intensity |
| `"ink"` | Monochrome | `#141416 -> #3f3f46 -> #a1a1aa -> #ffffff` | `#f4f4f5 -> #a1a1aa -> #3f3f46 -> #101216` | Monochrome publications, print heatmaps |

---

## 2. Customizing Palettes and Themes in Code

### Quick Palette Override (`themeWithPalette`)

Keep all surface, border, and typography tokens intact while swapping only the series colors:

```up
import up.plot

func main() {
    brandTheme = themeWithPalette(
        themeDark(),
        ["#ffffff", "#38bdf8", "#a78bfa", "#34d399", "#fbbf24"]
    )

    fig = figure()
        .setTitle("Brand Accent Palette")
        .setTheme(brandTheme)
        .setSmooth(true)
        .addLine("Primary", [1.0, 2.0, 3.0, 4.0], [18.0, 26.0, 31.0, 44.0], "")
        .addLine("Secondary", [1.0, 2.0, 3.0, 4.0], [12.0, 17.0, 24.0, 29.0], "")

    saveSvg("brand_palette.svg", fig)
}
```

### Custom Canvas + Ink + Palette (`themeCustom`)

Override outer background, primary foreground, and series palette in one call:

```up
import up.plot

func main() {
    paper = themeCustom(
        themeEditorialLight(),
        "warm-paper",
        "#fbfaf7",
        "#141416",
        ["#141416", "#2563eb", "#0d9488", "#d97706"]
    )

    fig = figure()
        .setTitle("Custom Editorial Canvas")
        .setTheme(paper)
        .addBar("Q1", ["Core", "Edge", "Cloud"], [42.0, 31.0, 27.0], "")

    saveSvg("warm_paper.svg", fig)
}
```

### Per-Series Explicit Color Overrides

Passing a non-empty hex string as the last argument of `addLine`, `addArea`, `addBar`, `addScatter`, `addBubble`, `addRadar`, or `addRange` overrides the automatic theme palette for just that layer:

```up
fig = figure()
    .setTheme(themeDark())
    .addArea("Throughput", xs, ys, "#60a5fa")
    .addDashedLine("Baseline", xs, base, "#71717a")
```

---

## 3. Fine-Tuning Chart Details, Curves, Reference Lines, and Animation

Every `Figure` exposes chainable styling setters:

| Setter | Default | Effect |
| --- | --- | --- |
| `setTitle(t)` / `setSubtitle(s)` | `""` | Crisp sans-serif title (`16px`) + tabular monospace subtitle (`11px`) |
| `setSmooth(true)` | `false` | Catmull-Rom cubic Bezier curve interpolation on Line and Area series |
| `setPoints(true)` | `false` | Haloed vertex marker dots along Line and Area series |
| `setAnimated(true)` | `false` | Pure-CSS `upDraw` / `upFade` entrance animations (honors `prefers-reduced-motion`) |
| `setGrid(on)` | `true` | Toggle delicate dashed horizontal/vertical hairline gridlines |
| `setLegend(on)` | `true` | Toggle clickable top-right legend chips (toggleable in interactive embeds) |
| `setCellLabels(on)` | `true` | Display WCAG auto-contrast numeric readouts inside heatmap cells |
| `setLogY(on)` | `false` | Logarithmic base-10 Y axis scaling |
| `setColormap(name)` | `"cobalt"` | Select `"cobalt"`, `"diverging"`, `"emerald"`, `"amber"`, or `"ink"` |
| `addReferenceLine(y, label, color)` | none | Horizontal dashed SLA/target threshold line with inline right-edge pill |
| `addAnnotation(x, y, text)` | none | Haloed data marker + flat monochrome pill callout badge |

### Worked Example: Smooth Dual-Axis Combo with Target Line and Callout

<p align="center">
  <img src="./assets/chart_line_dark.svg#gh-dark-mode-only" width="760" alt="Dual-axis smooth area combo chart (dark)" />
  <img src="./assets/chart_line_light.svg#gh-light-mode-only" width="760" alt="Dual-axis smooth area combo chart (light)" />
</p>

```up
import up.plot

func main() {
    xs = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0]
    actual = [42.0, 49.0, 54.0, 63.0, 76.0, 82.0, 91.0, 98.0]
    ema = [42.0, 44.8, 48.5, 54.3, 62.9, 70.6, 78.7, 86.4]
    rate = [2.1, 2.4, 2.6, 3.0, 3.4, 3.6, 3.9, 4.3]
    th = themeDark()

    fig = figure()
        .setTitle("Monthly Throughput and Conversion")
        .setSubtitle("Dual-axis smooth area, moving average, target line, and conversion rate")
        .setXLabel("Month")
        .setYLabel("Jobs (k)")
        .setRightYLabel("Rate (%)")
        .setTheme(th)
        .setSmooth(true)
        .setPoints(true)
        .setAnimated(true)
        .addArea("Actual", xs, actual, "")
        .addDashedLine("EMA", xs, ema, "")
        .addRightLine("Rate", xs, rate, "")
        .addReferenceLine(80.0, "Target 80k", th.positive)
        .addAnnotation(8.0, 98.0, "98k peak")

    saveHtml("throughput.html", fig)
    print(show(fig))
}
```

---

## 4. Interactive Views: `show()`, Web Embeds, `upnote`, and `upterm`

All charts emit interactive metadata (`class="up-mark"`, `data-series`, `data-label`, `data-value`, and native SVG `<title>`), so hover tooltips, legend filtering, vector `viewBox` pan/zoom, crosshair snapping, animation replay, and 2x PNG download work across all 24 geometries with zero external CDN dependencies.

| Export / Display API | Output Format | Interactive Features | Target Environment |
| --- | --- | --- | --- |
| `show(fig)` | Adaptive (`upnote` / `upterm` / HTML) | Auto-routes to `upnote` MIME, `upterm` OSC 7770, or standalone HTML preview | Notebooks, terminals, CLI scripts |
| `renderEmbed(fig)` / `saveEmbed(path, fig)` | Scoped HTML widget snippet | Hover tooltips, crosshair, vector zoom/pan, legend toggle, replay, SVG/PNG download | Web apps, blogs, docs, `upnote` embeds |
| `renderHtml(fig)` / `saveHtml(path, fig)` | Full standalone HTML page | Full interactive widget inside responsive `wrapup` themed canvas | Browser preview, sharing reports |
| `toUpnotePlotJson(fig)` | `application/vnd.up.plot+json` | Carries `svg`, `embedHtml`, `series`, `theme`, and `interactive: true` | `upnote` reactive notebook cells |
| `encodeUptermRichPlot(fig)` | OSC `7770` terminal sequence | Inline web-grade vector chart inside terminal pane | `upterm` |
| `renderSubplotsHtml(sp)` / `saveSubplotsHtml(path, sp)` | Standalone multi-panel HTML | Synchronized dashboard page | Executive dashboards |

```up
# Drop-in interactive embed for any website or HTML page
embedHtml = renderEmbed(fig)
saveEmbed("widget.html", fig)

# Adaptive interactive show() across upnote, upterm, or desktop browser HTML
channelOrPath = show(fig)
```

---

## 5. Authoring Your Own Custom Charts with `CustomMark`

When your domain requires a specialized visualization that is not one of the 24 built-in geometries (for example a KPI bullet chart, slopegraph, Gantt bar, custom telemetry matrix, or annotated schematic), build it directly on a `Figure` using `CustomMark` vector primitives.

### Coordinate Space Rules

- **Normalized `[0, 1]` plot space** (used by `addCustomRect`, `addCustomCircle`, `addCustomLine`, `addCustomText`):
  - `(0.0, 0.0)` is the **top-left corner** of the inner plot area (below title/subtitle).
  - `(1.0, 1.0)` is the **bottom-right corner** of the inner plot area.
  - Resizing the `Figure` via `figureSize(w, h)` scales every normalized mark automatically!
- **Raw canvas pixels** (used by `addCustomPath`):
  - Coordinates map directly into `0..width` and `0..height` for arbitrary Bezier paths, arcs, or geographic polygons.

### `CustomMark` Primitives Reference

| Method | Coordinates | Parameters | Common Uses |
| --- | --- | --- | --- |
| `addCustomRect(x, y, w, h, fill, stroke)` | Normalized `[0, 1]` | Origin `(x, y)`, size `(w, h)`, fill/stroke hex or `"none"` | Qualitative bands, progress bars, Gantt tasks, palette swatches |
| `addCustomCircle(cx, cy, r, fill, stroke)` | Normalized `[0, 1]` | Center `(cx, cy)`, pixel radius `r`, fill/stroke hex | Milestone nodes, scatter glyphs, status dots |
| `addCustomLine(x1, y1, x2, y2, stroke, width)` | Normalized `[0, 1]` | Start `(x1, y1)`, end `(x2, y2)`, hex stroke, pixel width | Target markers, slopegraph links, custom dividers |
| `addCustomPath(pathD, fill, stroke, width)` | Canvas pixels | SVG `d` command string, fill, stroke, pixel width | Custom Bezier ribbons, chords, silhouettes, icons |
| `addCustomText(x, y, text, color)` | Normalized `[0, 1]` | Anchor `(x, y)`, text caption, hex ink color | Direct metric readouts, scale ticks, inline annotations |

---

### Recipe 1: Building a Reusable KPI Bullet Chart

Wrap `CustomMark` calls inside a plain `up` function that accepts your domain values and a `PlotTheme`. Notice how every color is pulled from `th` (`th.grid`, `th.border`, `th.seriesColor(1)`, `th.positive`, `th.fg`, `th.muted`) so the custom chart adapts automatically to both Light and Dark themes:

<p align="center">
  <img src="./assets/custom_bullet_dark.svg#gh-dark-mode-only" width="760" alt="Custom KPI bullet chart recipe (dark)" />
  <img src="./assets/custom_bullet_light.svg#gh-light-mode-only" width="760" alt="Custom KPI bullet chart recipe (light)" />
</p>

```up
import up.plot

func bulletChart(title: str, subtitle: str, actual: float, target: float, maxVal: float, th: PlotTheme) -> Figure {
    aFrac = actual / maxVal
    tFrac = target / maxVal
    delta = actual - target
    return figureSize(820, 210)
        .setTitle(title)
        .setSubtitle(subtitle)
        .setTheme(th)
        # 1. Qualitative background bands (0..100% and 0..85%)
        .addCustomRect(0.0, 0.26, 1.0, 0.44, th.grid, "none")
        .addCustomRect(0.0, 0.26, 0.85, 0.44, th.border, "none")
        # 2. Primary metric bar using theme series accent
        .addCustomRect(0.0, 0.36, aFrac, 0.24, th.seriesColor(1), "none")
        # 3. Semantic target threshold line and haloed actual marker
        .addCustomLine(tFrac, 0.18, tFrac, 0.78, th.positive, 2.6)
        .addCustomCircle(aFrac, 0.48, 5.0, th.fg, th.bg)
        # 4. Direct tabular labels
        .addCustomText(0.0, 0.90, "0%", th.muted)
        .addCustomText(0.48, 0.90, "50%", th.muted)
        .addCustomText(0.84, 0.15, "Target " + formatFloat(target, 1) + "%", th.positive)
        .addCustomText(0.02, 0.15, "Actual: " + formatFloat(actual, 1) + "% (+" + formatFloat(delta, 1) + "% above SLA)", th.fg)
}

func main() {
    fig = bulletChart(
        "Custom Chart Recipe: Quarterly SLA Bullet Meter",
        "Authored in 10 lines with normalized CustomMark primitives",
        99.4,
        99.0,
        100.0,
        themeDark()
    )
    saveSvg("bullet.svg", fig)
    saveHtml("bullet.html", fig)
}
```

---

### Recipe 2: Composing a Multi-Panel Executive Dashboard (`Subplots`)

Combine any mix of built-in charts and your own custom chart functions into a synchronized `Subplots` grid:

<p align="center">
  <img src="./assets/custom_dashboard_dark.svg#gh-dark-mode-only" width="760" alt="Multi-panel Subplots executive dashboard (dark)" />
  <img src="./assets/custom_dashboard_light.svg#gh-light-mode-only" width="760" alt="Multi-panel Subplots executive dashboard (light)" />
</p>

```up
import up.plot

func buildDashboard(th: PlotTheme) -> Subplots {
    p1 = figureSize(460, 290)
        .setTitle("Throughput Trend")
        .setSubtitle("Smooth area + target")
        .setTheme(th)
        .setSmooth(true)
        .setLegend(false)
        .addArea("Jobs", [1.0, 2.0, 3.0, 4.0, 5.0, 6.0], [42.0, 51.0, 58.0, 69.0, 81.0, 94.0], "")
        .addReferenceLine(80.0, "Goal 80k", th.positive)

    p2 = figureSize(460, 290)
        .setTitle("Service Availability")
        .setSubtitle("Live SLA radial gauge")
        .setTheme(th)
        .addGauge("Uptime %", 99.4, 95.0, 100.0, 99.0)

    p3 = figureSize(460, 290)
        .setTitle("Regional Traffic")
        .setSubtitle("Cobalt choropleth")
        .setTheme(th)
        .setColormap("cobalt")
        .addWorldMap(["NA", "SA", "EU", "AF", "AS", "OC"], [86.0, 32.0, 74.0, 24.0, 92.0, 48.0])

    p4 = figureSize(460, 290)
        .setTitle("Margin Bridge")
        .setSubtitle("Quarterly waterfall")
        .setTheme(th)
        .addWaterfall(["Base", "Sales", "Cloud", "Net"], [100.0, 44.0, -21.0, 123.0])

    return subplots(2, 2, 960, 650)
        .setTitle("Executive Telemetry Dashboard (Subplots)")
        .setTheme(th)
        .addPanel(p1)
        .addPanel(p2)
        .addPanel(p3)
        .addPanel(p4)
}

func main() {
    dash = buildDashboard(themeDark())
    _ = file.writeAll("dashboard.svg", renderSubplotsSvg(dash))
    saveSubplotsHtml("dashboard.html", dash)
}
```

---

### Custom Chart Authoring Checklist

1. **Always accept `th: PlotTheme`** instead of hardcoding hex colors — your chart immediately supports `themeDark()`, `themeLight()`, `themeMonochromeDark()`, `themeEditorialLight()`, and user brand themes.
2. **Use `contrastTextColor(fillHex)`** whenever drawing text on top of a filled rectangle, tile, or polygon so labels stay WCAG-legible across Light and Dark modes.
3. **Return a standard `Figure`** — every custom chart automatically inherits `saveSvg`, `savePng`, `renderEmbed`, `saveHtml`, `toUpnotePlotJson`, `renderTerminal`, `show`, and `Subplots` composition without writing any extra exporter code.
