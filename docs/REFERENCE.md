# up.plot API Reference

Complete API reference for `up.plot` covering 246 exported symbols across 9 modules.

## Modules

| Module | Source | Symbols | Description |
| --- | --- | ---: | --- |
| [Package Entry Point](#mod) | `src/mod.up` | 1 | Unified re-export of all up.plot themes, scales, rasterizer, charts, SVG, and exporters. |
| [Themes & Palettes](#theme) | `src/theme.up` | 26 | Design-system aligned Light/Dark/Monochrome/Editorial themes, WCAG contrast helpers, and calibrated multi-stop colormaps. |
| [Scales & Statistics](#scale) | `src/scale.up` | 17 | Heckbert nice ticks, histograms, Silverman Gaussian KDE, and Tukey box-plot summaries. |
| [Raster Canvas, PNG, Kitty & Braille](#raster) | `src/raster.up` | 23 | Pure-up RGBA framebuffer, native zlib PNG encoder, upterm Kitty Graphics Protocol, and Unicode Braille plots. |
| [Figure, Subplots & Chart Layers](#chart) | `src/chart.up` | 117 | Chainable Figure builder supporting 25 chart & table geometries, smooth splines, reference lines, dual axes, custom marks, animations, and multi-panel Subplots. |
| [Natural Earth 50m World Geometry](#world_data) | `src/world_data.up` | 9 | Public-domain Natural Earth 50m Robinson-projected vector polygons, ISO-A2 codes, continent mappings, and graticules for 174 countries. |
| [Advanced & Custom Renderers](#advanced) | `src/advanced.up` | 21 | Specialized vector SVG renderers for funnel, range, radar, treemap, hierarchical tree, network graph, waterfall, worldmap, stock+volume, radial gauge, and CustomMark primitives. |
| [Vector SVG Renderer](#svg) | `src/svg.up` | 17 | Publication-grade self-contained vector SVG renderer with smooth Beziers, vertical gradients, hover metadata, legends, and pill annotations. |
| [Exporters & Interactive Embeds](#export) | `src/export.up` | 15 | Disk SVG/PNG/HTML/Embed exporters, vector pan/zoom interactive embeds, show(), upterm OSC 7770, and upnote application/vnd.up.plot+json serialization. |

<a id="mod"></a>
## Package Entry Point

Unified re-export of all up.plot themes, scales, rasterizer, charts, SVG, and exporters.

### `upPlotVersion`

```up
func upPlotVersion() -> str
```

Return the current semantic version string of the up.plot package.

Returns: Package version string (for example "0.2.0").

<a id="theme"></a>
## Themes & Palettes

Design-system aligned Light/Dark/Monochrome/Editorial themes, WCAG contrast helpers, and calibrated multi-stop colormaps.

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
- `hex`: Hex color string such as "#ffffff" or "#101216".

Returns: Parsed Rgba color.

### `hexLuminance`

```up
func hexLuminance(hex: str) -> float
```

Compute perceived luminance in [0, 1] for a "#RRGGBB" hex color using Rec. 709 weights.

Parameters:
- `hex`: Hex color string.

Returns: Perceived luminance in [0.0, 1.0].

### `contrastTextColor`

```up
func contrastTextColor(bgHex: str) -> str
```

Pick a high-contrast foreground color ("#ffffff" or "#101216") for text placed over a filled hex color.

Parameters:
- `bgHex`: Background fill hex color.

Returns: Readable ink hex color ("#101216" on light fills, "#ffffff" on dark fills).

### `plotHexDigitByte`

```up
func plotHexDigitByte(n: int) -> int
```

Convert a 0..15 nibble into its lowercase ASCII hex byte ('0'..'9', 'a'..'f').

Parameters:
- `n`: Integer in [0, 15].

Returns: ASCII byte value.

### `rgbToHex`

```up
func rgbToHex(r: int, g: int, b: int) -> str
```

Format RGB channel integers (0..255) into a lowercase "#rrggbb" hex string without slice allocations.

Parameters:
- `r`: Red channel (0..255).
- `g`: Green channel (0..255).
- `b`: Blue channel (0..255).

Returns: 7-character "#rrggbb" hex color string.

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

### `sampleColorRamp`

```up
func sampleColorRamp(stops: List<str>, t: float) -> str
```

Sample a multi-stop color ramp cleanly at normalized position t in [0, 1].

Parameters:
- `stops`: Ordered list of at least 2 hex stop colors.
- `t`: Normalized scalar in [0, 1].

Returns: Interpolated hex color string.

### `colormapStops`

```up
func colormapStops(mapName: str, isDark: bool) -> List<str>
```

Return the ordered hex stop list for a named calibrated colormap.

Parameters:
- `mapName`: Colormap name ("slate", "cobalt", "ink", "sage", "emerald", "amber", or "diverging").
- `isDark`: True when targeting a dark canvas.

Returns: Ordered hex stop color list.

### `colormapLut`

```up
func colormapLut(mapName: str, isDark: bool) -> List<str>
```

Build a pre-interpolated 256-entry hex color lookup table for O(1) heatmap and choropleth color lookups.

Parameters:
- `mapName`: Colormap name ("slate", "cobalt", "ink", "sage", "emerald", "amber", or "diverging").
- `isDark`: True when targeting a dark canvas.

Returns: 256-element list of "#rrggbb" hex strings indexed by 0..255.

### `colormapColor`

```up
func colormapColor(mapName: str, t: float, isDark: bool) -> str
```

Sample a calibrated, restrained editorial sequential or diverging colormap at t in [0, 1].

Parameters:
- `mapName`: Colormap name: "slate" (or "cobalt"), "ink", "sage" (or "emerald"), "amber", or "diverging".
- `t`: Normalized scalar in [0, 1].
- `isDark`: True when rendering on a dark canvas.

Returns: Hex color string.

### `PlotTheme`

```up
class PlotTheme
```

Visual theme specification controlling canvas, typography, axes, gridlines, semantic tones, and series palette.

Fields:
- `name: str`
- `bg: str`
- `panelBg: str`
- `fg: str`
- `muted: str`
- `grid: str`
- `axis: str`
- `border: str`
- `positive: str`
- `negative: str`
- `palette: List<str>`
- `fontFamily: str`
- `monoFamily: str`

### `PlotTheme.init`

```up
func PlotTheme.init(name: str, bg: str, panelBg: str, fg: str, muted: str, grid: str, axis: str, border: str, positive: str, negative: str, palette: List<str>, fontFamily: str, monoFamily: str) -> PlotTheme
```

Initialize a PlotTheme.

Parameters:
- `name`: Theme identifier ("dark", "light", "mono-dark", "mono-light", "editorial-dark", "editorial-light", or custom).
- `bg`: Outer canvas background hex color.
- `panelBg`: Flat subtle plot surface hex color (zero drop shadows, zero gradients).
- `fg`: Primary title and focal ink foreground hex color.
- `muted`: Secondary tick and subtitle foreground hex color.
- `grid`: Hairline gridline stroke hex color.
- `axis`: Baseline axis line stroke hex color.
- `border`: Card frame border hex color.
- `positive`: Restrained semantic positive tone (gains, bullish candles, upward deltas).
- `negative`: Restrained semantic negative tone (losses, bearish candles, downward deltas).
- `palette`: Ordered list of series stroke/fill hex colors (index 0 = focal primary ink).
- `fontFamily`: Primary sans-serif font stack.
- `monoFamily`: Monospace font stack for tabular ticks and legends.

### `PlotTheme.seriesColor`

```up
func PlotTheme.seriesColor(i: int) -> str
```

Pick the series color at index i (wraps cleanly around the palette).

Parameters:
- `i`: Zero-based series index.

Returns: Hex color string.

### `PlotTheme.isDark`

```up
func PlotTheme.isDark() -> bool
```

Check whether this theme targets a dark canvas.

Returns: True for dark themes.

### `themeDark`

```up
func themeDark() -> PlotTheme
```

Return the default dark theme locked to wrapup v0.2.4 and blog.sungmin.me flat monochrome-first aesthetics.

Returns: Dark PlotTheme with pure black canvas, soft dark plot surface, focal white ink, and calm slate/editorial tones.

### `themeLight`

```up
func themeLight() -> PlotTheme
```

Return the default light theme locked to wrapup v0.2.4 and blog.sungmin.me flat editorial aesthetics.

Returns: Light PlotTheme with pure white canvas, #f6f7f9 plot surface, #101216 focal ink, and restrained cool slate tones.

### `themeMonochromeDark`

```up
func themeMonochromeDark() -> PlotTheme
```

Return a flat monochrome dark theme using pure grayscale luminance steps.

Returns: Monochrome dark PlotTheme.

### `themeMonochromeLight`

```up
func themeMonochromeLight() -> PlotTheme
```

Return a flat monochrome light theme using pure grayscale ink steps (matching up benchmark charts).

Returns: Monochrome light PlotTheme.

### `themeEditorialDark`

```up
func themeEditorialDark() -> PlotTheme
```

Return a refined editorial dark theme inspired by financial and scientific publications.

Returns: Editorial dark PlotTheme with zinc surfaces and restrained mineral pigments.

### `themeEditorialLight`

```up
func themeEditorialLight() -> PlotTheme
```

Return a refined editorial light theme with warm paper canvas and restrained mineral pigments.

Returns: Editorial light PlotTheme.

### `themeCustom`

```up
func themeCustom(base: PlotTheme, name: str, bg: str, fg: str, palette: List<str>) -> PlotTheme
```

Construct a custom PlotTheme by overriding the canvas, ink, and series palette of a base theme.

Parameters:
- `base`: Base theme to inherit typography and spacing from.
- `name`: Custom theme name.
- `bg`: Outer background hex color.
- `fg`: Primary foreground hex color.
- `palette`: Ordered list of custom series colors.

Returns: Customized PlotTheme.

### `themeWithPalette`

```up
func themeWithPalette(base: PlotTheme, palette: List<str>) -> PlotTheme
```

Return a copy of an existing PlotTheme with a custom series color palette.

Parameters:
- `base`: Base theme to preserve canvas, borders, and typography from.
- `palette`: Ordered list of custom series hex colors.

Returns: PlotTheme using the supplied palette.

### `themeByName`

```up
func themeByName(name: str) -> PlotTheme
```

Resolve a built-in PlotTheme by short name ("dark", "light", "mono-dark", "mono-light", "editorial-dark", or "editorial-light").

Parameters:
- `name`: Built-in theme identifier.

Returns: Matching PlotTheme (defaults to themeDark() if unrecognized).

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

### `StatSummary`

```up
class StatSummary
```

Descriptive summary statistics (min, max, mean, median, standard deviation) used for statistical guide overlays.

Fields:
- `minVal: float`
- `maxVal: float`
- `mean: float`
- `median: float`
- `std: float`
- `count: int`

### `StatSummary.init`

```up
func StatSummary.init(minVal: float, maxVal: float, mean: float, median: float, std: float, count: int) -> StatSummary
```

Construct a StatSummary record.

Parameters:
- `minVal`: Minimum observation.
- `maxVal`: Maximum observation.
- `mean`: Arithmetic mean.
- `median`: Sample median (50th percentile).
- `std`: Population standard deviation.
- `count`: Number of observations.

### `computeStatSummary`

```up
func computeStatSummary(vals: List<float>) -> StatSummary
```

Compute min, max, arithmetic mean, median, and standard deviation over a numeric list.

Parameters:
- `vals`: Raw numeric observations.

Returns: StatSummary record.

### `computeLinearFit`

```up
func computeLinearFit(xs: List<float>, ys: List<float>) -> List<float>
```

Fit an ordinary least-squares linear trendline y = slope * x + intercept and R^2 goodness of fit.

Parameters:
- `xs`: Independent X coordinates.
- `ys`: Dependent Y coordinates.

Returns: 3-element float list [slope, intercept, r2].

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

### `packRgbaU32`

```up
func packRgbaU32(col: Rgba) -> int
```

Pack an Rgba color into a 32-bit little-endian RGBA integer for single-call framebuffer writes.

Parameters:
- `col`: RGBA color.

Returns: Packed 32-bit RGBA word.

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

Draw a filled disk centered at (cx, cy) with radius r using horizontal span blitting.

Parameters:
- `cx`: Center X pixel.
- `cy`: Center Y pixel.
- `r`: Radius in pixels.
- `col`: Fill color.

### `RasterCanvas.drawLine`

```up
func RasterCanvas.drawLine(x0: int, y0: int, x1: int, y1: int, thickness: int, col: Rgba) -> nil
```

Draw a fast integer Bresenham line segment from (x0, y0) to (x1, y1).

Parameters:
- `x0`: Start X pixel.
- `y0`: Start Y pixel.
- `x1`: End X pixel.
- `y1`: End Y pixel.
- `thickness`: Stroke thickness in pixels (>= 1).
- `col`: Stroke RGBA color.

### `IndexedCanvas`

```up
class IndexedCanvas
```

High-speed lossless palette-indexed framebuffer (up to 256 exact RGB colors) with pre-aligned PNG scanlines for zero-copy PLTE PNG encoding.

Fields:
- `width: int`
- `height: int`
- `stride: int`
- `raw: Bytes`
- `palR: List<int>`
- `palG: List<int>`
- `palB: List<int>`

### `IndexedCanvas.init`

```up
func IndexedCanvas.init(width: int, height: int, bg: Rgba) -> IndexedCanvas
```

Allocate an IndexedCanvas initialized to background color index 0.

Parameters:
- `width`: Canvas width in pixels.
- `height`: Canvas height in pixels.
- `bg`: Background RGB color stored at palette index 0.

### `IndexedCanvas.addColor`

```up
func IndexedCanvas.addColor(col: Rgba) -> int
```

Register an RGB color in the lossless palette (reusing an existing index if already present).

Parameters:
- `col`: RGB color to register.

Returns: Palette index in [0, 255].

### `IndexedCanvas.fillRectIdx`

```up
func IndexedCanvas.fillRectIdx(x: int, y: int, w: int, h: int, idx: int) -> nil
```

Fill an axis-aligned rectangle with palette index idx using horizontal scanline blits.

Parameters:
- `x`: Left edge pixel coordinate.
- `y`: Top edge pixel coordinate.
- `w`: Width in pixels.
- `h`: Height in pixels.
- `idx`: Palette color index.

### `IndexedCanvas.strokeRectIdx`

```up
func IndexedCanvas.strokeRectIdx(x: int, y: int, w: int, h: int, idx: int) -> nil
```

Draw a 1px outline rectangle with palette index idx.

Parameters:
- `x`: Left edge.
- `y`: Top edge.
- `w`: Width.
- `h`: Height.
- `idx`: Palette color index.

### `IndexedCanvas.drawLineIdx`

```up
func IndexedCanvas.drawLineIdx(x0: int, y0: int, x1: int, y1: int, thickness: int, idx: int) -> nil
```

Draw a fast integer Bresenham line segment using palette index idx.

Parameters:
- `x0`: Start X pixel.
- `y0`: Start Y pixel.
- `x1`: End X pixel.
- `y1`: End Y pixel.
- `thickness`: Line thickness (1 or 2 pixels).
- `idx`: Palette color index.

### `IndexedCanvas.fillCircleIdx`

```up
func IndexedCanvas.fillCircleIdx(cx: int, cy: int, r: int, idx: int) -> nil
```

Draw a filled disk of arbitrary radius r using horizontal span blits.

Parameters:
- `cx`: Center X pixel.
- `cy`: Center Y pixel.
- `r`: Radius in pixels.
- `idx`: Palette color index.

### `IndexedCanvas.stampCircle3Idx`

```up
func IndexedCanvas.stampCircle3Idx(cx: int, cy: int, idx: int, sp7: Bytes) -> nil
```

Blit a pre-stamped radius-3 filled circle sprite onto the canvas in 5 scanline copies + 2 cap pixels.

Parameters:
- `cx`: Center X pixel.
- `cy`: Center Y pixel.
- `idx`: Palette color index.
- `sp7`: Pre-allocated 7-byte solid strip filled with idx.

### `pngWriteChunk`

```up
func pngWriteChunk(out: Bytes, offset: int, chunkType: str, payload: Bytes) -> int
```

Write a length-prefixed PNG chunk (length + 4-byte type + payload + CRC32) into a Bytes buffer at offset.

Parameters:
- `out`: Pre-allocated destination Bytes buffer.
- `offset`: Starting byte offset in out.
- `chunkType`: 4-character PNG chunk name (for example "IHDR", "PLTE", "IDAT", "IEND").
- `payload`: Chunk data bytes.

Returns: Next byte offset after the written chunk.

### `pngEncodeCanvas`

```up
func pngEncodeCanvas(canvas: RasterCanvas) -> Bytes
```

Encode a RasterCanvas into a valid RFC 2083 RGBA PNG image using native zlib compression.

Parameters:
- `canvas`: RasterCanvas framebuffer.

Returns: Complete PNG file bytes.

### `pngEncodeIndexed`

```up
func pngEncodeIndexed(canvas: IndexedCanvas) -> Bytes
```

Encode an IndexedCanvas directly into a compact, bit-exact RFC 2083 8-bit PLTE PNG (zero scanline copy, native zlib deflate).

Parameters:
- `canvas`: IndexedCanvas framebuffer.

Returns: Complete lossless PNG file bytes.

### `encodeKittyGraphics`

```up
func encodeKittyGraphics(pngBytes: Bytes) -> str
```

Wrap encoded PNG bytes into a Kitty Graphics Protocol escape sequence for inline upterm display.

Parameters:
- `pngBytes`: Valid PNG binary payload.

Returns: ANSI Kitty Graphics escape sequence string.

### `encodeOsc1337Image`

```up
func encodeOsc1337Image(pngBytes: Bytes) -> str
```

Encode PNG bytes using the iTerm2 / WezTerm OSC 1337 inline image protocol.

Parameters:
- `pngBytes`: Valid PNG binary payload.

Returns: OSC 1337 terminal escape sequence carrying the base64-encoded PNG.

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
## Figure, Subplots & Chart Layers

Chainable Figure builder supporting 25 chart & table geometries, smooth splines, reference lines, dual axes, custom marks, animations, and multi-panel Subplots.

### `KIND_LINE`

```up
const KIND_LINE: int = 0
```

Chart geometry kind: polyline or smooth spline.

### `KIND_AREA`

```up
const KIND_AREA: int = 1
```

Chart geometry kind: gradient-filled area under a line.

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

### `KIND_BUBBLE`

```up
const KIND_BUBBLE: int = 11
```

Chart geometry kind: variable-radius bubble scatter.

### `KIND_FUNNEL`

```up
const KIND_FUNNEL: int = 12
```

Chart geometry kind: tapered stage conversion funnel.

### `KIND_RANGE`

```up
const KIND_RANGE: int = 13
```

Chart geometry kind: range / dumbbell interval bars.

### `KIND_RADAR`

```up
const KIND_RADAR: int = 14
```

Chart geometry kind: polar radar / spider polygon.

### `KIND_TREEMAP`

```up
const KIND_TREEMAP: int = 15
```

Chart geometry kind: hierarchical proportional treemap.

### `KIND_GRAPH`

```up
const KIND_GRAPH: int = 16
```

Chart geometry kind: node-link network graph.

### `KIND_WATERFALL`

```up
const KIND_WATERFALL: int = 17
```

Chart geometry kind: cumulative delta waterfall chart.

### `KIND_VIOLIN`

```up
const KIND_VIOLIN: int = 18
```

Chart geometry kind: mirrored kernel-density violin plot.

### `KIND_WORLDMAP`

```up
const KIND_WORLDMAP: int = 19
```

Chart geometry kind: detailed vector world region choropleth map.

### `KIND_STOCK`

```up
const KIND_STOCK: int = 20
```

Chart geometry kind: combined OHLC candlestick plus volume panel.

### `KIND_STACKED_BAR`

```up
const KIND_STACKED_BAR: int = 21
```

Chart geometry kind: stacked vertical bars.

### `KIND_TREE`

```up
const KIND_TREE: int = 22
```

Chart geometry kind: hierarchical node-link tree diagram.

### `KIND_GAUGE`

```up
const KIND_GAUGE: int = 23
```

Chart geometry kind: radial semi-circular KPI gauge.

### `KIND_TABLE`

```up
const KIND_TABLE: int = 24
```

Chart geometry kind: publication-grade styled data table.

### `KIND_DIFF`

```up
const KIND_DIFF: int = 25
```

Chart geometry kind: diverging positive/negative diff comparison chart.

### `ORIENT_AUTO`

```up
const ORIENT_AUTO: str = "auto"
```

Layout orientation constant: choose default orientation per chart kind.

### `ORIENT_VERTICAL`

```up
const ORIENT_VERTICAL: str = "vertical"
```

Layout orientation constant: upright vertical bars, ranges, or diff columns.

### `ORIENT_HORIZONTAL`

```up
const ORIENT_HORIZONTAL: str = "horizontal"
```

Layout orientation constant: horizontal bars, ranges, or diff rows.

### `MARK_RECT`

```up
const MARK_RECT: int = 0
```

Custom mark primitive kind: rectangle.

### `MARK_CIRCLE`

```up
const MARK_CIRCLE: int = 1
```

Custom mark primitive kind: circle.

### `MARK_LINE`

```up
const MARK_LINE: int = 2
```

Custom mark primitive kind: line segment.

### `MARK_PATH`

```up
const MARK_PATH: int = 3
```

Custom mark primitive kind: raw SVG path.

### `MARK_TEXT`

```up
const MARK_TEXT: int = 4
```

Custom mark primitive kind: text label.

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

### `ReferenceLine`

```up
class ReferenceLine
```

Horizontal reference threshold line drawn across a Cartesian plot area.

Fields:
- `y: float`
- `label: str`
- `color: str`

### `ReferenceLine.init`

```up
func ReferenceLine.init(y: float, label: str, color: str) -> ReferenceLine
```

Create a horizontal reference line at data value y.

Parameters:
- `y`: Data-space Y value for the threshold line.
- `label`: Short caption displayed at the right edge.
- `color`: Optional hex color (empty uses theme muted ink).

### `CustomMark`

```up
class CustomMark
```

User-authored vector primitive for composing custom chart layers on a Figure.

Fields:
- `kind: int`
- `x1: float`
- `y1: float`
- `x2: float`
- `y2: float`
- `radius: float`
- `fill: str`
- `stroke: str`
- `strokeWidth: float`
- `opacity: float`
- `text: str`
- `pathD: str`
- `normalized: bool`

### `CustomMark.init`

```up
func CustomMark.init(kind: int, x1: float, y1: float, x2: float, y2: float, radius: float, fill: str, stroke: str, strokeWidth: float, opacity: float, text: str, pathD: str, normalized: bool) -> CustomMark
```

Construct a CustomMark primitive.

Parameters:
- `kind`: Primitive tag (MARK_RECT .. MARK_TEXT).
- `x1`: Primary X coordinate (pixel or normalized [0, 1] inside plot area).
- `y1`: Primary Y coordinate.
- `x2`: Secondary X coordinate or width.
- `y2`: Secondary Y coordinate or height.
- `radius`: Circle radius, font size, or corner radius.
- `fill`: Fill hex color or "none".
- `stroke`: Stroke hex color or "none".
- `strokeWidth`: Stroke width in pixels.
- `opacity`: Fill/stroke opacity in [0, 1].
- `text`: Label text for MARK_TEXT.
- `pathD`: SVG path "d" attribute for MARK_PATH.
- `normalized`: Interpret coordinates in normalized [0, 1] plot space when true.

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
- `extraD: List<float>`
- `categories: List<str>`
- `tableCells: List<str>`
- `rows: int`
- `cols: int`
- `color: str`
- `strokeWidth: float`
- `radius: float`
- `opacity: float`
- `dashed: bool`
- `useRightAxis: bool`

### `PlotSeries.init`

```up
func PlotSeries.init(kind: int, label: str, xs: List<float>, ys: List<float>, color: str) -> PlotSeries
```

Construct a PlotSeries layer.

Parameters:
- `kind`: Geometry tag (KIND_LINE .. KIND_GAUGE).
- `label`: Legend label.
- `xs`: X coordinates (or bin centers).
- `ys`: Y values (or flattened matrix values).
- `color`: Hex stroke/fill color (empty string selects next theme palette color).

### `Figure`

```up
class Figure
```

Top-level visualization Figure supporting 25 chart geometries, dual axes, smooth curves, animations, custom marks, tables, and exporters.

Fields:
- `width: int`
- `height: int`
- `title: str`
- `subtitle: str`
- `xLabel: str`
- `yLabel: str`
- `rightYLabel: str`
- `theme: PlotTheme`
- `colormap: str`
- `showGrid: bool`
- `showLegend: bool`
- `showCellLabels: bool`
- `logY: bool`
- `animated: bool`
- `smooth: bool`
- `showPoints: bool`
- `orientation: str`
- `showStatMin: bool`
- `showStatMax: bool`
- `showStatMean: bool`
- `showStatMedian: bool`
- `showStatBand: bool`
- `showTrendline: bool`
- `showValueLabels: bool`
- `hasXDomain: bool`
- `xDomainMin: float`
- `xDomainMax: float`
- `hasYDomain: bool`
- `yDomainMin: float`
- `yDomainMax: float`
- `donutRatio: float`
- `categories: List<str>`
- `yCategories: List<str>`
- `series: List<PlotSeries>`
- `boxes: List<BoxSummary>`
- `annotations: List<PlotAnnotation>`
- `refLines: List<ReferenceLine>`
- `customMarks: List<CustomMark>`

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

Set the primary left Y axis label.

Parameters:
- `lbl`: Y axis caption.

Returns: This Figure for chaining.

### `Figure.setRightYLabel`

```up
func Figure.setRightYLabel(lbl: str) -> Figure
```

Set the secondary right Y axis label for dual-axis combo charts.

Parameters:
- `lbl`: Right Y axis caption.

Returns: This Figure for chaining.

### `Figure.setTheme`

```up
func Figure.setTheme(th: PlotTheme) -> Figure
```

Apply a PlotTheme (for example themeDark(), themeLight(), or themeEditorialDark()).

Parameters:
- `th`: Theme configuration.

Returns: This Figure for chaining.

### `Figure.setThemeByName`

```up
func Figure.setThemeByName(name: str) -> Figure
```

Apply a built-in theme by short name ("dark", "light", "mono-dark", "mono-light", "editorial-dark", or "editorial-light").

Parameters:
- `name`: Built-in theme identifier.

Returns: This Figure for chaining.

### `Figure.setSize`

```up
func Figure.setSize(width: int, height: int) -> Figure
```

Resize the output canvas dimensions in pixels.

Parameters:
- `width`: Output width in pixels (>= 120).
- `height`: Output height in pixels (>= 100).

Returns: This Figure for chaining.

### `Figure.setXDomain`

```up
func Figure.setXDomain(minVal: float, maxVal: float) -> Figure
```

Lock explicit X-axis domain bounds [minVal, maxVal] instead of auto-scaling from data.

Parameters:
- `minVal`: Lower X bound.
- `maxVal`: Upper X bound.

Returns: This Figure for chaining.

### `Figure.setYDomain`

```up
func Figure.setYDomain(minVal: float, maxVal: float) -> Figure
```

Lock explicit Y-axis domain bounds [minVal, maxVal] instead of auto-scaling from data.

Parameters:
- `minVal`: Lower Y bound.
- `maxVal`: Upper Y bound.

Returns: This Figure for chaining.

### `Figure.setValueLabels`

```up
func Figure.setValueLabels(on: bool) -> Figure
```

Toggle direct numeric value labels above bars in vertical and stacked bar charts.

Parameters:
- `on`: Display value labels when true.

Returns: This Figure for chaining.

### `Figure.setColormap`

```up
func Figure.setColormap(name: str) -> Figure
```

Select a named colormap ("cobalt", "ink", "emerald", "amber", or "diverging") for heatmaps and choropleths.

Parameters:
- `name`: Colormap identifier.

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

### `Figure.setCellLabels`

```up
func Figure.setCellLabels(on: bool) -> Figure
```

Toggle numeric value labels inside heatmap cells.

Parameters:
- `on`: Display cell text labels when true.

Returns: This Figure for chaining.

### `Figure.setLogY`

```up
func Figure.setLogY(on: bool) -> Figure
```

Enable or disable logarithmic base-10 scaling on the Y axis.

Parameters:
- `on`: Use log10 Y scale when true.

Returns: This Figure for chaining.

### `Figure.setAnimated`

```up
func Figure.setAnimated(on: bool) -> Figure
```

Enable choreographed pure-CSS entrance animations in exported SVG and interactive HTML.

Parameters:
- `on`: Enable animations when true.

Returns: This Figure for chaining.

### `Figure.setSmooth`

```up
func Figure.setSmooth(on: bool) -> Figure
```

Enable smooth cubic Bezier curve interpolation for line and area series.

Parameters:
- `on`: Render smooth splines when true, straight segments when false.

Returns: This Figure for chaining.

### `Figure.setPoints`

```up
func Figure.setPoints(on: bool) -> Figure
```

Show haloed vertex dots along line and area series.

Parameters:
- `on`: Render vertex markers when true.

Returns: This Figure for chaining.

### `Figure.setOrientation`

```up
func Figure.setOrientation(orient: str) -> Figure
```

Set explicit chart layout orientation ("auto", "vertical", or "horizontal") for bar, stacked bar, range, and diff charts.

Parameters:
- `orient`: Orientation identifier (ORIENT_AUTO, ORIENT_VERTICAL, or ORIENT_HORIZONTAL).

Returns: This Figure for chaining.

### `Figure.setHorizontal`

```up
func Figure.setHorizontal(on: bool) -> Figure
```

Toggle horizontal layout orientation for bar, stacked bar, range, and diff charts.

Parameters:
- `on`: Render horizontally when true, vertically when false.

Returns: This Figure for chaining.

### `Figure.setVertical`

```up
func Figure.setVertical(on: bool) -> Figure
```

Toggle vertical layout orientation for bar, stacked bar, range, and diff charts.

Parameters:
- `on`: Render vertically when true, horizontally when false.

Returns: This Figure for chaining.

### `Figure.setStatGuides`

```up
func Figure.setStatGuides(showMin: bool, showMax: bool, showMean: bool, showMedian: bool) -> Figure
```

Enable or disable descriptive statistical guide lines (min, max, mean, median) across scatter, bar, line, range, and diff charts.

Parameters:
- `showMin`: Draw a minimum threshold guide line and badge when true.
- `showMax`: Draw a maximum threshold guide line and badge when true.
- `showMean`: Draw an arithmetic mean guide line and badge when true.
- `showMedian`: Draw a median guide line and badge when true.

Returns: This Figure for chaining.

### `Figure.addStatSummary`

```up
func Figure.addStatSummary() -> Figure
```

Enable min, max, and mean statistical guide overlays in a single call.

Returns: This Figure for chaining.

### `Figure.setStatBand`

```up
func Figure.setStatBand(on: bool) -> Figure
```

Toggle a shaded +/- 1 standard deviation band around the arithmetic mean.

Parameters:
- `on`: Render the +/- 1 sigma band when true.

Returns: This Figure for chaining.

### `Figure.setTrendline`

```up
func Figure.setTrendline(on: bool) -> Figure
```

Toggle an ordinary least-squares linear regression trendline with R^2 badge on scatter, bubble, or line charts.

Parameters:
- `on`: Render linear trendline when true.

Returns: This Figure for chaining.

### `Figure.setCategories`

```up
func Figure.setCategories(cats: List<str>) -> Figure
```

Set explicit category labels for categorical bar, stock, range, or heatmap axes.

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

Add a polyline or smooth spline series to the Figure.

Parameters:
- `label`: Legend name.
- `xs`: X coordinates.
- `ys`: Y coordinates.
- `color`: Optional hex color (empty for theme palette).

Returns: This Figure for chaining.

### `Figure.addRightLine`

```up
func Figure.addRightLine(label: str, xs: List<float>, ys: List<float>, color: str) -> Figure
```

Add a polyline series plotted against the secondary right Y axis (combo chart).

Parameters:
- `label`: Legend name.
- `xs`: X coordinates.
- `ys`: Right-axis Y coordinates.
- `color`: Optional hex color.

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

Add a vertical-gradient filled area series under a curve.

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

### `Figure.addBubble`

```up
func Figure.addBubble(label: str, xs: List<float>, ys: List<float>, sizes: List<float>, color: str) -> Figure
```

Add a variable-radius bubble scatter layer where sizes map to circle area.

Parameters:
- `label`: Legend name.
- `xs`: X coordinates.
- `ys`: Y coordinates.
- `sizes`: Positive bubble magnitude values.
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

### `Figure.addStackedBar`

```up
func Figure.addStackedBar(label: str, cats: List<str>, vals: List<float>, color: str) -> Figure
```

Add a stacked vertical bar series over named categories.

Parameters:
- `label`: Legend name.
- `cats`: Category names along the X axis.
- `vals`: Non-negative stacked bar segment heights.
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

### `Figure.addViolin`

```up
func Figure.addViolin(label: str, vals: List<float>, color: str) -> Figure
```

Add a mirrored kernel-density violin distribution group.

Parameters:
- `label`: Group category name.
- `vals`: Raw sample values for this group.
- `color`: Optional hex color.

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
- `donutRatio`: Inner cutout radius fraction (0.0 for pie, 0.58 for donut).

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

### `Figure.addStock`

```up
func Figure.addStock(label: str, opens: List<float>, highs: List<float>, lows: List<float>, closes: List<float>, volumes: List<float>) -> Figure
```

Add a combined stock chart with OHLC candlesticks and volume bars underneath.

Parameters:
- `label`: Ticker or legend label.
- `opens`: Opening prices.
- `highs`: High prices.
- `lows`: Low prices.
- `closes`: Closing prices.
- `volumes`: Trading volumes matching each bar.

Returns: This Figure for chaining.

### `Figure.addFunnel`

```up
func Figure.addFunnel(stages: List<str>, values: List<float>) -> Figure
```

Add a multi-stage conversion funnel chart.

Parameters:
- `stages`: Stage labels ordered top to bottom.
- `values`: Non-negative stage counts or amounts.

Returns: This Figure for chaining.

### `Figure.addRange`

```up
func Figure.addRange(label: str, cats: List<str>, lows: List<float>, highs: List<float>, color: str) -> Figure
```

Add a horizontal range (dumbbell) interval chart comparing low and high bounds per category.

Parameters:
- `label`: Legend name.
- `cats`: Category names along the Y axis.
- `lows`: Lower endpoint values.
- `highs`: Upper endpoint values.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addRadar`

```up
func Figure.addRadar(label: str, axes: List<str>, values: List<float>, color: str) -> Figure
```

Add a polar radar / spider polygon layer over shared radial axes.

Parameters:
- `label`: Legend name.
- `axes`: Ordered axis labels around the perimeter.
- `values`: Non-negative metric values for each axis.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addTreemap`

```up
func Figure.addTreemap(labels: List<str>, values: List<float>) -> Figure
```

Add a hierarchical proportional treemap layout.

Parameters:
- `labels`: Tile labels.
- `values`: Positive tile area weights.

Returns: This Figure for chaining.

### `Figure.addTree`

```up
func Figure.addTree(labels: List<str>, parents: List<int>, values: List<float>) -> Figure
```

Add a hierarchical node-link tree diagram with smooth Bezier branches.

Parameters:
- `labels`: Node captions ordered by index.
- `parents`: Parent node index for each node (-1 for the root node).
- `values`: Optional numeric weights/metrics displayed on nodes.

Returns: This Figure for chaining.

### `Figure.addGraph`

```up
func Figure.addGraph(nodeLabels: List<str>, nodeXs: List<float>, nodeYs: List<float>, edgeFrom: List<float>, edgeTo: List<float>) -> Figure
```

Add a node-link network graph diagram with curved directed edges.

Parameters:
- `nodeLabels`: Node caption strings.
- `nodeXs`: Normalized node X positions in [0, 1].
- `nodeYs`: Normalized node Y positions in [0, 1].
- `edgeFrom`: Source node indices (as floats).
- `edgeTo`: Target node indices (as floats).

Returns: This Figure for chaining.

### `Figure.addWaterfall`

```up
func Figure.addWaterfall(labels: List<str>, deltas: List<float>) -> Figure
```

Add a cumulative financial waterfall chart showing positive and negative step deltas.

Parameters:
- `labels`: Step category labels.
- `deltas`: Step increments (positive or negative).

Returns: This Figure for chaining.

### `Figure.addWorldMap`

```up
func Figure.addWorldMap(regionCodes: List<str>, values: List<float>) -> Figure
```

Add a Natural Earth 50m Robinson vector world choropleth map accepting continent codes ("NA", "SA", "EU", "AF", "AS", "OC") or ISO 3166-1 alpha-2 country codes ("US", "KR", "JP", "DE", etc.).

Parameters:
- `regionCodes`: Continent codes ("NA", "SA", "EU", "AF", "AS", "OC") or ISO-A2 country codes ("US", "KR", "JP", ...).
- `values`: Numeric metric values per region or country.

Returns: This Figure for chaining.

### `Figure.addGauge`

```up
func Figure.addGauge(label: str, value: float, minVal: float, maxVal: float, target: float) -> Figure
```

Add a radial semi-circular KPI gauge with progress arc and optional target marker.

Parameters:
- `label`: Metric caption shown below the numeric readout.
- `value`: Current numeric KPI value.
- `minVal`: Lower bound of the gauge scale.
- `maxVal`: Upper bound of the gauge scale.
- `target`: Target threshold value marked on the arc.

Returns: This Figure for chaining.

### `Figure.addTable`

```up
func Figure.addTable(headers: List<str>, rows: List<List<str>>) -> Figure
```

Add a publication-grade styled data table with smart numeric alignment and semantic delta coloring.

Parameters:
- `headers`: Ordered column header strings.
- `rows`: Two-dimensional list of cell text strings (each row corresponds to headers).

Returns: This Figure for chaining.

### `Figure.addDiff`

```up
func Figure.addDiff(label: str, cats: List<str>, baseline: List<float>, current: List<float>) -> Figure
```

Add a before-vs-after diverging diff comparison chart plotting signed deltas (current - baseline) around a zero axis.

Parameters:
- `label`: Series caption.
- `cats`: Category labels.
- `baseline`: Reference (before) values.
- `current`: Observed (after) values.

Returns: This Figure for chaining.

### `Figure.addDiffDelta`

```up
func Figure.addDiffDelta(label: str, cats: List<str>, deltas: List<float>) -> Figure
```

Add a diverging signed-delta diff chart directly from precomputed +/- differences.

Parameters:
- `label`: Series caption.
- `cats`: Category labels.
- `deltas`: Signed positive or negative difference values.

Returns: This Figure for chaining.

### `Figure.addAnnotation`

```up
func Figure.addAnnotation(x: float, y: float, text: str) -> Figure
```

Attach a text annotation callout badge at data coordinates (x, y).

Parameters:
- `x`: Data-space X coordinate.
- `y`: Data-space Y coordinate.
- `text`: Annotation string.

Returns: This Figure for chaining.

### `Figure.addReferenceLine`

```up
func Figure.addReferenceLine(y: float, label: str, color: str) -> Figure
```

Add a dashed horizontal reference line at data value y with an inline label pill.

Parameters:
- `y`: Data-space Y threshold value.
- `label`: Reference line label (for example "SLA 99.5%").
- `color`: Optional hex stroke color (empty uses theme positive/muted tone).

Returns: This Figure for chaining.

### `Figure.addCustomRect`

```up
func Figure.addCustomRect(x: float, y: float, w: float, h: float, fill: str, stroke: str) -> Figure
```

Append a custom rectangle primitive in normalized [0, 1] plot coordinates.

Parameters:
- `x`: Left X fraction in [0, 1].
- `y`: Top Y fraction in [0, 1].
- `w`: Width fraction in [0, 1].
- `h`: Height fraction in [0, 1].
- `fill`: Fill hex color or "none".
- `stroke`: Stroke hex color or "none".

Returns: This Figure for chaining.

### `Figure.addCustomCircle`

```up
func Figure.addCustomCircle(cx: float, cy: float, r: float, fill: str, stroke: str) -> Figure
```

Append a custom circle primitive in normalized [0, 1] plot coordinates.

Parameters:
- `cx`: Center X fraction in [0, 1].
- `cy`: Center Y fraction in [0, 1].
- `r`: Pixel radius.
- `fill`: Fill hex color.
- `stroke`: Stroke hex color or "none".

Returns: This Figure for chaining.

### `Figure.addCustomLine`

```up
func Figure.addCustomLine(x1: float, y1: float, x2: float, y2: float, stroke: str, strokeWidth: float) -> Figure
```

Append a custom line segment in normalized [0, 1] plot coordinates.

Parameters:
- `x1`: Start X fraction in [0, 1].
- `y1`: Start Y fraction in [0, 1].
- `x2`: End X fraction in [0, 1].
- `y2`: End Y fraction in [0, 1].
- `stroke`: Stroke hex color.
- `strokeWidth`: Line thickness in pixels.

Returns: This Figure for chaining.

### `Figure.addCustomPath`

```up
func Figure.addCustomPath(pathD: str, fill: str, stroke: str, strokeWidth: float) -> Figure
```

Append a custom SVG path primitive in raw canvas coordinates.

Parameters:
- `pathD`: SVG path "d" command string.
- `fill`: Fill hex color or "none".
- `stroke`: Stroke hex color or "none".
- `strokeWidth`: Stroke width in pixels.

Returns: This Figure for chaining.

### `Figure.addCustomText`

```up
func Figure.addCustomText(x: float, y: float, text: str, color: str) -> Figure
```

Append a custom text label in normalized [0, 1] plot coordinates.

Parameters:
- `x`: X fraction in [0, 1].
- `y`: Y fraction in [0, 1].
- `text`: Label string.
- `color`: Text hex color.

Returns: This Figure for chaining.

### `Subplots`

```up
class Subplots
```

Multi-panel grid container composing independent Figures into one synchronized SVG canvas.

Fields:
- `rows: int`
- `cols: int`
- `width: int`
- `height: int`
- `title: str`
- `theme: PlotTheme`
- `panels: List<Figure>`

### `Subplots.init`

```up
func Subplots.init(rows: int, cols: int, width: int, height: int) -> Subplots
```

Initialize a multi-panel Subplots grid.

Parameters:
- `rows`: Number of grid rows (>= 1).
- `cols`: Number of grid columns (>= 1).
- `width`: Total canvas width in pixels.
- `height`: Total canvas height in pixels.

### `Subplots.setTitle`

```up
func Subplots.setTitle(t: str) -> Subplots
```

Set the shared header title across all subplot panels.

Parameters:
- `t`: Title string.

Returns: This Subplots instance for chaining.

### `Subplots.setTheme`

```up
func Subplots.setTheme(th: PlotTheme) -> Subplots
```

Apply a shared PlotTheme to the subplot canvas.

Parameters:
- `th`: Theme configuration.

Returns: This Subplots instance for chaining.

### `Subplots.addPanel`

```up
func Subplots.addPanel(fig: Figure) -> Subplots
```

Append a Figure panel in row-major order.

Parameters:
- `fig`: Panel Figure instance.

Returns: This Subplots instance for chaining.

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

### `subplots`

```up
func subplots(rows: int, cols: int, width: int, height: int) -> Subplots
```

Create a multi-panel Subplots layout grid.

Parameters:
- `rows`: Number of rows.
- `cols`: Number of columns.
- `width`: Total width in pixels.
- `height`: Total height in pixels.

Returns: Fresh Subplots container.

<a id="world_data"></a>
## Natural Earth 50m World Geometry

Public-domain Natural Earth 50m Robinson-projected vector polygons, ISO-A2 codes, continent mappings, and graticules for 174 countries.

### `worldGlobePath`

```up
func worldGlobePath() -> str
```

Return the exact Robinson-projected ocean globe silhouette SVG path for the 820x460 base map canvas.

Returns: Closed SVG path string for the Robinson globe outline.

### `worldMeridianPaths`

```up
func worldMeridianPaths() -> List<str>
```

Return Robinson-projected meridian graticule SVG paths (-120, -60, 0, 60, 120 deg).

Returns: List of SVG path strings for major meridians.

### `worldParallelCoords`

```up
func worldParallelCoords() -> List<float>
```

Return Robinson-projected parallel graticule line endpoints [x1, y, x2] for -30, 0, +30, +60 deg.

Returns: Flat list of [x1, y, x2] triples for the four major latitude parallels.

### `worldCountryIsos`

```up
func worldCountryIsos() -> List<str>
```

Return ISO 3166-1 alpha-2 country codes for all embedded Natural Earth 50m world polygons.

Returns: Parallel list of 2-letter ISO country codes.

### `worldCountryRegions`

```up
func worldCountryRegions() -> List<str>
```

Return continent region codes (NA, SA, EU, AF, AS, OC) parallel to worldCountryIsos().

Returns: Parallel list of 2-letter region codes.

### `worldCountryNames`

```up
func worldCountryNames() -> List<str>
```

Return human-readable English country names parallel to worldCountryIsos().

Returns: Parallel list of country names.

### `worldCountryPaths`

```up
func worldCountryPaths() -> List<str>
```

Return Robinson-projected Natural Earth 50m SVG path strings parallel to worldCountryIsos().

Returns: Parallel list of compact relative SVG path strings.

### `worldCountryCentersX`

```up
func worldCountryCentersX() -> List<float>
```

Return country visual centroid X coordinates (820x460 canvas) parallel to worldCountryIsos().

Returns: Parallel list of centroid X coordinates.

### `worldCountryCentersY`

```up
func worldCountryCentersY() -> List<float>
```

Return country visual centroid Y coordinates (820x460 canvas) parallel to worldCountryIsos().

Returns: Parallel list of centroid Y coordinates.

<a id="advanced"></a>
## Advanced & Custom Renderers

Specialized vector SVG renderers for funnel, range, radar, treemap, hierarchical tree, network graph, waterfall, worldmap, stock+volume, radial gauge, and CustomMark primitives.

### `advEscape`

```up
func advEscape(s: str) -> str
```

Escape XML special characters for safe SVG output.

Parameters:
- `s`: Raw text string.

Returns: XML-escaped string.

### `advNum`

```up
func advNum(v: float) -> str
```

Format a pixel coordinate with 1 decimal place.

Parameters:
- `v`: Pixel coordinate.

Returns: Compact coordinate string.

### `advCompactMetric`

```up
func advCompactMetric(v: float) -> str
```

Format a numeric metric compactly (e.g. 12400 -> "12.4k", 6820 -> "6.8k") for consistent KPI headers.

Parameters:
- `v`: Numeric value.

Returns: Compact formatted string.

### `advIsNumericCell`

```up
func advIsNumericCell(cell: str) -> bool
```

Check whether a table cell string represents a numeric, currency, latency, or signed delta value.

Parameters:
- `cell`: Trimmed cell text.

Returns: True when the cell should be right-aligned in tabular monospace.

### `renderSvgFunnel`

```up
func renderSvgFunnel(fig: Figure, sb: StrBuf) -> nil
```

Render a flat executive conversion funnel Figure to SVG using clean monochrome-to-slate stage columns, subtle Bezier flow connectors, and step conversion badges.

Parameters:
- `fig`: Figure containing a KIND_FUNNEL series.
- `sb`: Output SVG string buffer.

### `renderSvgRange`

```up
func renderSvgRange(fig: Figure, sb: StrBuf) -> nil
```

Render a range (dumbbell) chart Figure to SVG in horizontal (default) or vertical orientation with focal widest-spread highlight, collision-free endpoint labels, and optional min/max/mean/median statistical guides.

Parameters:
- `fig`: Figure containing KIND_RANGE series.
- `sb`: Output SVG string buffer.

### `renderSvgRadar`

```up
func renderSvgRadar(fig: Figure, sb: StrBuf) -> nil
```

Render a flat polar radar / spider polygon Figure to SVG with non-overlapping scale ticks and clear primary vs baseline hierarchy.

Parameters:
- `fig`: Figure containing KIND_RADAR series.
- `sb`: Output SVG string buffer.

### `advRenderTreemapRange`

```up
func advRenderTreemapRange(fig: Figure, indices: List<int>, start: int, end: int, rx: float, ry: float, rw: float, rh: float, total: float, sb: StrBuf) -> nil
```

Recursively partition a sorted index range into weight-balanced flat treemap rectangles.

Parameters:
- `fig`: Source Figure.
- `indices`: Item indices ordered descending by value.
- `start`: Inclusive start index in indices.
- `end`: Exclusive end index in indices.
- `rx`: Rectangle X origin.
- `ry`: Rectangle Y origin.
- `rw`: Rectangle width.
- `rh`: Rectangle height.
- `total`: Sum of all positive tile weights.
- `sb`: Output SVG string buffer.

### `renderSvgTreemap`

```up
func renderSvgTreemap(fig: Figure, sb: StrBuf) -> nil
```

Render a balanced binary-partition treemap Figure to SVG.

Parameters:
- `fig`: Figure containing a KIND_TREEMAP series.
- `sb`: Output SVG string buffer.

### `renderSvgTree`

```up
func renderSvgTree(fig: Figure, sb: StrBuf) -> nil
```

Render a hierarchical left-to-right node-link tree Figure with flat pill cards for internal nodes so branches never cross text.

Parameters:
- `fig`: Figure containing a KIND_TREE series.
- `sb`: Output SVG string buffer.

### `renderSvgGraph`

```up
func renderSvgGraph(fig: Figure, sb: StrBuf) -> nil
```

Render a flat directed node-link network graph Figure to SVG aligned with blog.sungmin.me architectural diagrams.

Parameters:
- `fig`: Figure containing a KIND_GRAPH series.
- `sb`: Output SVG string buffer.

### `renderSvgWaterfall`

```up
func renderSvgWaterfall(fig: Figure, sb: StrBuf) -> nil
```

Render a flat cumulative financial waterfall chart Figure to SVG with restrained semantic delta colors.

Parameters:
- `fig`: Figure containing a KIND_WATERFALL series.
- `sb`: Output SVG string buffer.

### `renderSvgWorldMap`

```up
func renderSvgWorldMap(fig: Figure, sb: StrBuf) -> nil
```

Render a high-precision Natural Earth 50m Robinson-projected vector world choropleth map Figure to SVG with crisp country borders, dual region/ISO-A2 support, discrete stepped legend, and focal peak badge.

Parameters:
- `fig`: Figure containing a KIND_WORLDMAP series with continent codes (NA, SA, EU, AF, AS, OC) or ISO-A2 country codes (US, KR, JP, DE, ...).
- `sb`: Output SVG string buffer.

### `renderSvgStock`

```up
func renderSvgStock(fig: Figure, sb: StrBuf) -> nil
```

Render a flat combined OHLC stock candlestick + volume histogram Figure to SVG with calm editorial semantic tones and last-close badge.

Parameters:
- `fig`: Figure containing a KIND_STOCK series.
- `sb`: Output SVG string buffer.

### `renderSvgGauge`

```up
func renderSvgGauge(fig: Figure, sb: StrBuf) -> nil
```

Render a flat radial semi-circular KPI gauge Figure to SVG.

Parameters:
- `fig`: Figure containing a KIND_GAUGE series.
- `sb`: Output SVG string buffer.

### `renderSvgTable`

```up
func renderSvgTable(fig: Figure, sb: StrBuf) -> nil
```

Render a flat publication-grade styled data table Figure to SVG with smart alignment, hairline dividers, and restrained semantic delta tones.

Parameters:
- `fig`: Figure containing a KIND_TABLE series.
- `sb`: Output SVG string buffer.

### `renderSvgCustomMarks`

```up
func renderSvgCustomMarks(fig: Figure, ml: float, mt: float, pw: float, ph: float, sb: StrBuf) -> nil
```

Render user-authored CustomMark primitives onto the SVG buffer.

Parameters:
- `fig`: Figure containing customMarks.
- `ml`: Left plot margin in pixels.
- `mt`: Top plot margin in pixels.
- `pw`: Plot area width in pixels.
- `ph`: Plot area height in pixels.
- `sb`: Output SVG string buffer.

### `renderSvgStatGuidesY`

```up
func renderSvgStatGuidesY(fig: Figure, vals: List<float>, yLo: float, yHi: float, ml: float, mt: float, pw: float, ph: float, sb: StrBuf) -> nil
```

Render horizontal statistical guide lines (min, max, mean, median, and +/-1 sigma band) along a vertical Y scale with collision-free badges.

Parameters:
- `fig`: Figure with stat-guide flags enabled.
- `vals`: Data values over which statistics are computed.
- `yLo`: Minimum Y axis bound.
- `yHi`: Maximum Y axis bound.
- `ml`: Plot left margin.
- `mt`: Plot top margin.
- `pw`: Plot width.
- `ph`: Plot height.
- `sb`: Output SVG string buffer.

### `renderSvgStatGuidesX`

```up
func renderSvgStatGuidesX(fig: Figure, vals: List<float>, xLo: float, xHi: float, ml: float, mt: float, pw: float, ph: float, sb: StrBuf) -> nil
```

Render vertical statistical guide lines (min, max, mean, median, and +/-1 sigma band) along a horizontal X scale with collision-free badges.

Parameters:
- `fig`: Figure with stat-guide flags enabled.
- `vals`: Data values over which statistics are computed.
- `xLo`: Minimum X axis bound.
- `xHi`: Maximum X axis bound.
- `ml`: Plot left margin.
- `mt`: Plot top margin.
- `pw`: Plot width.
- `ph`: Plot height.
- `sb`: Output SVG string buffer.

### `renderSvgTrendline`

```up
func renderSvgTrendline(fig: Figure, xs: List<float>, ys: List<float>, xLo: float, xHi: float, yLo: float, yHi: float, ml: float, mt: float, pw: float, ph: float, sb: StrBuf) -> nil
```

Render an ordinary least-squares linear trendline and R^2 readout pill across a Cartesian plot area.

Parameters:
- `fig`: Figure with showTrendline enabled.
- `xs`: Independent X coordinates.
- `ys`: Dependent Y coordinates.
- `xLo`: Minimum X axis bound.
- `xHi`: Maximum X axis bound.
- `yLo`: Minimum Y axis bound.
- `yHi`: Maximum Y axis bound.
- `ml`: Plot left margin.
- `mt`: Plot top margin.
- `pw`: Plot width.
- `ph`: Plot height.
- `sb`: Output SVG string buffer.

### `renderSvgDiff`

```up
func renderSvgDiff(fig: Figure, sb: StrBuf) -> nil
```

Render a diverging positive/negative diff comparison chart in vertical (default) or horizontal orientation with zero baseline, signed labels, net summary pill, and optional statistical guides.

Parameters:
- `fig`: Figure containing KIND_DIFF series.
- `sb`: Output SVG string buffer.

<a id="svg"></a>
## Vector SVG Renderer

Publication-grade self-contained vector SVG renderer with smooth Beziers, vertical gradients, hover metadata, legends, and pill annotations.

### `svgEscape`

```up
func svgEscape(s: str) -> str
```

Escape XML special characters for safe SVG text nodes and attributes (zero-allocation fast path when clean).

Parameters:
- `s`: Raw text string.

Returns: XML-escaped string.

### `svgTruncateLabel`

```up
func svgTruncateLabel(s: str, maxChars: int) -> str
```

Truncate an axis or legend label cleanly with an ellipsis when it exceeds maxChars bytes.

Parameters:
- `s`: Raw label string.
- `maxChars`: Maximum output length (minimum 4).

Returns: Original string or safely UTF-8 truncated string ending with "...".

### `figureHasData`

```up
func figureHasData(fig: Figure) -> bool
```

Return true if a Figure has at least one plottable datum, box summary, or custom mark.

Parameters:
- `fig`: Configured Figure instance.

Returns: True when the figure contains renderable data or custom marks.

### `svgBuildAccessibleDesc`

```up
func svgBuildAccessibleDesc(fig: Figure) -> str
```

Build a descriptive screen-reader summary string for an SVG <desc> element.

Parameters:
- `fig`: Configured Figure instance.

Returns: Human-readable chart description for assistive technologies.

### `renderSvgEmptyState`

```up
func renderSvgEmptyState(fig: Figure, sb: StrBuf) -> nil
```

Render a clean flat empty-chart placeholder when a Figure has zero data points.

Parameters:
- `fig`: Empty Figure instance.
- `sb`: Output string buffer.

### `svgNum`

```up
func svgNum(v: float) -> str
```

Format a coordinate float with 1 decimal place for compact SVG paths.

Parameters:
- `v`: Pixel coordinate.

Returns: Formatted coordinate string.

### `svgAppendInt`

```up
func svgAppendInt(sb: StrBuf, v: int) -> nil
```

Append a signed integer directly into a StrBuf without heap allocations.

Parameters:
- `sb`: Output string buffer.
- `v`: Signed integer value.

### `svgAppendNum`

```up
func svgAppendNum(sb: StrBuf, v: float) -> nil
```

Append a coordinate float rounded to 1 decimal place directly into a StrBuf without intermediate string allocations.

Parameters:
- `sb`: Output string buffer.
- `v`: Pixel coordinate.

### `svgAppendNum2`

```up
func svgAppendNum2(sb: StrBuf, v: float) -> nil
```

Append a float rounded to 2 decimal places directly into a StrBuf without intermediate string allocations.

Parameters:
- `sb`: Output string buffer.
- `v`: Numeric value.

### `svgAppendTick`

```up
func svgAppendTick(sb: StrBuf, v: float) -> nil
```

Append a compact numeric tick value directly into a StrBuf without heap allocations.

Parameters:
- `sb`: Output string buffer.
- `v`: Numeric value.

### `svgBuildCurvePath`

```up
func svgBuildCurvePath(pxs: List<float>, pys: List<float>, smooth: bool) -> str
```

Build an SVG path "d" command connecting (pxs, pys) either with straight segments or smooth Catmull-Rom cubic Beziers.

Parameters:
- `pxs`: Screen X coordinates.
- `pys`: Screen Y coordinates.
- `smooth`: Emit smooth cubic Bezier curves when true.

Returns: SVG path "d" attribute string.

### `renderSvgHeatmap`

```up
func renderSvgHeatmap(fig: Figure, sb: StrBuf) -> nil
```

Render a flat heatmap Figure to SVG with pre-parsed colormap stops, hoisted row/column geometry, WCAG auto-contrast cell readouts, and discrete stepped legend swatches.

Parameters:
- `fig`: Figure containing a KIND_HEATMAP series.
- `sb`: Output string buffer.

### `renderSvgPie`

```up
func renderSvgPie(fig: Figure, sb: StrBuf) -> nil
```

Render a pie or donut Figure to SVG with center KPI readout and aligned percentage legend.

Parameters:
- `fig`: Figure containing a KIND_PIE series.
- `sb`: Output string buffer.

### `renderSvgHBar`

```up
func renderSvgHBar(fig: Figure, sb: StrBuf) -> nil
```

Render a flat horizontal bar chart Figure to SVG.

Parameters:
- `fig`: Figure containing KIND_HBAR series.
- `sb`: Output string buffer.

### `renderSvgInto`

```up
func renderSvgInto(fig: Figure, sb: StrBuf) -> nil
```

Render any Figure directly into an existing StrBuf without intermediate document copies.

Parameters:
- `fig`: Configured Figure instance.
- `sb`: Output string buffer.

### `renderSvg`

```up
func renderSvg(fig: Figure) -> str
```

Render any Figure into a standalone, self-contained flat vector SVG string aligned with wrapup and blog.sungmin.me aesthetics.

Parameters:
- `fig`: Configured Figure instance.

Returns: Complete SVG XML markup.

### `renderSubplotsSvg`

```up
func renderSubplotsSvg(sp: Subplots) -> str
```

Render a multi-panel Subplots grid into a single self-contained SVG document via direct streaming.

Parameters:
- `sp`: Configured Subplots container.

Returns: Combined SVG markup.

<a id="export"></a>
## Exporters & Interactive Embeds

Disk SVG/PNG/HTML/Embed exporters, vector pan/zoom interactive embeds, show(), upterm OSC 7770, and upnote application/vnd.up.plot+json serialization.

### `renderPng`

```up
func renderPng(fig: Figure) -> Bytes
```

Rasterize a Figure onto a lossless palette-indexed framebuffer (with crisp axes, ticks, gridlines, and pre-stamped circle sprites) and encode it as a pure-up RFC 2083 PNG.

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

### `plotJsonEscape`

```up
func plotJsonEscape(s: str) -> str
```

Escape a string for JSON embedding.

Parameters:
- `s`: Raw text.

Returns: JSON-escaped inner string.

### `plotSeriesDataJson`

```up
func plotSeriesDataJson(fig: Figure) -> str
```

Serialize Figure series metadata and coordinates as compact JSON for interactive viewers.

Parameters:
- `fig`: Figure instance.

Returns: JSON array string of series objects.

### `renderEmbed`

```up
func renderEmbed(fig: Figure) -> str
```

Render a self-contained, drop-in interactive HTML embed widget for web pages, docs, and upnote notebooks. Supports vector viewBox zoom and drag pan, mark hover inspection across all 25 chart types, crosshair readout, legend series toggling, animation replay, and SVG/PNG download.

Parameters:
- `fig`: Figure to embed.

Returns: Embeddable HTML fragment string (zero external dependencies).

### `saveEmbed`

```up
func saveEmbed(path: str, fig: Figure) -> nil
```

Save a self-contained interactive HTML embed snippet for web pages or docs.

Parameters:
- `path`: Output .html path.
- `fig`: Figure to export.

### `renderHtml`

```up
func renderHtml(fig: Figure) -> str
```

Render a Figure as a standalone interactive HTML document with hover tooltips, crosshair, zoom/pan, legend toggle, animation replay, and SVG/PNG export.

Parameters:
- `fig`: Figure to export.

Returns: Standalone interactive HTML document string.

### `saveHtml`

```up
func saveHtml(path: str, fig: Figure) -> nil
```

Save a Figure as a standalone interactive HTML file.

Parameters:
- `path`: Output .html path.
- `fig`: Figure to export.

### `renderSubplotsHtml`

```up
func renderSubplotsHtml(sp: Subplots) -> str
```

Render a multi-panel Subplots grid as a standalone interactive HTML document.

Parameters:
- `sp`: Subplots container to export.

Returns: Standalone HTML document string.

### `saveSubplotsHtml`

```up
func saveSubplotsHtml(path: str, sp: Subplots) -> nil
```

Save a multi-panel Subplots grid as a standalone interactive HTML file.

Parameters:
- `path`: Output .html path.
- `sp`: Subplots container to export.

### `toUpnotePlotJson`

```up
func toUpnotePlotJson(fig: Figure) -> str
```

Serialize a Figure into the rich MIME envelope consumed by upnote and upterm notebooks.

Parameters:
- `fig`: Figure instance.

Returns: JSON string representing an application/vnd.up.plot+json payload with SVG, embedHtml, and interactive series data.

### `encodeUptermRichPlot`

```up
func encodeUptermRichPlot(fig: Figure) -> str
```

Encode a Figure as an upterm OSC 7770 rich-output protocol sequence for web-grade inline terminal rendering.

Parameters:
- `fig`: Figure instance.

Returns: OSC 7770 terminal escape sequence carrying the interactive plot JSON envelope.

### `renderTerminal`

```up
func renderTerminal(fig: Figure, mode: str) -> str
```

Render a Figure for inline terminal display: upterm OSC 7770 rich view, OSC 1337 iTerm2 inline PNG, Kitty Graphics PNG, or Unicode Braille fallback.

Parameters:
- `fig`: Figure to render.
- `mode`: Terminal mode: "auto", "upterm", "osc1337", "iterm2", "kitty", or "braille".

Returns: Terminal-ready string (escape sequence or Braille art).

### `show`

```up
func show(fig: Figure) -> str
```

Display a Figure interactively in the active environment (upnote embed, upterm rich view, or standalone interactive HTML file).

Parameters:
- `fig`: Figure to display.

Returns: Descriptor of the emitted channel ("upnote", "upterm") or saved interactive HTML file path.
