# up.plot API Reference

Complete API reference for `up.plot` covering 95 exported symbols across 7 modules.

## Modules

| Module | Source | Symbols | Description |
| --- | --- | ---: | --- |
| [Package Entry Point](#mod) | `src/mod.up` | 1 | Unified re-export of all up.plot themes, scales, rasterizer, charts, SVG, and exporters. |
| [Themes & Palettes](#theme) | `src/theme.up` | 12 | Dual Light/Dark colorblind-safe and monochrome themes plus RGB hex interpolation. |
| [Scales & Statistics](#scale) | `src/scale.up` | 13 | Heckbert nice ticks, histograms, Silverman Gaussian KDE, and Tukey box-plot summaries. |
| [Raster Canvas, PNG, Kitty & Braille](#raster) | `src/raster.up` | 12 | Pure-up RGBA framebuffer, native zlib PNG encoder, upterm Kitty Graphics Protocol, and Unicode Braille plots. |
| [Figure & Chart Layers](#chart) | `src/chart.up` | 43 | Chainable Figure builder supporting line, area, scatter, bar, horizontal bar, histogram, KDE, box, heatmap, pie, errorbar, and candlestick layers. |
| [Vector SVG Renderer](#svg) | `src/svg.up` | 6 | High-DPI self-contained vector SVG renderer with responsive margins, legends, and annotations. |
| [Exporters & Integration](#export) | `src/export.up` | 8 | Disk SVG/PNG/HTML exporters, upterm auto-detection, and upnote application/vnd.up.plot+json serialization. |

<a id="mod"></a>
## Package Entry Point

Unified re-export of all up.plot themes, scales, rasterizer, charts, SVG, and exporters.

### `upPlotVersion`

```up
func upPlotVersion() -> str
```

Return the current semantic version string of the up.plot package.

Returns: Package version string (for example "0.1.0").

<a id="theme"></a>
## Themes & Palettes

Dual Light/Dark colorblind-safe and monochrome themes plus RGB hex interpolation.

### `Rgba`

```up
class Rgba
```

RGBA color record with 0..255 channel values.

Fields:
- `r: int`
- `g: int`
- `b: int`
- `a: int`

### `Rgba.init`

```up
func Rgba.init(r: int, g: int, b: int, a: int) -> Rgba
```

Create an RGBA color.

Parameters:
- `r`: Red channel (0..255).
- `g`: Green channel (0..255).
- `b`: Blue channel (0..255).
- `a`: Alpha channel (0..255).

### `plotHexNibble`

```up
func plotHexNibble(b: int) -> int
```

Convert a single ASCII hex digit byte into its 0..15 integer value.

Parameters:
- `b`: ASCII byte code.

Returns: Integer value in [0, 15].

### `hexToRgba`

```up
func hexToRgba(hex: str) -> Rgba
```

Parse a "#RRGGBB" hex string into an opaque Rgba color.

Parameters:
- `hex`: Hex color string such as "#ffffff" or "#2563eb".

Returns: Parsed Rgba color.

### `lerpHexColor`

```up
func lerpHexColor(c0: str, c1: str, t: float) -> str
```

Linearly interpolate between two RGB colors at t in [0, 1] and return a "#RRGGBB" hex string.

Parameters:
- `c0`: Start hex color.
- `c1`: End hex color.
- `t`: Interpolation fraction clamped to [0, 1].

Returns: Interpolated "#RRGGBB" string.

### `PlotTheme`

```up
class PlotTheme
```

Visual theme specification controlling background, typography, axes, gridlines, and series palette.

Fields:
- `name: str`
- `bg: str`
- `panelBg: str`
- `fg: str`
- `muted: str`
- `grid: str`
- `axis: str`
- `border: str`
- `palette: List<str>`
- `fontFamily: str`
- `monoFamily: str`

### `PlotTheme.init`

```up
func PlotTheme.init(name: str, bg: str, panelBg: str, fg: str, muted: str, grid: str, axis: str, border: str, palette: List<str>, fontFamily: str, monoFamily: str) -> PlotTheme
```

Initialize a PlotTheme.

Parameters:
- `name`: Theme identifier ("dark", "light", "mono-dark", "mono-light").
- `bg`: Outer canvas background hex color.
- `panelBg`: Inner plot area background hex color.
- `fg`: Primary title and label foreground hex color.
- `muted`: Secondary tick and subtitle foreground hex color.
- `grid`: Gridline stroke hex color.
- `axis`: Axis line stroke hex color.
- `border`: Frame border hex color.
- `palette`: Ordered list of series stroke/fill hex colors.
- `fontFamily`: Primary sans-serif font stack.
- `monoFamily`: Monospace font stack for numeric ticks and legends.

### `PlotTheme.seriesColor`

```up
func PlotTheme.seriesColor(i: int) -> str
```

Pick the series color at index i (wraps cleanly around the palette).

Parameters:
- `i`: Zero-based series index.

Returns: Hex color string.

### `themeDark`

```up
func themeDark() -> PlotTheme
```

Return the default dark theme with Okabe-Ito colorblind-safe accents on crisp obsidian canvas.

Returns: Dark PlotTheme.

### `themeLight`

```up
func themeLight() -> PlotTheme
```

Return the default light theme with high-contrast colorblind-safe accents on pure white canvas.

Returns: Light PlotTheme.

### `themeMonochromeDark`

```up
func themeMonochromeDark() -> PlotTheme
```

Return a flat monochrome dark theme aligned with the uplang.dev design system.

Returns: Monochrome dark PlotTheme.

### `themeMonochromeLight`

```up
func themeMonochromeLight() -> PlotTheme
```

Return a flat monochrome light theme aligned with the uplang.dev design system.

Returns: Monochrome light PlotTheme.

<a id="scale"></a>
## Scales & Statistics

Heckbert nice ticks, histograms, Silverman Gaussian KDE, and Tukey box-plot summaries.

### `AxisTicks`

```up
class AxisTicks
```

Nice axis tick bounds and tick mark locations.

Fields:
- `minVal: float`
- `maxVal: float`
- `step: float`
- `ticks: List<float>`

### `AxisTicks.init`

```up
func AxisTicks.init(minVal: float, maxVal: float, step: float, ticks: List<float>) -> AxisTicks
```

Construct an AxisTicks result.

Parameters:
- `minVal`: Lower axis bound.
- `maxVal`: Upper axis bound.
- `step`: Step between consecutive ticks.
- `ticks`: Ordered tick positions.

### `HistogramBins`

```up
class HistogramBins
```

Histogram bin edges and frequencies.

Fields:
- `edges: List<float>`
- `centers: List<float>`
- `counts: List<float>`

### `HistogramBins.init`

```up
func HistogramBins.init(edges: List<float>, centers: List<float>, counts: List<float>) -> HistogramBins
```

Construct a HistogramBins container.

Parameters:
- `edges`: Bin boundary coordinates (length = bins + 1).
- `centers`: Bin center coordinates (length = bins).
- `counts`: Bin counts or densities (length = bins).

### `BoxSummary`

```up
class BoxSummary
```

5 number summary (min, Q1, median, Q3, max) plus whiskers for a box plot.

Fields:
- `label: str`
- `whiskerLo: float`
- `q1: float`
- `median: float`
- `q3: float`
- `whiskerHi: float`
- `outliers: List<float>`

### `BoxSummary.init`

```up
func BoxSummary.init(label: str, whiskerLo: float, q1: float, median: float, q3: float, whiskerHi: float, outliers: List<float>) -> BoxSummary
```

Create a BoxSummary record.

Parameters:
- `label`: Category label for this box.
- `whiskerLo`: Lower whisker bound.
- `q1`: First quartile (25th percentile).
- `median`: Median (50th percentile).
- `q3`: Third quartile (75th percentile).
- `whiskerHi`: Upper whisker bound.
- `outliers`: Outlier points beyond 1.5 * IQR.

### `plotFormatTick`

```up
func plotFormatTick(v: float) -> str
```

Format a numeric axis tick cleanly without trailing decimal zeros.

Parameters:
- `v`: Numeric tick value.

Returns: Compact tick string.

### `plotNiceNum`

```up
func plotNiceNum(span: float, roundNearest: bool) -> float
```

Round a positive number to a human-friendly 1-2-5 nice step value (Heckbert algorithm).

Parameters:
- `span`: Positive span or step estimate.
- `roundNearest`: Round to nearest nice number when true, ceiling when false.

Returns: Nice step value.

### `computeNiceTicks`

```up
func computeNiceTicks(lo: float, hi: float, maxTicks: int) -> AxisTicks
```

Compute publication-quality axis bounds and evenly spaced nice ticks for [lo, hi].

Parameters:
- `lo`: Minimum data value.
- `hi`: Maximum data value.
- `maxTicks`: Desired maximum tick count (>= 2).

Returns: AxisTicks record.

### `plotSortFloats`

```up
func plotSortFloats(vals: List<float>) -> List<float>
```

Sort a float64 list ascending (returns a sorted copy).

Parameters:
- `vals`: Input float64 list.

Returns: Sorted ascending copy.

### `computeHistogram`

```up
func computeHistogram(vals: List<float>, bins: int, density: bool) -> HistogramBins
```

Compute an equal-width histogram over raw float64 samples.

Parameters:
- `vals`: Input numeric observations.
- `bins`: Number of bins (>= 1).
- `density`: Normalize to probability density when true, raw counts when false.

Returns: HistogramBins record.

### `computeKde`

```up
func computeKde(vals: List<float>, points: int) -> List<List<float>>
```

Evaluate a Gaussian kernel density estimate (Silverman bandwidth) on a grid of points.

Parameters:
- `vals`: Input numeric observations.
- `points`: Number of evaluation grid points (>= 8).

Returns: Pair of lists: [xs, ys] returned as a 2-element list.

### `computeBoxStats`

```up
func computeBoxStats(label: str, vals: List<float>) -> BoxSummary
```

Compute Tukey box-plot statistics (quartiles, 1.5*IQR whiskers, and outliers).

Parameters:
- `label`: Category label for the distribution.
- `vals`: Raw numeric observations.

Returns: BoxSummary record.

<a id="raster"></a>
## Raster Canvas, PNG, Kitty & Braille

Pure-up RGBA framebuffer, native zlib PNG encoder, upterm Kitty Graphics Protocol, and Unicode Braille plots.

### `plotBase64Encode`

```up
func plotBase64Encode(data: Bytes) -> str
```

Encode arbitrary Bytes into standard RFC 4648 Base64 text (used by Kitty Graphics Protocol).

Parameters:
- `data`: Raw binary payload.

Returns: Base64-encoded ASCII string.

### `RasterCanvas`

```up
class RasterCanvas
```

Pure-up RGBA8 framebuffer for native PNG export and inline terminal plotting.

Fields:
- `width: int`
- `height: int`
- `pixels: Bytes`

### `RasterCanvas.init`

```up
func RasterCanvas.init(width: int, height: int, bg: Rgba) -> RasterCanvas
```

Allocate a solid-color RGBA framebuffer.

Parameters:
- `width`: Canvas width in pixels.
- `height`: Canvas height in pixels.
- `bg`: Background RGBA color.

### `RasterCanvas.setPixel`

```up
func RasterCanvas.setPixel(x: int, y: int, col: Rgba) -> nil
```

Alpha-blend a single pixel at (x, y) if inside canvas bounds.

Parameters:
- `x`: Horizontal pixel coordinate.
- `y`: Vertical pixel coordinate.
- `col`: RGBA color to blend.

### `RasterCanvas.fillRect`

```up
func RasterCanvas.fillRect(x: int, y: int, w: int, h: int, col: Rgba) -> nil
```

Draw an axis-aligned filled rectangle.

Parameters:
- `x`: Left edge pixel coordinate.
- `y`: Top edge pixel coordinate.
- `w`: Rectangle width in pixels.
- `h`: Rectangle height in pixels.
- `col`: Fill RGBA color.

### `RasterCanvas.strokeRect`

```up
func RasterCanvas.strokeRect(x: int, y: int, w: int, h: int, col: Rgba) -> nil
```

Draw a 1px outline rectangle.

Parameters:
- `x`: Left edge.
- `y`: Top edge.
- `w`: Width.
- `h`: Height.
- `col`: Stroke color.

### `RasterCanvas.fillCircle`

```up
func RasterCanvas.fillCircle(cx: int, cy: int, r: int, col: Rgba) -> nil
```

Draw a filled disk centered at (cx, cy) with radius r.

Parameters:
- `cx`: Center X pixel.
- `cy`: Center Y pixel.
- `r`: Radius in pixels.
- `col`: Fill color.

### `RasterCanvas.drawLine`

```up
func RasterCanvas.drawLine(x0: int, y0: int, x1: int, y1: int, thickness: int, col: Rgba) -> nil
```

Draw a thick Bresenham line segment from (x0, y0) to (x1, y1).

Parameters:
- `x0`: Start X pixel.
- `y0`: Start Y pixel.
- `x1`: End X pixel.
- `y1`: End Y pixel.
- `thickness`: Stroke thickness in pixels (>= 1).
- `col`: Stroke RGBA color.

### `pngPushChunk`

```up
func pngPushChunk(out: List<int>, chunkType: str, payload: Bytes) -> nil
```

Append a length-prefixed PNG chunk (length + 4-byte type + payload + CRC32) into a byte list.

Parameters:
- `out`: Output byte accumulator.
- `chunkType`: 4-character PNG chunk name (for example "IHDR", "IDAT", "IEND").
- `payload`: Chunk data bytes.

### `pngEncodeCanvas`

```up
func pngEncodeCanvas(canvas: RasterCanvas) -> Bytes
```

Encode a RasterCanvas into a valid RFC 2083 RGBA PNG image using native zlib compression.

Parameters:
- `canvas`: RasterCanvas framebuffer.

Returns: Complete PNG file bytes.

### `encodeKittyGraphics`

```up
func encodeKittyGraphics(pngBytes: Bytes) -> str
```

Wrap encoded PNG bytes into a Kitty Graphics Protocol escape sequence for inline upterm display.

Parameters:
- `pngBytes`: Valid PNG binary payload.

Returns: ANSI Kitty Graphics escape sequence string.

### `renderBraillePlot`

```up
func renderBraillePlot(xs: List<float>, ys: List<float>, cols: int, rows: int) -> str
```

Render a compact Unicode Braille plot (2x4 dots per character cell) for universal terminal output.

Parameters:
- `xs`: X coordinates.
- `ys`: Y coordinates.
- `cols`: Terminal width in character columns.
- `rows`: Terminal height in character rows.

Returns: Multi-line Unicode Braille chart string.

<a id="chart"></a>
## Figure & Chart Layers

Chainable Figure builder supporting line, area, scatter, bar, horizontal bar, histogram, KDE, box, heatmap, pie, errorbar, and candlestick layers.

### `KIND_LINE`

```up
const KIND_LINE: int = 0
```

Chart geometry kind: polyline.

### `KIND_AREA`

```up
const KIND_AREA: int = 1
```

Chart geometry kind: filled area under a line.

### `KIND_SCATTER`

```up
const KIND_SCATTER: int = 2
```

Chart geometry kind: scatter markers.

### `KIND_BAR`

```up
const KIND_BAR: int = 3
```

Chart geometry kind: vertical bars.

### `KIND_HBAR`

```up
const KIND_HBAR: int = 4
```

Chart geometry kind: horizontal bars.

### `KIND_HIST`

```up
const KIND_HIST: int = 5
```

Chart geometry kind: histogram bars.

### `KIND_BOX`

```up
const KIND_BOX: int = 6
```

Chart geometry kind: Tukey box plot.

### `KIND_HEATMAP`

```up
const KIND_HEATMAP: int = 7
```

Chart geometry kind: 2D matrix heatmap.

### `KIND_PIE`

```up
const KIND_PIE: int = 8
```

Chart geometry kind: pie or donut chart.

### `KIND_CANDLE`

```up
const KIND_CANDLE: int = 9
```

Chart geometry kind: financial OHLC candlestick.

### `KIND_ERRORBAR`

```up
const KIND_ERRORBAR: int = 10
```

Chart geometry kind: line/scatter with vertical error bars.

### `PlotAnnotation`

```up
class PlotAnnotation
```

Callout annotation placed at a data-space coordinate.

Fields:
- `x: float`
- `y: float`
- `text: str`

### `PlotAnnotation.init`

```up
func PlotAnnotation.init(x: float, y: float, text: str) -> PlotAnnotation
```

Create a text annotation anchored at (x, y).

Parameters:
- `x`: Data-space X coordinate.
- `y`: Data-space Y coordinate.
- `text`: Annotation label text.

### `PlotSeries`

```up
class PlotSeries
```

Individual plotted data layer attached to a Figure.

Fields:
- `kind: int`
- `label: str`
- `xs: List<float>`
- `ys: List<float>`
- `extraA: List<float>`
- `extraB: List<float>`
- `extraC: List<float>`
- `categories: List<str>`
- `rows: int`
- `cols: int`
- `color: str`
- `strokeWidth: float`
- `radius: float`
- `opacity: float`
- `dashed: bool`

### `PlotSeries.init`

```up
func PlotSeries.init(kind: int, label: str, xs: List<float>, ys: List<float>, color: str) -> PlotSeries
```

Construct a PlotSeries layer.

Parameters:
- `kind`: Geometry tag (KIND_LINE .. KIND_ERRORBAR).
- `label`: Legend label.
- `xs`: X coordinates (or bin centers).
- `ys`: Y values (or flattened matrix values).
- `color`: Hex stroke/fill color (empty string selects next theme palette color).

### `Figure`

```up
class Figure
```

Top-level visualization Figure supporting multiple chart layers, themes, legends, and exporters.

Fields:
- `width: int`
- `height: int`
- `title: str`
- `subtitle: str`
- `xLabel: str`
- `yLabel: str`
- `theme: PlotTheme`
- `showGrid: bool`
- `showLegend: bool`
- `logY: bool`
- `donutRatio: float`
- `categories: List<str>`
- `yCategories: List<str>`
- `series: List<PlotSeries>`
- `boxes: List<BoxSummary>`
- `annotations: List<PlotAnnotation>`

### `Figure.init`

```up
func Figure.init(width: int, height: int) -> Figure
```

Create a new Figure with explicit dimensions and default dark theme.

Parameters:
- `width`: Output width in pixels (for example 820).
- `height`: Output height in pixels (for example 460).

### `Figure.setTitle`

```up
func Figure.setTitle(t: str) -> Figure
```

Set the primary chart title.

Parameters:
- `t`: Title text.

Returns: This Figure for chaining.

### `Figure.setSubtitle`

```up
func Figure.setSubtitle(s: str) -> Figure
```

Set the secondary subtitle line below the title.

Parameters:
- `s`: Subtitle text.

Returns: This Figure for chaining.

### `Figure.setXLabel`

```up
func Figure.setXLabel(lbl: str) -> Figure
```

Set the X axis label.

Parameters:
- `lbl`: X axis caption.

Returns: This Figure for chaining.

### `Figure.setYLabel`

```up
func Figure.setYLabel(lbl: str) -> Figure
```

Set the Y axis label.

Parameters:
- `lbl`: Y axis caption.

Returns: This Figure for chaining.

### `Figure.setTheme`

```up
func Figure.setTheme(th: PlotTheme) -> Figure
```

Apply a PlotTheme (for example themeDark() or themeLight()).

Parameters:
- `th`: Theme configuration.

Returns: This Figure for chaining.

### `Figure.setGrid`

```up
func Figure.setGrid(on: bool) -> Figure
```

Toggle background gridlines.

Parameters:
- `on`: Show gridlines when true.

Returns: This Figure for chaining.

### `Figure.setLegend`

```up
func Figure.setLegend(on: bool) -> Figure
```

Toggle the legend strip.

Parameters:
- `on`: Show legend when true.

Returns: This Figure for chaining.

### `Figure.setLogY`

```up
func Figure.setLogY(on: bool) -> Figure
```

Enable or disable logarithmic base-10 scaling on the Y axis.

Parameters:
- `on`: Use log10 Y scale when true.

Returns: This Figure for chaining.

### `Figure.setCategories`

```up
func Figure.setCategories(cats: List<str>) -> Figure
```

Set explicit category labels for categorical bar/heatmap X axes.

Parameters:
- `cats`: Category label list.

Returns: This Figure for chaining.

### `Figure.resolveColor`

```up
func Figure.resolveColor(customColor: str) -> str
```

Resolve the next automatic palette color if customColor is empty.

Parameters:
- `customColor`: Explicit hex color or empty string.

Returns: Resolved hex color string.

### `Figure.addLine`

```up
func Figure.addLine(label: str, xs: List<float>, ys: List<float>, color: str) -> Figure
```

Add a polyline series to the Figure.

Parameters:
- `label`: Legend name.
- `xs`: X coordinates.
- `ys`: Y coordinates.
- `color`: Optional hex color (empty for theme palette).

Returns: This Figure for chaining.

### `Figure.addDashedLine`

```up
func Figure.addDashedLine(label: str, xs: List<float>, ys: List<float>, color: str) -> Figure
```

Add a dashed polyline series (useful for baselines or moving averages).

Parameters:
- `label`: Legend name.
- `xs`: X coordinates.
- `ys`: Y coordinates.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addArea`

```up
func Figure.addArea(label: str, xs: List<float>, ys: List<float>, color: str) -> Figure
```

Add a filled area series under a curve.

Parameters:
- `label`: Legend name.
- `xs`: X coordinates.
- `ys`: Y coordinates.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addScatter`

```up
func Figure.addScatter(label: str, xs: List<float>, ys: List<float>, color: str) -> Figure
```

Add a scatter plot layer.

Parameters:
- `label`: Legend name.
- `xs`: X coordinates.
- `ys`: Y coordinates.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addBar`

```up
func Figure.addBar(label: str, cats: List<str>, vals: List<float>, color: str) -> Figure
```

Add a vertical bar series over named categories.

Parameters:
- `label`: Legend name.
- `cats`: Category names along the X axis.
- `vals`: Bar heights.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addHorizontalBar`

```up
func Figure.addHorizontalBar(label: str, cats: List<str>, vals: List<float>, color: str) -> Figure
```

Add a horizontal bar series (ideal for latency benchmarks and rankings).

Parameters:
- `label`: Legend name.
- `cats`: Category names along the Y axis.
- `vals`: Bar lengths.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addHistogram`

```up
func Figure.addHistogram(label: str, vals: List<float>, bins: int, density: bool, color: str) -> Figure
```

Bin raw observations into a histogram and add it to the Figure.

Parameters:
- `label`: Legend name.
- `vals`: Raw sample values.
- `bins`: Number of equal-width bins.
- `density`: Normalize to density when true, counts when false.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addKde`

```up
func Figure.addKde(label: str, vals: List<float>, points: int, color: str) -> Figure
```

Compute and add a smooth Gaussian KDE density curve over raw observations.

Parameters:
- `label`: Legend name.
- `vals`: Raw sample values.
- `points`: Evaluation resolution (for example 64).
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addBox`

```up
func Figure.addBox(label: str, vals: List<float>) -> Figure
```

Add a Tukey box-plot distribution group.

Parameters:
- `label`: Group category name.
- `vals`: Numeric observations for this group.

Returns: This Figure for chaining.

### `Figure.addHeatmap`

```up
func Figure.addHeatmap(rowLabels: List<str>, colLabels: List<str>, values: List<float>) -> Figure
```

Add a 2D heatmap matrix (for example correlation or confusion matrices).

Parameters:
- `rowLabels`: Labels along the Y axis.
- `colLabels`: Labels along the X axis.
- `values`: Row-major flattened matrix values (length = len(rowLabels) * len(colLabels)).

Returns: This Figure for chaining.

### `Figure.addPie`

```up
func Figure.addPie(labels: List<str>, values: List<float>, donutRatio: float) -> Figure
```

Add a pie or donut chart layer.

Parameters:
- `labels`: Slice labels.
- `values`: Non-negative slice values.
- `donutRatio`: Inner cutout radius fraction (0.0 for pie, 0.55 for donut).

Returns: This Figure for chaining.

### `Figure.addErrorBar`

```up
func Figure.addErrorBar(label: str, xs: List<float>, ys: List<float>, errs: List<float>, color: str) -> Figure
```

Add a line series with symmetric vertical error bars.

Parameters:
- `label`: Legend name.
- `xs`: X coordinates.
- `ys`: Mean Y values.
- `errs`: Symmetric +/- error magnitudes.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addCandlestick`

```up
func Figure.addCandlestick(label: str, opens: List<float>, highs: List<float>, lows: List<float>, closes: List<float>) -> Figure
```

Add an OHLC financial candlestick series.

Parameters:
- `label`: Legend name.
- `opens`: Opening prices.
- `highs`: High prices.
- `lows`: Low prices.
- `closes`: Closing prices.

Returns: This Figure for chaining.

### `Figure.addAnnotation`

```up
func Figure.addAnnotation(x: float, y: float, text: str) -> Figure
```

Attach a text annotation callout at data coordinates (x, y).

Parameters:
- `x`: Data-space X coordinate.
- `y`: Data-space Y coordinate.
- `text`: Annotation string.

Returns: This Figure for chaining.

### `figure`

```up
func figure() -> Figure
```

Create a new Figure with standard 820x460 dimensions.

Returns: Fresh Figure instance.

### `figureSize`

```up
func figureSize(width: int, height: int) -> Figure
```

Create a new Figure with custom pixel dimensions.

Parameters:
- `width`: Width in pixels.
- `height`: Height in pixels.

Returns: Fresh Figure instance.

<a id="svg"></a>
## Vector SVG Renderer

High-DPI self-contained vector SVG renderer with responsive margins, legends, and annotations.

### `svgEscape`

```up
func svgEscape(s: str) -> str
```

Escape XML special characters for safe SVG text nodes and attributes.

Parameters:
- `s`: Raw text string.

Returns: XML-escaped string.

### `svgNum`

```up
func svgNum(v: float) -> str
```

Format a coordinate float with 1 decimal place for compact SVG paths.

Parameters:
- `v`: Pixel coordinate.

Returns: Formatted coordinate string.

### `renderSvgHeatmap`

```up
func renderSvgHeatmap(fig: Figure, sb: StrBuf) -> nil
```

Render a heatmap Figure to SVG.

Parameters:
- `fig`: Figure containing a KIND_HEATMAP series.
- `sb`: Output string buffer.

### `renderSvgPie`

```up
func renderSvgPie(fig: Figure, sb: StrBuf) -> nil
```

Render a pie or donut Figure to SVG.

Parameters:
- `fig`: Figure containing a KIND_PIE series.
- `sb`: Output string buffer.

### `renderSvgHBar`

```up
func renderSvgHBar(fig: Figure, sb: StrBuf) -> nil
```

Render a horizontal bar chart Figure to SVG.

Parameters:
- `fig`: Figure containing KIND_HBAR series.
- `sb`: Output string buffer.

### `renderSvg`

```up
func renderSvg(fig: Figure) -> str
```

Render any Figure into a standalone, self-contained vector SVG string.

Parameters:
- `fig`: Configured Figure instance.

Returns: Complete SVG XML markup.

<a id="export"></a>
## Exporters & Integration

Disk SVG/PNG/HTML exporters, upterm auto-detection, and upnote application/vnd.up.plot+json serialization.

### `renderPng`

```up
func renderPng(fig: Figure) -> Bytes
```

Rasterize a Cartesian Figure onto an RGBA RasterCanvas and encode it as a pure-up PNG.

Parameters:
- `fig`: Configured Figure instance.

Returns: Valid PNG image bytes.

### `saveSvg`

```up
func saveSvg(path: str, fig: Figure) -> nil
```

Save a Figure as a vector SVG file.

Parameters:
- `path`: Output .svg path.
- `fig`: Figure to export.

### `savePng`

```up
func savePng(path: str, fig: Figure) -> nil
```

Save a Figure as a raster PNG file using the built-in pure-up PNG encoder.

Parameters:
- `path`: Output .png path.
- `fig`: Figure to export.

### `renderHtml`

```up
func renderHtml(fig: Figure) -> str
```

Render a Figure as a standalone interactive HTML page with responsive SVG and metadata header.

Parameters:
- `fig`: Figure to export.

Returns: Standalone HTML document string.

### `saveHtml`

```up
func saveHtml(path: str, fig: Figure) -> nil
```

Save a Figure as a standalone HTML file.

Parameters:
- `path`: Output .html path.
- `fig`: Figure to export.

### `renderTerminal`

```up
func renderTerminal(fig: Figure, mode: str) -> str
```

Render a Figure for inline terminal display: Kitty Graphics Protocol for upterm/Kitty, or Unicode Braille fallback.

Parameters:
- `fig`: Figure to render.
- `mode`: Terminal mode: "auto", "kitty" (upterm inline PNG), or "braille" (universal Unicode).

Returns: Terminal-ready string (escape sequence or Braille art).

### `plotJsonEscape`

```up
func plotJsonEscape(s: str) -> str
```

Escape a string for JSON embedding.

Parameters:
- `s`: Raw text.

Returns: JSON-escaped inner string.

### `toUpnotePlotJson`

```up
func toUpnotePlotJson(fig: Figure) -> str
```

Serialize a Figure into the rich MIME envelope consumed by upnote and upterm notebooks.

Parameters:
- `fig`: Figure instance.

Returns: JSON string representing an application/vnd.up.plot+json payload with embedded SVG.
