# up.plot API Reference

Complete API reference for `up.plot` covering 432 exported symbols across 23 modules.

## Modules

| Module | Source | Symbols | Description |
| --- | --- | ---: | --- |
| [Package Entry Point](#mod) | `src/mod.up` | 1 | Unified re-export of all up.plot themes, scales, stats, rasterizer, PDF, charts, modular SVG renderers, and exporters. |
| [Themes & Colorblind-Safe Palettes](#theme) | `src/theme.up` | 29 | Design-system aligned Light/Dark/Monochrome/Editorial/Okabe-Ito themes, WCAG contrast helpers, and calibrated/perceptual colormaps (Viridis, Cividis, Plasma). |
| [Axis Scales & Formatters](#scale) | `src/scale.up` | 48 | Linear, Log10/Log2/LogE, Symlog, Sqrt/Power, and Datetime scales, nice tick generators, UTC calendar conversion, and SI/Percent/Currency/Sci formatters. |
| [Statistics, Contours, Hexbin & LTTB](#stats) | `src/stats.up` | 25 | Histograms, 1D/2D Gaussian KDE, Tukey box stats, OLS regression with 95% confidence bands, LTTB downsampling, Marching Squares contours, Hexbinning, and label collision repulsion. |
| [Raster Canvas, PNG, Kitty, OSC 1337 & Braille](#raster) | `src/raster.up` | 23 | Pure-up RGBA/Indexed framebuffers, native zlib PNG encoder, Kitty Graphics, iTerm2 OSC 1337, and Unicode Braille plots. |
| [Vector PDF 1.4 Renderer](#pdf) | `src/pdf.up` | 7 | Zero-dependency pure-up publication-grade Vector PDF 1.4 exporter. |
| [Chart Facade](#chart) | `src/chart.up` | 1 | Re-export facade for chart.types, chart.builders, chart.layers, and chart.facets. |
| [Chart Types & Constants](#chart-types) | `src/chart/types.up` | 63 | 35 chart geometry kind tags, orientation/legend constants, PlotAnnotation, ReferenceLine, SpanRegion, CustomMark, and PlotSeries. |
| [Figure State & Declarative Options](#chart-builders) | `src/chart/builders.up` | 62 | Figure builder API for scales, formatters, dual axes, inverted axes, spans, reference lines, callouts, statistical overlays, and LTTB downsampling. |
| [Figure Layer Methods](#chart-layers) | `src/chart/layers.up` | 41 | Fluent Figure.add* composition methods covering all 35 basic, statistical, scientific, hierarchical, geographic, and financial chart layers. |
| [Subplots & FacetGrid](#chart-facets) | `src/chart/facets.up` | 19 | Multi-panel Subplots and ggplot2-style FacetGrid (facetWrap / facetGrid) containers with shared X/Y domain synchronization. |
| [Natural Earth 50m World Geometry](#world_data) | `src/world_data.up` | 9 | Public-domain Natural Earth 50m Robinson-projected vector polygons, ISO-A2 codes, continent mappings, and graticules for 174 countries. |
| [SVG Renderer & Facet Orchestrator](#svg) | `src/svg.up` | 6 | Top-level vector SVG dispatcher for single figures, synchronized Subplots, and FacetGrid small multiples. |
| [SVG Canvas & Fast Formatters](#svg-canvas) | `src/svg/canvas.up` | 14 | XML escaping, zero-alloc StrBuf number formatters, accessible SVG headers, Empty Chart state, and NaN-safe curve builders. |
| [Cartesian PlotFrame & Axes](#svg-axes) | `src/svg/axes.up` | 13 | Automatic margin layout, multi-scale projection, tick collision thinning/staggering/rotation, spines, spans, and reference lines. |
| [Legends, Annotations & Statistical Overlays](#svg-legend-annot) | `src/svg/legend_annot.up` | 9 | Auto quadrant legend picker, docked legends, collision-repelled annotations and arrow callouts, statistical guides, OLS CI bands, and CustomMarks. |
| [Basic Cartesian SVG Marks](#svg-marks-basic) | `src/svg/marks_basic.up` | 9 | High-throughput vector renderers for line/spline/area/fillBetween, scatter/bubble/strip, bar/stacked bar, histogram, box, and symmetric/asymmetric error bars. |
| [Matrix, Pie & Horizontal Bar Marks](#svg-marks-matrix) | `src/svg/marks_matrix.up` | 4 | Fast 256-entry LUT heatmaps, discrete colorbars, pie/donut charts, and horizontal / stacked-horizontal bar charts. |
| [Scientific & Statistical SVG Marks](#svg-marks-sci) | `src/svg/marks_sci.up` | 8 | Vector renderers for Violin+Swarm, Marching Squares Contour/Contourf, 2D Hexbin, 2D KDE, Polar/Wind Rose, Range, and Diff charts. |
| [Hierarchical, Flow & Executive Marks](#svg-marks-hierarchy) | `src/svg/marks_hierarchy.up` | 9 | Vector renderers for Treemap, Tree, Graph, Sankey/Alluvial flow diagrams, Styled Table, Funnel, Gauge, and Radar charts. |
| [Geographic & Financial Marks](#svg-marks-geo-fin) | `src/svg/marks_geo_fin.up` | 5 | Vector renderers for Natural Earth 50m Robinson WorldMap, OHLC Candlestick, Stock+Volume, and Waterfall charts. |
| [Advanced Renderer Facade](#advanced) | `src/advanced.up` | 4 | Backward-compatible facade re-exporting scientific, hierarchical, geographic, financial, and annotation SVG renderers. |
| [Exporters & Interactive Embeds](#export) | `src/export.up` | 23 | Disk SVG/PNG/High-DPI PNG/PDF/HTML/Embed exporters, interactive zoom/pan/crosshair/keyboard-nav embeds, show(), upterm OSC 7770, and upnote JSON. |

<a id="mod"></a>
## Package Entry Point

Unified re-export of all up.plot themes, scales, stats, rasterizer, PDF, charts, modular SVG renderers, and exporters.

### `upPlotVersion`

```up
func upPlotVersion() -> str
```

Return the current semantic version string of the up.plot package.

Returns: Package version string (for example "0.2.0").

<a id="theme"></a>
## Themes & Colorblind-Safe Palettes

Design-system aligned Light/Dark/Monochrome/Editorial/Okabe-Ito themes, WCAG contrast helpers, and calibrated/perceptual colormaps (Viridis, Cividis, Plasma).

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

Return the ordered hex stop list for a named calibrated or perceptually uniform colorblind-safe colormap.

Parameters:
- `mapName`: Colormap name ("slate", "cobalt", "ink", "sage", "emerald", "amber", "diverging", "viridis", "cividis", "plasma", or "okabe-ito").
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

```up
import { figure, saveSvg, themeDark } from up.plot
func main() {
    fig = figure().setTitle("Dark Theme").setTheme(themeDark()).addLine("Jobs", [1.0, 2.0, 3.0], [42.0, 58.0, 74.0], "")
    saveSvg("dark.svg", fig)
}
```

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

### `paletteOkabeIto`

```up
func paletteOkabeIto() -> List<str>
```

Return the classic 8-color Okabe-Ito colorblind-safe categorical palette (deuteranopia, protanopia, and tritanopia safe).

Returns: Ordered list of 8 Okabe-Ito hex colors.

### `themeOkabeItoDark`

```up
func themeOkabeItoDark() -> PlotTheme
```

Return a dark theme configured with the colorblind-safe Okabe-Ito categorical palette.

Returns: Okabe-Ito dark PlotTheme.

```up
import { figure, saveSvg, themeOkabeItoDark } from up.plot
func main() {
    fig = figure().setTitle("Okabe-Ito Safe Palette").setTheme(themeOkabeItoDark()).addBar("Q4", ["Web", "API", "CLI"], [84.0, 72.0, 61.0], "")
    saveSvg("okabe.svg", fig)
}
```

### `themeOkabeItoLight`

```up
func themeOkabeItoLight() -> PlotTheme
```

Return a light theme configured with the colorblind-safe Okabe-Ito categorical palette.

Returns: Okabe-Ito light PlotTheme.

### `themeByName`

```up
func themeByName(name: str) -> PlotTheme
```

Resolve a built-in PlotTheme by short name ("dark", "light", "mono-dark", "mono-light", "editorial-dark", "editorial-light", "okabe-ito-dark", or "okabe-ito-light").

Parameters:
- `name`: Built-in theme identifier.

Returns: Matching PlotTheme (defaults to themeDark() if unrecognized).

<a id="scale"></a>
## Axis Scales & Formatters

Linear, Log10/Log2/LogE, Symlog, Sqrt/Power, and Datetime scales, nice tick generators, UTC calendar conversion, and SI/Percent/Currency/Sci formatters.

### `SCALE_LINEAR`

```up
const SCALE_LINEAR: str = "linear"
```

Axis scale mode: standard linear projection.

### `SCALE_LOG10`

```up
const SCALE_LOG10: str = "log10"
```

Axis scale mode: base-10 logarithmic projection.

### `SCALE_LOG2`

```up
const SCALE_LOG2: str = "log2"
```

Axis scale mode: base-2 logarithmic projection.

### `SCALE_LOGE`

```up
const SCALE_LOGE: str = "loge"
```

Axis scale mode: natural logarithmic (base e) projection.

### `SCALE_SYMLOG`

```up
const SCALE_SYMLOG: str = "symlog"
```

Axis scale mode: symmetric logarithmic projection handling negative, zero, and positive values.

### `SCALE_SQRT`

```up
const SCALE_SQRT: str = "sqrt"
```

Axis scale mode: signed square-root projection.

### `SCALE_POWER`

```up
const SCALE_POWER: str = "power"
```

Axis scale mode: signed power projection with custom exponent.

### `SCALE_DATETIME`

```up
const SCALE_DATETIME: str = "datetime"
```

Axis scale mode: Unix epoch seconds with automatic calendar tick selection.

### `FMT_AUTO`

```up
const FMT_AUTO: str = "auto"
```

Tick format mode: compact adaptive decimal / k / M formatting.

### `FMT_SI`

```up
const FMT_SI: str = "si"
```

Tick format mode: SI metric prefixes (m, K, M, G, T).

### `FMT_PERCENT`

```up
const FMT_PERCENT: str = "percent"
```

Tick format mode: percentage formatting (e.g. 42.5%).

### `FMT_CURRENCY`

```up
const FMT_CURRENCY: str = "currency"
```

Tick format mode: currency formatting with configurable symbol and thousands separators.

### `FMT_FIXED`

```up
const FMT_FIXED: str = "fixed"
```

Tick format mode: fixed decimal places.

### `FMT_DATETIME`

```up
const FMT_DATETIME: str = "datetime"
```

Tick format mode: automatic calendar/clock formatting from Unix epoch seconds.

### `FMT_SCI`

```up
const FMT_SCI: str = "sci"
```

Tick format mode: compact scientific notation (e.g. 1.2e4).

### `isFiniteFloat`

```up
func isFiniteFloat(v: float) -> bool
```

Check whether a floating-point value is finite (neither NaN nor +/-Infinity).

Parameters:
- `v`: Input float64 value.

Returns: True when v is finite.

### `ScaleSpec`

```up
class ScaleSpec
```

Axis scale and tick formatting specification attached to X, left Y, or right Y axes.

Fields:
- `kind: str`
- `linthresh: float`
- `exponent: float`
- `inverted: bool`
- `fmt: str`
- `currency: str`
- `decimals: int`

### `ScaleSpec.init`

```up
func ScaleSpec.init(kind: str, linthresh: float, exponent: float, inverted: bool, fmt: str, currency: str, decimals: int) -> ScaleSpec
```

Construct a ScaleSpec record.

Parameters:
- `kind`: Scale kind constant (SCALE_LINEAR .. SCALE_DATETIME).
- `linthresh`: Linear threshold around zero for SCALE_SYMLOG (> 0).
- `exponent`: Power exponent for SCALE_POWER (> 0).
- `inverted`: Reverse axis direction when true.
- `fmt`: Tick formatter mode constant (FMT_AUTO .. FMT_SCI).
- `currency`: Currency prefix symbol for FMT_CURRENCY (for example "$").
- `decimals`: Decimal precision for FMT_FIXED / FMT_PERCENT.

### `scaleLinear`

```up
func scaleLinear() -> ScaleSpec
```

Construct a default linear ScaleSpec.

Returns: Linear ScaleSpec.

### `scaleLog10`

```up
func scaleLog10() -> ScaleSpec
```

Construct a base-10 logarithmic ScaleSpec.

Returns: Log10 ScaleSpec.

### `scaleLog2`

```up
func scaleLog2() -> ScaleSpec
```

Construct a base-2 logarithmic ScaleSpec.

Returns: Log2 ScaleSpec.

### `scaleLogE`

```up
func scaleLogE() -> ScaleSpec
```

Construct a natural logarithmic (base e) ScaleSpec.

Returns: LogE ScaleSpec.

### `scaleSymlog`

```up
func scaleSymlog(linthresh: float) -> ScaleSpec
```

Construct a symmetric logarithmic ScaleSpec with linear threshold around zero.

Parameters:
- `linthresh`: Positive linear transition threshold around 0.

Returns: Symlog ScaleSpec.

### `scaleSqrt`

```up
func scaleSqrt() -> ScaleSpec
```

Construct a signed square-root ScaleSpec.

Returns: Sqrt ScaleSpec.

### `scalePower`

```up
func scalePower(exponent: float) -> ScaleSpec
```

Construct a signed power ScaleSpec with custom positive exponent.

Parameters:
- `exponent`: Positive power exponent (for example 0.5 or 2.0).

Returns: Power ScaleSpec.

### `scaleDatetime`

```up
func scaleDatetime() -> ScaleSpec
```

Construct a Unix-epoch datetime ScaleSpec with automatic time-series tick formatting.

Returns: Datetime ScaleSpec.

### `isLogScale`

```up
func isLogScale(spec: ScaleSpec) -> bool
```

Check whether a ScaleSpec uses a positive-only logarithmic transform (log10, log2, or loge).

Parameters:
- `spec`: Scale specification.

Returns: True for log10, log2, or loge scales.

### `scaleTransform`

```up
func scaleTransform(v: float, spec: ScaleSpec) -> float
```

Transform a data-space value into monotonic normalized scale space.

Parameters:
- `v`: Data value.
- `spec`: Axis scale specification.

Returns: Transformed coordinate value.

### `scaleInverse`

```up
func scaleInverse(u: float, spec: ScaleSpec) -> float
```

Invert a transformed scale-space coordinate back to data space.

Parameters:
- `u`: Transformed coordinate.
- `spec`: Axis scale specification.

Returns: Original data-space value.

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

### `plotPad2`

```up
func plotPad2(n: int) -> str
```

Format an integer with leading zero to at least 2 digits.

Parameters:
- `n`: Non-negative integer.

Returns: Zero-padded string (for example "07").

### `plotPad4`

```up
func plotPad4(n: int) -> str
```

Format an integer with leading zeros to 4 digits (year formatting).

Parameters:
- `n`: Year integer.

Returns: 4-digit string (for example "2026").

### `epochToCivil`

```up
func epochToCivil(epochSec: float) -> List<int>
```

Convert a Unix epoch timestamp (seconds since 1970-01-01T00:00:00Z) into UTC calendar fields [year, month, day, hour, minute, second]. Uses Howard Hinnant's exact civil-from-days Gregorian calendar algorithm with zero external dependencies.

Parameters:
- `epochSec`: Unix timestamp in seconds.

Returns: 6-element integer list [year, month, day, hour, minute, second].

### `plotTrimDecimal`

```up
func plotTrimDecimal(raw: str) -> str
```

Trim trailing fractional zeros and a trailing decimal point from a formatted float string.

Parameters:
- `raw`: Formatted decimal string.

Returns: Trimmed compact decimal string.

### `plotFormatTick`

```up
func plotFormatTick(v: float) -> str
```

Format a numeric axis tick cleanly without trailing decimal zeros.

Parameters:
- `v`: Numeric tick value.

Returns: Compact tick string.

### `formatSiTick`

```up
func formatSiTick(v: float) -> str
```

Format a numeric value using SI metric unit prefixes (m, K, M, G, T).

Parameters:
- `v`: Numeric value.

Returns: SI-formatted string (for example "1.2K", "3.4M", "2.5G").

### `formatCurrencyTick`

```up
func formatCurrencyTick(v: float, symbol: str) -> str
```

Format a numeric value as currency with prefix symbol and compact suffix or thousands grouping.

Parameters:
- `v`: Numeric amount.
- `symbol`: Currency symbol prefix (for example "$", "EUR ").

Returns: Currency string.

### `formatDatetimeTick`

```up
func formatDatetimeTick(epochSec: float, spanSec: float) -> str
```

Format a Unix epoch tick label adaptively based on the total plotted time span in seconds.

Parameters:
- `epochSec`: Unix epoch seconds.
- `spanSec`: Total axis span in seconds.

Returns: Compact UTC date/time string.

### `formatSciTick`

```up
func formatSciTick(v: float) -> str
```

Format a tick value using scientific notation (for example "1.5e+4").

Parameters:
- `v`: Numeric value.

Returns: Scientific notation string.

### `formatTickWithSpec`

```up
func formatTickWithSpec(v: float, span: float, spec: ScaleSpec) -> str
```

Format an axis tick value according to its ScaleSpec formatter configuration.

Parameters:
- `v`: Data-space tick value.
- `span`: Total data-space axis span.
- `spec`: Scale specification carrying fmt, currency, and decimals.

Returns: Formatted tick caption.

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

Compute publication-quality linear axis bounds and evenly spaced nice ticks for [lo, hi].

Parameters:
- `lo`: Minimum data value.
- `hi`: Maximum data value.
- `maxTicks`: Desired maximum tick count (>= 2).

Returns: AxisTicks record.

### `computeLogTicks`

```up
func computeLogTicks(lo: float, hi: float, base: float, maxTicks: int) -> AxisTicks
```

Compute clean integer-power ticks for logarithmic scales (base 10, 2, or e), safely clamping non-positive bounds.

Parameters:
- `lo`: Minimum positive data value (clamped to >= 1e-6 when <= 0).
- `hi`: Maximum data value.
- `base`: Logarithm base (10.0, 2.0, or 2.718281828459045).
- `maxTicks`: Maximum tick budget.

Returns: AxisTicks record with positive power bounds and tick positions.

### `computeSymlogTicks`

```up
func computeSymlogTicks(lo: float, hi: float, linthresh: float) -> AxisTicks
```

Compute symmetric logarithmic ticks spanning negative, zero, and positive values cleanly.

Parameters:
- `lo`: Minimum data value (may be negative or zero).
- `hi`: Maximum data value.
- `linthresh`: Linear transition threshold around 0.

Returns: AxisTicks record.

### `computeDatetimeTicks`

```up
func computeDatetimeTicks(lo: float, hi: float, maxTicks: int) -> AxisTicks
```

Compute human-friendly calendar/clock ticks over a Unix epoch timestamp range [lo, hi].

Parameters:
- `lo`: Lower Unix epoch second.
- `hi`: Upper Unix epoch second.
- `maxTicks`: Desired maximum tick count (>= 2).

Returns: AxisTicks record aligned to minute, hour, day, week, month, or year boundaries.

### `computeScaleTicks`

```up
func computeScaleTicks(lo: float, hi: float, maxTicks: int, spec: ScaleSpec) -> AxisTicks
```

Dispatch tick calculation for any ScaleSpec (Linear, Log10/2/e, Symlog, Sqrt/Power, or Datetime).

Parameters:
- `lo`: Minimum data value.
- `hi`: Maximum data value.
- `maxTicks`: Desired maximum tick count.
- `spec`: ScaleSpec driving the axis scale.

Returns: AxisTicks record.

### `plotSortFloats`

```up
func plotSortFloats(vals: List<float>) -> List<float>
```

Sort a float64 list ascending using iterative merge sort (filtering non-finite values to the end).

Parameters:
- `vals`: Input float64 list.

Returns: Sorted ascending copy.

<a id="stats"></a>
## Statistics, Contours, Hexbin & LTTB

Histograms, 1D/2D Gaussian KDE, Tukey box stats, OLS regression with 95% confidence bands, LTTB downsampling, Marching Squares contours, Hexbinning, and label collision repulsion.

### `HistogramBins`

```up
class HistogramBins
```

Histogram bin edges, centers, and frequencies.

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

5-number summary (whiskerLo, Q1, median, Q3, whiskerHi) plus outliers for a Tukey box plot.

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
- `count`: Number of finite observations.

### `ContourSegment`

```up
class ContourSegment
```

Line segment produced by Marching Squares contour extraction in data coordinates.

Fields:
- `x1: float`
- `y1: float`
- `x2: float`
- `y2: float`

### `ContourSegment.init`

```up
func ContourSegment.init(x1: float, y1: float, x2: float, y2: float) -> ContourSegment
```

Construct a ContourSegment connecting (x1, y1) and (x2, y2).

Parameters:
- `x1`: Start X coordinate.
- `y1`: Start Y coordinate.
- `x2`: End X coordinate.
- `y2`: End Y coordinate.

### `HexBin`

```up
class HexBin
```

Single hexagonal bin center and point count produced by 2D hexbin aggregation.

Fields:
- `cx: float`
- `cy: float`
- `count: int`

### `HexBin.init`

```up
func HexBin.init(cx: float, cy: float, count: int) -> HexBin
```

Construct a HexBin record.

Parameters:
- `cx`: Center X coordinate in data space.
- `cy`: Center Y coordinate in data space.
- `count`: Number of observations falling into this hexagon.

### `LabelBox`

```up
class LabelBox
```

Axis-aligned screen-space bounding box used for iterative label/annotation collision repulsion.

Fields:
- `x: float`
- `y: float`
- `w: float`
- `h: float`

### `LabelBox.init`

```up
func LabelBox.init(x: float, y: float, w: float, h: float) -> LabelBox
```

Construct a LabelBox with top-left corner (x, y) and dimensions (w, h).

Parameters:
- `x`: Left X pixel coordinate.
- `y`: Top Y pixel coordinate.
- `w`: Box width in pixels.
- `h`: Box height in pixels.

### `filterFiniteFloats`

```up
func filterFiniteFloats(vals: List<float>) -> List<float>
```

Filter out NaN and +/-Infinity entries from a numeric list.

Parameters:
- `vals`: Raw input float list.

Returns: Clean list containing only finite values.

### `computeHistogram`

```up
func computeHistogram(vals: List<float>, bins: int, density: bool) -> HistogramBins
```

Compute an equal-width histogram over finite float64 samples.

Parameters:
- `vals`: Input numeric observations.
- `bins`: Number of bins (>= 1).
- `density`: Normalize to probability density when true, raw counts when false.

Returns: HistogramBins record.

### `computeKde`

```up
func computeKde(vals: List<float>, points: int) -> List<List<float>>
```

Evaluate a 1D Gaussian kernel density estimate (Silverman bandwidth) on a grid of points whose integral approximates 1.0.

Parameters:
- `vals`: Input numeric observations.
- `points`: Number of evaluation grid points (>= 8).

Returns: Pair of lists [xs, ys] returned as a 2-element list.

### `computeBoxStats`

```up
func computeBoxStats(label: str, vals: List<float>) -> BoxSummary
```

Compute Tukey box-plot statistics (quartiles, 1.5*IQR whiskers, and outliers).

Parameters:
- `label`: Category label for the distribution.
- `vals`: Raw numeric observations.

Returns: BoxSummary record.

### `computeStatSummary`

```up
func computeStatSummary(vals: List<float>) -> StatSummary
```

Compute min, max, arithmetic mean, median, and standard deviation over finite observations.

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

### `computeRegressionBand`

```up
func computeRegressionBand(xs: List<float>, ys: List<float>, nGrid: int) -> List<List<float>>
```

Compute an OLS regression line plus 95% confidence interval band evaluated across nGrid evenly spaced X positions.

Parameters:
- `xs`: Independent X observations.
- `ys`: Dependent Y observations.
- `nGrid`: Number of grid points (>= 4).

Returns: 4-element list [gridX, yHat, yLower, yUpper].

### `downsampleLttb`

```up
func downsampleLttb(xs: List<float>, ys: List<float>, target: int) -> List<List<float>>
```

Downsample a large 2D time-series using the Largest-Triangle-Three-Buckets (LTTB) algorithm in O(N) time. Preserves the exact first and last finite points and maximizes triangle area per bucket to retain peaks and valleys.

Parameters:
- `xs`: Input X coordinates.
- `ys`: Input Y coordinates.
- `target`: Target number of output points (>= 3).

Returns: 2-element list [sampledXs, sampledYs].

### `contourEdgeT`

```up
func contourEdgeT(v0: float, v1: float, level: float) -> float
```

Linearly interpolate crossing fraction along a grid edge for Marching Squares.

Parameters:
- `v0`: Value at edge start vertex.
- `v1`: Value at edge end vertex.
- `level`: Iso-contour threshold.

Returns: Clamped interpolation fraction in [0, 1].

### `computeContourSegments`

```up
func computeContourSegments(grid: List<float>, rows: int, cols: int, xMin: float, xMax: float, yMin: float, yMax: float, level: float) -> List<ContourSegment>
```

Extract iso-contour line segments at a single threshold level using exact 16-case Marching Squares.

Parameters:
- `grid`: Row-major scalar grid values (length = rows * cols).
- `rows`: Number of grid rows (>= 2).
- `cols`: Number of grid columns (>= 2).
- `xMin`: Left domain X bound.
- `xMax`: Right domain X bound.
- `yMin`: Bottom domain Y bound.
- `yMax`: Top domain Y bound.
- `level`: Iso-contour level.

Returns: List of ContourSegment records in data coordinates.

### `computeHexbins`

```up
func computeHexbins(xs: List<float>, ys: List<float>, gridSize: int, xMin: float, xMax: float, yMin: float, yMax: float) -> List<HexBin>
```

Aggregate 2D scatter points into non-empty axial hexagonal bins using cube rounding.

Parameters:
- `xs`: X coordinates.
- `ys`: Y coordinates.
- `gridSize`: Number of hexagons across the X span (>= 4).
- `xMin`: Lower X bound.
- `xMax`: Upper X bound.
- `yMin`: Lower Y bound.
- `yMax`: Upper Y bound.

Returns: List of non-empty HexBin records whose counts sum to the number of finite input points.

### `computeKde2d`

```up
func computeKde2d(xs: List<float>, ys: List<float>, nx: int, ny: int, xMin: float, xMax: float, yMin: float, yMax: float) -> List<float>
```

Evaluate a 2D Gaussian kernel density estimate over an (nx x ny) grid using Scott's rule bandwidth.

Parameters:
- `xs`: X observations.
- `ys`: Y observations.
- `nx`: Grid columns (>= 4).
- `ny`: Grid rows (>= 4).
- `xMin`: Lower X grid bound.
- `xMax`: Upper X grid bound.
- `yMin`: Lower Y grid bound.
- `yMax`: Upper Y grid bound.

Returns: Row-major flattened density grid of length nx * ny.

### `resolveLabelCollisions`

```up
func resolveLabelCollisions(boxes: List<LabelBox>, minX: float, minY: float, maxX: float, maxY: float) -> List<LabelBox>
```

Resolve 2D bounding-box overlaps among data labels and annotations via iterative repulsion clamped inside [minX..maxX, minY..maxY].

Parameters:
- `boxes`: Initial screen-space LabelBox list.
- `minX`: Left clamping boundary.
- `minY`: Top clamping boundary.
- `maxX`: Right clamping boundary.
- `maxY`: Bottom clamping boundary.

Returns: Adjusted non-overlapping LabelBox list staying within bounds.

<a id="raster"></a>
## Raster Canvas, PNG, Kitty, OSC 1337 & Braille

Pure-up RGBA/Indexed framebuffers, native zlib PNG encoder, Kitty Graphics, iTerm2 OSC 1337, and Unicode Braille plots.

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

<a id="pdf"></a>
## Vector PDF 1.4 Renderer

Zero-dependency pure-up publication-grade Vector PDF 1.4 exporter.

### `pdfRgbStr`

```up
func pdfRgbStr(hex: str) -> str
```

Convert a "#RRGGBB" hex string into normalized PDF RGB channel triplets ("r g b").

Parameters:
- `hex`: Hex color string.

Returns: Space-separated RGB channels in [0, 1].

### `pdfEscapeText`

```up
func pdfEscapeText(s: str) -> str
```

Escape parentheses and backslashes for PDF literal text strings.

Parameters:
- `s`: Raw text string.

Returns: Escaped PDF string content.

### `pdfPad10`

```up
func pdfPad10(n: int) -> str
```

Format a non-negative integer as a 10-digit zero-padded PDF xref offset string.

Parameters:
- `n`: Byte offset.

Returns: 10-character zero-padded decimal string.

### `pdfDrawText`

```up
func pdfDrawText(sb: StrBuf, h: float, x: float, y: float, size: float, hex: str, text: str) -> nil
```

Emit a vector PDF text command at top-left canvas coordinates (x, y) flipped to PDF bottom-left space.

Parameters:
- `sb`: Destination PDF stream StrBuf.
- `h`: Canvas height in points.
- `x`: Left X coordinate.
- `y`: Top-down Y coordinate.
- `size`: Font size in points.
- `hex`: Fill hex color.
- `text`: Display text.

### `buildPdfContentStream`

```up
func buildPdfContentStream(fig: Figure) -> str
```

Build the vector PDF drawing content stream for a Figure.

Parameters:
- `fig`: Configured Figure instance.

Returns: PDF drawing operator stream string.

### `renderPdf`

```up
func renderPdf(fig: Figure) -> Bytes
```

Render a Figure as a self-contained publication-grade Vector PDF 1.4 binary document.

Parameters:
- `fig`: Configured Figure instance.

Returns: Valid PDF 1.4 document bytes.

### `savePdf`

```up
func savePdf(outPath: str, fig: Figure) -> nil
```

Save a Figure to disk as a publication-grade Vector PDF 1.4 file.

Parameters:
- `outPath`: Output .pdf file path.
- `fig`: Figure instance to export.

<a id="chart"></a>
## Chart Facade

Re-export facade for chart.types, chart.builders, chart.layers, and chart.facets.

### `chartGeometryCount`

```up
func chartGeometryCount() -> int
```

Return the total number of built-in chart geometry kinds supported by up.plot.

Returns: Number of built-in chart geometries (35).

<a id="chart-types"></a>
## Chart Types & Constants

35 chart geometry kind tags, orientation/legend constants, PlotAnnotation, ReferenceLine, SpanRegion, CustomMark, and PlotSeries.

### `KIND_LINE`

```up
const KIND_LINE: int = 0
```

Chart geometry kind: polyline or smooth spline.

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

Chart geometry kind: line/scatter with vertical symmetric or asymmetric error bars.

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

Chart geometry kind: mirrored kernel-density violin plot (optional beeswarm overlay).

### `KIND_WORLDMAP`

```up
const KIND_WORLDMAP: int = 19
```

Chart geometry kind: Natural Earth 50m vector world region/country choropleth map.

### `KIND_STOCK`

```up
const KIND_STOCK: int = 20
```

Chart geometry kind: combined OHLC candlestick plus volume panel.

### `KIND_STACKED_BAR`

```up
const KIND_STACKED_BAR: int = 21
```

Chart geometry kind: stacked vertical or horizontal bars.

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

### `KIND_FILL_BETWEEN`

```up
const KIND_FILL_BETWEEN: int = 26
```

Chart geometry kind: shaded confidence interval band between lower and upper curves.

### `KIND_STRIP`

```up
const KIND_STRIP: int = 27
```

Chart geometry kind: categorical jittered strip / swarm scatter plot.

### `KIND_CONTOUR`

```up
const KIND_CONTOUR: int = 28
```

Chart geometry kind: Marching Squares iso-contour lines over a 2D scalar field.

### `KIND_CONTOURF`

```up
const KIND_CONTOURF: int = 29
```

Chart geometry kind: filled iso-contour bands over a 2D scalar field.

### `KIND_HEXBIN`

```up
const KIND_HEXBIN: int = 30
```

Chart geometry kind: 2D hexagonal density binning plot.

### `KIND_KDE2D`

```up
const KIND_KDE2D: int = 31
```

Chart geometry kind: 2D Gaussian KDE density contour plot.

### `KIND_POLAR`

```up
const KIND_POLAR: int = 32
```

Chart geometry kind: polar coordinate line/scatter plot.

### `KIND_WINDROSE`

```up
const KIND_WINDROSE: int = 33
```

Chart geometry kind: directional wind rose radial sector histogram.

### `KIND_SANKEY`

```up
const KIND_SANKEY: int = 34
```

Chart geometry kind: multi-stage Sankey / Alluvial flow diagram.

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

### `LEGEND_AUTO`

```up
const LEGEND_AUTO: str = "auto"
```

Legend placement mode: automatically pick least-crowded inside corner or top header strip.

### `LEGEND_TOP`

```up
const LEGEND_TOP: str = "top"
```

Legend placement mode: docked outside above the plot area.

### `LEGEND_BOTTOM`

```up
const LEGEND_BOTTOM: str = "bottom"
```

Legend placement mode: docked outside below the X axis.

### `LEGEND_RIGHT`

```up
const LEGEND_RIGHT: str = "right"
```

Legend placement mode: docked outside to the right of the plot area.

### `LEGEND_INSIDE_TR`

```up
const LEGEND_INSIDE_TR: str = "inside-tr"
```

Legend placement mode: inside top-right corner of the plot area.

### `LEGEND_INSIDE_TL`

```up
const LEGEND_INSIDE_TL: str = "inside-tl"
```

Legend placement mode: inside top-left corner of the plot area.

### `LEGEND_INSIDE_BR`

```up
const LEGEND_INSIDE_BR: str = "inside-br"
```

Legend placement mode: inside bottom-right corner of the plot area.

### `LEGEND_INSIDE_BL`

```up
const LEGEND_INSIDE_BL: str = "inside-bl"
```

Legend placement mode: inside bottom-left corner of the plot area.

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

Callout annotation placed at a data-space coordinate with optional offset arrow leader.

Fields:
- `x: float`
- `y: float`
- `text: str`
- `dx: float`
- `dy: float`
- `hasArrow: bool`

### `PlotAnnotation.init`

```up
func PlotAnnotation.init(x: float, y: float, text: str) -> PlotAnnotation
```

Create a text annotation anchored at (x, y).

Parameters:
- `x`: Data-space X coordinate.
- `y`: Data-space Y coordinate.
- `text`: Annotation label text.

### `calloutAnnotation`

```up
func calloutAnnotation(x: float, y: float, dx: float, dy: float, text: str) -> PlotAnnotation
```

Construct an arrowed callout annotation pointing to (x, y) with pixel offset (dx, dy).

Parameters:
- `x`: Data-space target X coordinate.
- `y`: Data-space target Y coordinate.
- `dx`: Pixel horizontal offset from target to callout box.
- `dy`: Pixel vertical offset from target to callout box.
- `text`: Callout label text.

Returns: Configured PlotAnnotation with arrow leader enabled.

### `ReferenceLine`

```up
class ReferenceLine
```

Horizontal or vertical reference threshold line drawn across a Cartesian plot area.

Fields:
- `y: float`
- `label: str`
- `color: str`
- `isVertical: bool`

### `ReferenceLine.init`

```up
func ReferenceLine.init(y: float, label: str, color: str) -> ReferenceLine
```

Create a horizontal reference line at data value y.

Parameters:
- `y`: Data-space Y (or X when isVertical is true) threshold value.
- `label`: Short caption displayed near the line.
- `color`: Optional hex color (empty uses theme muted ink).

### `verticalRefLine`

```up
func verticalRefLine(x: float, label: str, color: str) -> ReferenceLine
```

Create a vertical reference line at data coordinate x (axvline).

Parameters:
- `x`: Data-space X coordinate.
- `label`: Short caption displayed near the top of the line.
- `color`: Optional hex color.

Returns: Vertical ReferenceLine record.

### `SpanRegion`

```up
class SpanRegion
```

Shaded vertical (axvspan) or horizontal (axhspan) highlight band across the plot area.

Fields:
- `startVal: float`
- `endVal: float`
- `isVertical: bool`
- `label: str`
- `color: str`
- `opacity: float`

### `SpanRegion.init`

```up
func SpanRegion.init(startVal: float, endVal: float, isVertical: bool, label: str, color: str, opacity: float) -> SpanRegion
```

Construct a SpanRegion band covering [startVal, endVal].

Parameters:
- `startVal`: Lower data-space boundary.
- `endVal`: Upper data-space boundary.
- `isVertical`: True for axvspan (X interval), false for axhspan (Y interval).
- `label`: Optional badge caption.
- `color`: Optional hex fill color.
- `opacity`: Fill opacity in [0, 1].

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
- `asymErr: bool`
- `showSwarm: bool`
- `gridSize: int`
- `levels: int`

### `PlotSeries.init`

```up
func PlotSeries.init(kind: int, label: str, xs: List<float>, ys: List<float>, color: str) -> PlotSeries
```

Construct a PlotSeries layer.

Parameters:
- `kind`: Geometry tag (KIND_LINE .. KIND_SANKEY).
- `label`: Legend label.
- `xs`: X coordinates (or bin centers).
- `ys`: Y values (or flattened matrix values).
- `color`: Hex stroke/fill color (empty string selects next theme palette color).

<a id="chart-builders"></a>
## Figure State & Declarative Options

Figure builder API for scales, formatters, dual axes, inverted axes, spans, reference lines, callouts, statistical overlays, and LTTB downsampling.

### `Figure`

```up
class Figure
```

Top-level visualization Figure supporting 35 chart geometries, flexible axis scales, dual axes, facets, statistical overlays, custom marks, and exporters.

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
- `legendPos: str`
- `showCellLabels: bool`
- `logY: bool`
- `xScale: ScaleSpec`
- `yScale: ScaleSpec`
- `rightYScale: ScaleSpec`
- `twinX: bool`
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
- `showConfidenceBand: bool`
- `showValueLabels: bool`
- `downsampleMax: int`
- `hasXDomain: bool`
- `xDomainMin: float`
- `xDomainMax: float`
- `hasYDomain: bool`
- `yDomainMin: float`
- `yDomainMax: float`
- `hasRightYDomain: bool`
- `rightYDomainMin: float`
- `rightYDomainMax: float`
- `donutRatio: float`
- `categories: List<str>`
- `yCategories: List<str>`
- `series: List<PlotSeries>`
- `boxes: List<BoxSummary>`
- `annotations: List<PlotAnnotation>`
- `refLines: List<ReferenceLine>`
- `spans: List<SpanRegion>`
- `customMarks: List<CustomMark>`

### `Figure.init`

```up
func Figure.init(width: int, height: int) -> Figure
```

Create a new Figure with explicit pixel dimensions and default dark theme.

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

Apply a PlotTheme (for example themeDark(), themeLight(), or themeOkabeItoDark()).

Parameters:
- `th`: Theme configuration.

Returns: This Figure for chaining.

### `Figure.setThemeByName`

```up
func Figure.setThemeByName(name: str) -> Figure
```

Apply a built-in theme by short name ("dark", "light", "mono-dark", "mono-light", "editorial-dark", "editorial-light", "okabe-ito-dark", or "okabe-ito-light").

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

Lock explicit X-axis domain bounds [minVal, maxVal].

Parameters:
- `minVal`: Lower X bound.
- `maxVal`: Upper X bound.

Returns: This Figure for chaining.

### `Figure.setYDomain`

```up
func Figure.setYDomain(minVal: float, maxVal: float) -> Figure
```

Lock explicit left Y-axis domain bounds [minVal, maxVal].

Parameters:
- `minVal`: Lower Y bound.
- `maxVal`: Upper Y bound.

Returns: This Figure for chaining.

### `Figure.setRightYDomain`

```up
func Figure.setRightYDomain(minVal: float, maxVal: float) -> Figure
```

Lock explicit secondary right Y-axis domain bounds [minVal, maxVal] (twinx).

Parameters:
- `minVal`: Lower right Y bound.
- `maxVal`: Upper right Y bound.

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

Select a named colormap ("cobalt", "ink", "sage", "amber", "diverging", "viridis", "cividis", "plasma", or "okabe-ito").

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

### `Figure.setLegendPosition`

```up
func Figure.setLegendPosition(pos: str) -> Figure
```

Configure legend placement mode (LEGEND_AUTO, LEGEND_TOP, LEGEND_BOTTOM, LEGEND_RIGHT, or LEGEND_INSIDE_*).

Parameters:
- `pos`: Placement mode string.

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

### `Figure.setLogX`

```up
func Figure.setLogX(on: bool) -> Figure
```

Enable or disable logarithmic base-10 scaling on the X axis.

Parameters:
- `on`: Use log10 X scale when true.

Returns: This Figure for chaining.

### `Figure.setXScale`

```up
func Figure.setXScale(kind: str) -> Figure
```

Set the X-axis scale kind (SCALE_LINEAR, SCALE_LOG10, SCALE_LOG2, SCALE_LOGE, SCALE_SYMLOG, SCALE_SQRT, SCALE_POWER, or SCALE_DATETIME).

Parameters:
- `kind`: Scale mode string.

Returns: This Figure for chaining.

### `Figure.setYScale`

```up
func Figure.setYScale(kind: str) -> Figure
```

Set the left Y-axis scale kind (SCALE_LINEAR, SCALE_LOG10, SCALE_LOG2, SCALE_LOGE, SCALE_SYMLOG, SCALE_SQRT, or SCALE_POWER).

Parameters:
- `kind`: Scale mode string.

Returns: This Figure for chaining.

### `Figure.setRightYScale`

```up
func Figure.setRightYScale(kind: str) -> Figure
```

Set the secondary right Y-axis scale kind (twinx).

Parameters:
- `kind`: Scale mode string.

Returns: This Figure for chaining.

### `Figure.setSymlogY`

```up
func Figure.setSymlogY(linthresh: float) -> Figure
```

Configure symmetric logarithmic (symlog) scaling on the Y axis with linear threshold around zero.

Parameters:
- `linthresh`: Positive linear threshold around zero.

Returns: This Figure for chaining.

### `Figure.setSymlogX`

```up
func Figure.setSymlogX(linthresh: float) -> Figure
```

Configure symmetric logarithmic (symlog) scaling on the X axis.

Parameters:
- `linthresh`: Positive linear threshold around zero.

Returns: This Figure for chaining.

### `Figure.setPowerY`

```up
func Figure.setPowerY(exponent: float) -> Figure
```

Configure power scaling on the Y axis with a custom positive exponent.

Parameters:
- `exponent`: Positive power exponent (for example 0.5 or 2.0).

Returns: This Figure for chaining.

### `Figure.setSqrtY`

```up
func Figure.setSqrtY(on: bool) -> Figure
```

Toggle signed square-root scaling on the Y axis.

Parameters:
- `on`: Use sqrt Y scale when true.

Returns: This Figure for chaining.

### `Figure.setDatetimeX`

```up
func Figure.setDatetimeX(on: bool) -> Figure
```

Enable automatic Unix-epoch datetime scaling and calendar/clock formatting on the X axis.

Parameters:
- `on`: Use datetime X scale when true.

Returns: This Figure for chaining.

### `Figure.setInvertX`

```up
func Figure.setInvertX(on: bool) -> Figure
```

Invert the X axis direction (high values on left, low values on right).

Parameters:
- `on`: Invert X axis when true.

Returns: This Figure for chaining.

### `Figure.setInvertY`

```up
func Figure.setInvertY(on: bool) -> Figure
```

Invert the Y axis direction (high values at bottom, low values at top — useful for depth or rank charts).

Parameters:
- `on`: Invert Y axis when true.

Returns: This Figure for chaining.

### `Figure.setTwinX`

```up
func Figure.setTwinX(on: bool) -> Figure
```

Explicitly enable or disable dual secondary Y-axis rendering (twinx).

Parameters:
- `on`: Show secondary right Y axis when true.

Returns: This Figure for chaining.

### `Figure.setXFormat`

```up
func Figure.setXFormat(fmt: str) -> Figure
```

Set the X-axis tick formatter (FMT_AUTO, FMT_SI, FMT_PERCENT, FMT_CURRENCY, FMT_FIXED, FMT_DATETIME, or FMT_SCI).

Parameters:
- `fmt`: Formatter mode constant.

Returns: This Figure for chaining.

### `Figure.setYFormat`

```up
func Figure.setYFormat(fmt: str) -> Figure
```

Set the left Y-axis tick formatter.

Parameters:
- `fmt`: Formatter mode constant.

Returns: This Figure for chaining.

### `Figure.setRightYFormat`

```up
func Figure.setRightYFormat(fmt: str) -> Figure
```

Set the right Y-axis tick formatter (twinx).

Parameters:
- `fmt`: Formatter mode constant.

Returns: This Figure for chaining.

### `Figure.setCurrencySymbol`

```up
func Figure.setCurrencySymbol(sym: str) -> Figure
```

Configure the currency symbol used by FMT_CURRENCY on X, Y, and right Y axes.

Parameters:
- `sym`: Currency prefix symbol (for example "$", "EUR ", "KRW ").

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
- `on`: Render smooth splines when true.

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

Set explicit chart layout orientation ("auto", "vertical", or "horizontal").

Parameters:
- `orient`: Orientation identifier.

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

Enable or disable descriptive statistical guide lines (min, max, mean, median).

Parameters:
- `showMin`: Draw a minimum threshold guide line when true.
- `showMax`: Draw a maximum threshold guide line when true.
- `showMean`: Draw an arithmetic mean guide line when true.
- `showMedian`: Draw a median guide line when true.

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

Toggle an ordinary least-squares linear regression trendline with R^2 badge.

Parameters:
- `on`: Render linear trendline when true.

Returns: This Figure for chaining.

### `Figure.setConfidenceBand`

```up
func Figure.setConfidenceBand(on: bool) -> Figure
```

Toggle a 95% OLS regression confidence interval band alongside the linear trendline.

Parameters:
- `on`: Render 95% confidence band and trendline when true.

Returns: This Figure for chaining.

### `Figure.setDownsample`

```up
func Figure.setDownsample(maxPoints: int) -> Figure
```

Enable LTTB downsampling to at most maxPoints vertices for large line/area series (0 disables).

Parameters:
- `maxPoints`: Target vertex budget (0 = full fidelity, >= 3 = LTTB downsampling).

Returns: This Figure for chaining.

### `Figure.setCategories`

```up
func Figure.setCategories(cats: List<str>) -> Figure
```

Set explicit category labels for categorical axes.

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

### `Figure.addAnnotation`

```up
func Figure.addAnnotation(x: float, y: float, text: str) -> Figure
```

Attach a text annotation badge at data coordinates (x, y).

Parameters:
- `x`: Data-space X coordinate.
- `y`: Data-space Y coordinate.
- `text`: Annotation string.

Returns: This Figure for chaining.

### `Figure.addCallout`

```up
func Figure.addCallout(x: float, y: float, dx: float, dy: float, text: str) -> Figure
```

Attach an arrowed callout annotation pointing to (x, y) from pixel offset (dx, dy).

Parameters:
- `x`: Data-space target X coordinate.
- `y`: Data-space target Y coordinate.
- `dx`: Horizontal pixel offset to label box.
- `dy`: Vertical pixel offset to label box.
- `text`: Callout text.

Returns: This Figure for chaining.

### `Figure.addReferenceLine`

```up
func Figure.addReferenceLine(y: float, label: str, color: str) -> Figure
```

Add a dashed horizontal reference line at data value y with an inline label.

Parameters:
- `y`: Data-space Y threshold value.
- `label`: Reference line label.
- `color`: Optional hex stroke color.

Returns: This Figure for chaining.

### `Figure.axhline`

```up
func Figure.axhline(y: float, label: str, color: str) -> Figure
```

Add a dashed horizontal reference line at data value y (Matplotlib-style axhline alias).

Parameters:
- `y`: Data-space Y value.
- `label`: Inline caption.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.axvline`

```up
func Figure.axvline(x: float, label: str, color: str) -> Figure
```

Add a dashed vertical reference line at data coordinate x (Matplotlib-style axvline).

Parameters:
- `x`: Data-space X value.
- `label`: Inline caption.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.axvspan`

```up
func Figure.axvspan(x0: float, x1: float, label: str, color: str) -> Figure
```

Highlight a vertical X interval [x0, x1] with a subtle shaded band (Matplotlib-style axvspan).

Parameters:
- `x0`: Start X data coordinate.
- `x1`: End X data coordinate.
- `label`: Optional span caption.
- `color`: Optional hex fill color.

Returns: This Figure for chaining.

### `Figure.axhspan`

```up
func Figure.axhspan(y0: float, y1: float, label: str, color: str) -> Figure
```

Highlight a horizontal Y interval [y0, y1] with a subtle shaded band (Matplotlib-style axhspan).

Parameters:
- `y0`: Start Y data coordinate.
- `y1`: End Y data coordinate.
- `label`: Optional span caption.
- `color`: Optional hex fill color.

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

<a id="chart-layers"></a>
## Figure Layer Methods

Fluent Figure.add* composition methods covering all 35 basic, statistical, scientific, hierarchical, geographic, and financial chart layers.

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

Add a polyline series plotted against the secondary right Y axis (twinx combo chart).

Parameters:
- `label`: Legend name.
- `xs`: X coordinates.
- `ys`: Right-axis Y coordinates.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addRightScatter`

```up
func Figure.addRightScatter(label: str, xs: List<float>, ys: List<float>, color: str) -> Figure
```

Add a scatter series plotted against the secondary right Y axis (twinx).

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

Add a flat filled area series under a curve.

Parameters:
- `label`: Legend name.
- `xs`: X coordinates.
- `ys`: Y coordinates.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addFillBetween`

```up
func Figure.addFillBetween(label: str, xs: List<float>, yLower: List<float>, yUpper: List<float>, color: str) -> Figure
```

Add a shaded confidence interval or envelope band between lower and upper curves (fillBetween).

Parameters:
- `label`: Legend name.
- `xs`: Shared X coordinates.
- `yLower`: Lower boundary Y values.
- `yUpper`: Upper boundary Y values.
- `color`: Optional hex fill color.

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

### `Figure.addStrip`

```up
func Figure.addStrip(label: str, vals: List<float>, color: str) -> Figure
```

Add a categorical jittered strip / beeswarm distribution group.

Parameters:
- `label`: Group category name.
- `vals`: Numeric observations for this category.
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

Add a stacked vertical or horizontal bar series over named categories.

Parameters:
- `label`: Legend name.
- `cats`: Category names.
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

### `Figure.addViolinSwarm`

```up
func Figure.addViolinSwarm(label: str, vals: List<float>, color: str) -> Figure
```

Add a composite Violin + Beeswarm/Strip distribution group overlaying individual samples inside the mirrored KDE profile.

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

### `Figure.addAsymErrorBar`

```up
func Figure.addAsymErrorBar(label: str, xs: List<float>, ys: List<float>, errLow: List<float>, errHigh: List<float>, color: str) -> Figure
```

Add a line series with asymmetric vertical error bars (separate lower and upper error magnitudes).

Parameters:
- `label`: Legend name.
- `xs`: X coordinates.
- `ys`: Central Y values.
- `errLow`: Non-negative downward error magnitudes.
- `errHigh`: Non-negative upward error magnitudes.
- `color`: Optional hex color.

Returns: This Figure for chaining.

### `Figure.addContour`

```up
func Figure.addContour(xs: List<float>, ys: List<float>, zGrid: List<float>, levels: int, filled: bool) -> Figure
```

Add a Marching Squares 2D iso-contour or filled contour layer over a regular (rows x cols) scalar field.

Parameters:
- `xs`: Monotonic X grid coordinates (length = cols).
- `ys`: Monotonic Y grid coordinates (length = rows).
- `zGrid`: Row-major scalar values (length = len(ys) * len(xs)).
- `levels`: Number of iso-contour levels (>= 2).
- `filled`: Render filled contour bands beneath isolines when true.

Returns: This Figure for chaining.

### `Figure.addHexbin`

```up
func Figure.addHexbin(label: str, xs: List<float>, ys: List<float>, gridSize: int) -> Figure
```

Add a 2D hexagonal density binning layer over (xs, ys) point clouds.

Parameters:
- `label`: Legend caption.
- `xs`: X observations.
- `ys`: Y observations.
- `gridSize`: Number of hexagons across the horizontal span (>= 4).

Returns: This Figure for chaining.

### `Figure.addKde2d`

```up
func Figure.addKde2d(label: str, xs: List<float>, ys: List<float>, gridSize: int) -> Figure
```

Add a 2D Gaussian kernel density estimate surface with Marching Squares iso-contours over (xs, ys).

Parameters:
- `label`: Legend caption.
- `xs`: X observations.
- `ys`: Y observations.
- `gridSize`: Evaluation grid resolution per axis (>= 8).

Returns: This Figure for chaining.

### `Figure.addPolar`

```up
func Figure.addPolar(label: str, anglesDeg: List<float>, radii: List<float>, color: str) -> Figure
```

Add a polar coordinate curve/marker layer given angles in degrees and non-negative radii.

Parameters:
- `label`: Legend caption.
- `anglesDeg`: Angles in degrees (0 = North/top clockwise, or standard compass).
- `radii`: Non-negative radial magnitudes.
- `color`: Optional hex stroke color.

Returns: This Figure for chaining.

### `Figure.addWindRose`

```up
func Figure.addWindRose(label: str, directions: List<float>, frequencies: List<float>, color: str) -> Figure
```

Add a directional wind rose radial sector chart over compass directions (degrees) and magnitudes.

Parameters:
- `label`: Legend caption (for example speed band "5-10 m/s").
- `directions`: Compass sector angles in degrees (0..360).
- `frequencies`: Non-negative frequency or mean speed per sector.
- `color`: Optional hex fill color.

Returns: This Figure for chaining.

### `Figure.addSankey`

```up
func Figure.addSankey(nodeLabels: List<str>, srcIndices: List<float>, dstIndices: List<float>, flowValues: List<float>) -> Figure
```

Add a multi-column Sankey / Alluvial flow diagram connecting weighted directed links between nodes.

Parameters:
- `nodeLabels`: Ordered node captions.
- `srcIndices`: Source node indices (as floats).
- `dstIndices`: Destination node indices (as floats).
- `flowValues`: Positive flow weights per link.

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

Add a range (dumbbell) interval chart comparing low and high bounds per category.

Parameters:
- `label`: Legend name.
- `cats`: Category names.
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

Add a Natural Earth 50m Robinson vector world choropleth map accepting continent or ISO-A2 country codes.

Parameters:
- `regionCodes`: Continent codes ("NA".."OC") or ISO-A2 country codes ("US", "KR", "JP", ...).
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
- `rows`: Two-dimensional list of cell text strings.

Returns: This Figure for chaining.

### `Figure.addDiff`

```up
func Figure.addDiff(label: str, cats: List<str>, baseline: List<float>, current: List<float>) -> Figure
```

Add a before-vs-after diverging diff comparison chart plotting signed deltas (current - baseline).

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

<a id="chart-facets"></a>
## Subplots & FacetGrid

Multi-panel Subplots and ggplot2-style FacetGrid (facetWrap / facetGrid) containers with shared X/Y domain synchronization.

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
- `shareX: bool`
- `shareY: bool`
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

### `Subplots.setShareX`

```up
func Subplots.setShareX(on: bool) -> Subplots
```

Synchronize the X-axis domain across all panels when true.

Parameters:
- `on`: Share X axis bounds when true.

Returns: This Subplots instance for chaining.

### `Subplots.setShareY`

```up
func Subplots.setShareY(on: bool) -> Subplots
```

Synchronize the Y-axis domain across all panels when true.

Parameters:
- `on`: Share Y axis bounds when true.

Returns: This Subplots instance for chaining.

### `Subplots.addPanel`

```up
func Subplots.addPanel(fig: Figure) -> Subplots
```

Append a Figure panel in row-major order.

Parameters:
- `fig`: Panel Figure instance.

Returns: This Subplots instance for chaining.

### `FacetGrid`

```up
class FacetGrid
```

Small-multiples FacetGrid layout supporting wrapped facets (facetWrap) or 2D row/col grids (facetGrid) with shared axes and strip headers.

Fields:
- `rows: int`
- `cols: int`
- `width: int`
- `height: int`
- `title: str`
- `theme: PlotTheme`
- `shareX: bool`
- `shareY: bool`
- `rowLabels: List<str>`
- `colLabels: List<str>`
- `panels: List<Figure>`

### `FacetGrid.init`

```up
func FacetGrid.init(rows: int, cols: int, width: int, height: int) -> FacetGrid
```

Initialize a FacetGrid container.

Parameters:
- `rows`: Number of facet rows (>= 1).
- `cols`: Number of facet columns (>= 1).
- `width`: Total canvas width in pixels.
- `height`: Total canvas height in pixels.

### `FacetGrid.setTitle`

```up
func FacetGrid.setTitle(t: str) -> FacetGrid
```

Set the overall facet grid title.

Parameters:
- `t`: Title string.

Returns: This FacetGrid for chaining.

### `FacetGrid.setTheme`

```up
func FacetGrid.setTheme(th: PlotTheme) -> FacetGrid
```

Set the shared PlotTheme for the FacetGrid and its facet panels.

Parameters:
- `th`: Theme configuration.

Returns: This FacetGrid for chaining.

### `FacetGrid.setShareX`

```up
func FacetGrid.setShareX(on: bool) -> FacetGrid
```

Synchronize X-axis bounds across all facet panels.

Parameters:
- `on`: Share X domain when true.

Returns: This FacetGrid for chaining.

### `FacetGrid.setShareY`

```up
func FacetGrid.setShareY(on: bool) -> FacetGrid
```

Synchronize Y-axis bounds across all facet panels.

Parameters:
- `on`: Share Y domain when true.

Returns: This FacetGrid for chaining.

### `FacetGrid.addFacet`

```up
func FacetGrid.addFacet(fig: Figure) -> FacetGrid
```

Append a facet panel Figure in row-major order.

Parameters:
- `fig`: Panel Figure instance.

Returns: This FacetGrid for chaining.

### `figure`

```up
func figure() -> Figure
```

Create a new Figure with standard 820x460 dimensions.

Returns: Fresh Figure instance.

```up
import { figure, saveSvg, themeDark } from up.plot
func main() {
    fig = figure().setTitle("Weekly Throughput").setTheme(themeDark()).addArea("Jobs", [1.0, 2.0, 3.0, 4.0], [32.0, 44.0, 51.0, 68.0], "")
    saveSvg("figure.svg", fig)
}
```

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

```up
import { figureSize, saveSubplotsHtml, subplots, themeDark } from up.plot
func main() {
    th = themeDark()
    p1 = figureSize(420, 260).setTitle("Trend").setTheme(th).addLine("A", [1.0, 2.0, 3.0], [10.0, 24.0, 38.0], "")
    p2 = figureSize(420, 260).setTitle("Share").setTheme(th).addBar("B", ["Q1", "Q2"], [40.0, 62.0], "")
    sp = subplots(1, 2, 880, 320).setTitle("Overview").setTheme(th).addPanel(p1).addPanel(p2)
    saveSubplotsHtml("overview.html", sp)
}
```

### `facetWrap`

```up
func facetWrap(panels: List<Figure>, cols: int, width: int, height: int) -> FacetGrid
```

Create a ggplot2-style wrapped small-multiples FacetGrid laying out panels across cols columns with shared axes enabled by default.

Parameters:
- `panels`: List of facet panel Figures.
- `cols`: Number of columns per row (>= 1).
- `width`: Total canvas width in pixels.
- `height`: Total canvas height in pixels.

Returns: Configured FacetGrid instance.

### `facetGrid`

```up
func facetGrid(panels: List<Figure>, rowLabels: List<str>, colLabels: List<str>, width: int, height: int) -> FacetGrid
```

Create a 2D row x column FacetGrid with row and column strip headers and shared axes enabled by default.

Parameters:
- `panels`: Row-major list of facet panel Figures (length = len(rowLabels) * len(colLabels)).
- `rowLabels`: Strip labels for each facet row.
- `colLabels`: Strip labels for each facet column.
- `width`: Total canvas width in pixels.
- `height`: Total canvas height in pixels.

Returns: Configured FacetGrid instance.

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

<a id="svg"></a>
## SVG Renderer & Facet Orchestrator

Top-level vector SVG dispatcher for single figures, synchronized Subplots, and FacetGrid small multiples.

### `renderSvgCartesianBody`

```up
func renderSvgCartesianBody(fig: Figure, sb: StrBuf) -> nil
```

Render all Cartesian series layers, statistical guides, trendlines, custom marks, annotations, and legends inside a PlotFrame.

Parameters:
- `fig`: Figure instance.
- `sb`: Output StrBuf.

### `renderSvgInto`

```up
func renderSvgInto(fig: Figure, sb: StrBuf) -> nil
```

Stream a complete standalone vector SVG for a Figure directly into an existing StrBuf.

Parameters:
- `fig`: Configured Figure instance.
- `sb`: Output StrBuf.

### `renderSvg`

```up
func renderSvg(fig: Figure) -> str
```

Render a Figure into a complete self-contained publication-grade SVG string.

Parameters:
- `fig`: Configured Figure instance.

Returns: Standalone SVG XML string.

### `syncSharedPanelDomains`

```up
func syncSharedPanelDomains(panels: List<Figure>, shareX: bool, shareY: bool) -> nil
```

Synchronize shared X and/or Y domains across a list of subplot or facet panel Figures.

Parameters:
- `panels`: Panel Figure list.
- `shareX`: Apply unified global X domain when true.
- `shareY`: Apply unified global Y domain when true.

### `renderSubplotsSvg`

```up
func renderSubplotsSvg(sp: Subplots) -> str
```

Render a multi-panel Subplots grid into one synchronized SVG document (honoring shareX and shareY).

Parameters:
- `sp`: Configured Subplots container.

Returns: Standalone SVG XML string.

### `renderFacetSvg`

```up
func renderFacetSvg(fg: FacetGrid) -> str
```

Render a FacetGrid (facetWrap / facetGrid) with synchronized shared axes, column strip headers, and row strip labels.

Parameters:
- `fg`: Configured FacetGrid instance.

Returns: Standalone SVG XML string.

<a id="svg-canvas"></a>
## SVG Canvas & Fast Formatters

XML escaping, zero-alloc StrBuf number formatters, accessible SVG headers, Empty Chart state, and NaN-safe curve builders.

### `svgEscape`

```up
func svgEscape(s: str) -> str
```

Escape XML/HTML special characters for safe SVG text and attribute embedding.

Parameters:
- `s`: Raw text string.

Returns: XML-escaped string.

### `svgTruncateLabel`

```up
func svgTruncateLabel(s: str, maxChars: int) -> str
```

Truncate a long axis or category label cleanly with an ASCII ellipsis so SVG text stays within bounds.

Parameters:
- `s`: Raw label string.
- `maxChars`: Maximum ASCII character budget.

Returns: Original string when short enough, or truncated string ending in "...".

### `svgNum`

```up
func svgNum(v: float) -> str
```

Format a screen-space float to 1 decimal place for compact SVG attributes, guarding non-finite values.

Parameters:
- `v`: Numeric coordinate.

Returns: Formatted string with 1 decimal place (or "0.0" for non-finite input).

### `svgCompactMetric`

```up
func svgCompactMetric(v: float) -> str
```

Format a large metric compactly using k/M suffixes (for example 12400 -> "12.4k").

Parameters:
- `v`: Numeric value.

Returns: Compact metric string.

### `svgIsNumericCell`

```up
func svgIsNumericCell(cell: str) -> bool
```

Heuristic check determining whether a table cell string represents a numeric or percentage value for right alignment.

Parameters:
- `cell`: Table cell text.

Returns: True if the cell begins with a sign, digit, or currency symbol.

### `svgAppendInt`

```up
func svgAppendInt(sb: StrBuf, v: int) -> nil
```

Append a signed integer directly to a StrBuf without intermediate string allocations.

Parameters:
- `sb`: Destination StrBuf.
- `v`: Signed integer value.

### `svgAppendNum`

```up
func svgAppendNum(sb: StrBuf, v: float) -> nil
```

Append a float formatted to 1 decimal place directly to a StrBuf without intermediate allocations.

Parameters:
- `sb`: Destination StrBuf.
- `v`: Finite float coordinate.

### `svgAppendNum2`

```up
func svgAppendNum2(sb: StrBuf, v: float) -> nil
```

Append a float formatted to 2 decimal places directly to a StrBuf without intermediate allocations.

Parameters:
- `sb`: Destination StrBuf.
- `v`: Finite float coordinate.

### `svgAppendTick`

```up
func svgAppendTick(sb: StrBuf, v: float) -> nil
```

Append a compact formatted tick value directly to a StrBuf without intermediate allocations.

Parameters:
- `sb`: Destination StrBuf.
- `v`: Numeric value.

### `figureHasData`

```up
func figureHasData(fig: Figure) -> bool
```

Determine whether a Figure contains any plottable data points, boxes, tables, or custom marks.

Parameters:
- `fig`: Figure instance to inspect.

Returns: True when at least one series, box, or custom mark carries data.

### `svgBuildAccessibleDesc`

```up
func svgBuildAccessibleDesc(fig: Figure) -> str
```

Build an accessible natural-language summary string for SVG <desc> and screen-reader announcements.

Parameters:
- `fig`: Figure instance.

Returns: Plain-text description string (escaped by caller).

### `renderSvgEmptyState`

```up
func renderSvgEmptyState(fig: Figure, sb: StrBuf) -> nil
```

Render a clean, flat Empty Chart state when a Figure contains zero data series or zero data points.

Parameters:
- `fig`: Empty Figure instance.
- `sb`: Output StrBuf.

### `svgBuildCurvePath`

```up
func svgBuildCurvePath(pxs: List<float>, pys: List<float>, smooth: bool) -> str
```

Build an SVG path string with optional Catmull-Rom smooth cubic Beziers, breaking cleanly across NaN/Inf gaps.

Parameters:
- `pxs`: Screen-space X coordinates (non-finite values mark gaps).
- `pys`: Screen-space Y coordinates (non-finite values mark gaps).
- `smooth`: Use smooth cubic Bezier splines when true, straight lines when false.

Returns: SVG path "d" command string.

### `svgWriteHeader`

```up
func svgWriteHeader(fig: Figure, sb: StrBuf) -> nil
```

Emit the opening <svg> element, accessibility <title>/<desc>, stylesheet, canvas background, and title/subtitle header.

Parameters:
- `fig`: Figure instance.
- `sb`: Output StrBuf.

<a id="svg-axes"></a>
## Cartesian PlotFrame & Axes

Automatic margin layout, multi-scale projection, tick collision thinning/staggering/rotation, spines, spans, and reference lines.

### `PlotFrame`

```up
class PlotFrame
```

Computed Cartesian plot layout, scale domains, tick arrays, and collision flags for a Figure.

Fields:
- `ml: float`
- `mr: float`
- `mt: float`
- `mb: float`
- `pw: float`
- `ph: float`
- `xMin: float`
- `xMax: float`
- `yMin: float`
- `yMax: float`
- `rMin: float`
- `rMax: float`
- `xTicks: AxisTicks`
- `yTicks: AxisTicks`
- `rTicks: AxisTicks`
- `hasRightAxis: bool`
- `isCategorical: bool`
- `legendWrapped: bool`
- `rotateX: bool`
- `staggerX: bool`
- `xTickStep: int`
- `xLabelMaxChars: int`

### `PlotFrame.init`

```up
func PlotFrame.init(ml: float, mr: float, mt: float, mb: float, pw: float, ph: float, xTicks: AxisTicks, yTicks: AxisTicks, rTicks: AxisTicks) -> PlotFrame
```

Construct a PlotFrame instance.

Parameters:
- `ml`: Left margin in pixels.
- `mr`: Right margin in pixels.
- `mt`: Top margin in pixels.
- `mb`: Bottom margin in pixels.
- `pw`: Plot area width in pixels.
- `ph`: Plot area height in pixels.
- `xTicks`: Computed X AxisTicks.
- `yTicks`: Computed left Y AxisTicks.
- `rTicks`: Computed right Y AxisTicks.

### `frameMapX`

```up
func frameMapX(frame: PlotFrame, fig: Figure, v: float) -> float
```

Map a data-space X value to screen-space X pixel coordinate honoring log, symlog, sqrt, power, datetime, and inverted scales.

Parameters:
- `frame`: Computed PlotFrame.
- `fig`: Parent Figure carrying xScale.
- `v`: Data-space X coordinate.

Returns: Screen-space X coordinate in pixels.

### `frameMapY`

```up
func frameMapY(frame: PlotFrame, fig: Figure, v: float) -> float
```

Map a data-space Y value to screen-space Y pixel coordinate honoring log, symlog, sqrt, power, and inverted scales.

Parameters:
- `frame`: Computed PlotFrame.
- `fig`: Parent Figure carrying yScale.
- `v`: Data-space Y coordinate.

Returns: Screen-space Y coordinate in pixels.

### `frameMapRightY`

```up
func frameMapRightY(frame: PlotFrame, fig: Figure, v: float) -> float
```

Map a secondary right-axis Y value (twinx) to screen-space Y pixel coordinate.

Parameters:
- `frame`: Computed PlotFrame.
- `fig`: Parent Figure carrying rightYScale.
- `v`: Right-axis data value.

Returns: Screen-space Y coordinate in pixels.

### `computeRawDomains`

```up
func computeRawDomains(fig: Figure) -> List<float>
```

Compute raw finite data bounds [xMin, xMax, yMin, yMax, rMin, rMax] across all Cartesian series and boxes.

Parameters:
- `fig`: Figure instance.

Returns: 6-element float list [xMin, xMax, yMin, yMax, rMin, rMax].

### `estimateMaxTickWidth`

```up
func estimateMaxTickWidth(ticks: AxisTicks, spec: ScaleSpec) -> float
```

Estimate the pixel width of the longest formatted tick label on a Y axis so left/right margins never clip text.

Parameters:
- `ticks`: Computed AxisTicks.
- `spec`: Axis ScaleSpec.

Returns: Estimated maximum tick label width in pixels.

### `computePlotFrame`

```up
func computePlotFrame(fig: Figure) -> PlotFrame
```

Compute the complete PlotFrame (automatic margins, ticks, rotation/staggering, and legend wrapping) for a Cartesian Figure.

Parameters:
- `fig`: Figure instance.

Returns: Configured PlotFrame ready for axis and series rendering.

### `renderSvgSpans`

```up
func renderSvgSpans(fig: Figure, frame: PlotFrame, sb: StrBuf) -> nil
```

Render shaded axvspan / axhspan highlight bands inside the plot box.

Parameters:
- `fig`: Figure instance.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgRefLines`

```up
func renderSvgRefLines(fig: Figure, frame: PlotFrame, sb: StrBuf) -> nil
```

Render horizontal (axhline) and vertical (axvline) reference threshold lines.

Parameters:
- `fig`: Figure instance.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgAxes`

```up
func renderSvgAxes(fig: Figure, frame: PlotFrame, sb: StrBuf) -> nil
```

Render the Cartesian plot surface, gridlines, spines, X/Y/Right-Y ticks, spans, reference lines, and axis captions.

Parameters:
- `fig`: Figure instance.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgXTicks`

```up
func renderSvgXTicks(fig: Figure, frame: PlotFrame, sb: StrBuf) -> nil
```

Render categorical or numeric X-axis ticks with automatic rotation, staggering, and collision thinning.

Parameters:
- `fig`: Figure instance.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgAxisCaptions`

```up
func renderSvgAxisCaptions(fig: Figure, frame: PlotFrame, sb: StrBuf) -> nil
```

Render X, left Y, and optional right Y axis title captions clamped safely inside the SVG viewBox.

Parameters:
- `fig`: Figure instance.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

<a id="svg-legend-annot"></a>
## Legends, Annotations & Statistical Overlays

Auto quadrant legend picker, docked legends, collision-repelled annotations and arrow callouts, statistical guides, OLS CI bands, and CustomMarks.

### `pickAutoLegendCorner`

```up
func pickAutoLegendCorner(fig: Figure, frame: PlotFrame) -> str
```

Evaluate data point density across the four quadrants of the plot area and choose the least-crowded inside legend corner.

Parameters:
- `fig`: Figure instance.
- `frame`: Computed PlotFrame.

Returns: Selected corner constant (LEGEND_INSIDE_TR, LEGEND_INSIDE_TL, LEGEND_INSIDE_BR, or LEGEND_INSIDE_BL).

### `renderLegendItem`

```up
func renderLegendItem(fig: Figure, idx: int, lx: float, ly: float, sb: StrBuf) -> nil
```

Render a single horizontal or docked legend strip item with interactive data-series-idx attribute.

Parameters:
- `fig`: Figure instance.
- `idx`: Series index.
- `lx`: Left X pixel coordinate.
- `ly`: Baseline Y pixel coordinate.
- `sb`: Output StrBuf.

### `renderInsideLegend`

```up
func renderInsideLegend(fig: Figure, frame: PlotFrame, corner: str, sb: StrBuf) -> nil
```

Render an inside-corner floating legend card positioned cleanly within the plot box.

Parameters:
- `fig`: Figure instance.
- `frame`: Computed PlotFrame.
- `corner`: Inside corner constant (LEGEND_INSIDE_*).
- `sb`: Output StrBuf.

### `renderSvgLegend`

```up
func renderSvgLegend(fig: Figure, frame: PlotFrame, sb: StrBuf) -> nil
```

Render the interactive Figure legend using automatic non-colliding placement or explicit docking (top, bottom, right, inside-*).

Parameters:
- `fig`: Figure instance.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgAnnotations`

```up
func renderSvgAnnotations(fig: Figure, frame: PlotFrame, sb: StrBuf) -> nil
```

Render collision-repelled focal annotations and arrowed callouts guaranteed to stay inside the SVG viewBox.

Parameters:
- `fig`: Figure instance.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgStatGuidesY`

```up
func renderSvgStatGuidesY(fig: Figure, vals: List<float>, yLo: float, yHi: float, ml: float, mt: float, pw: float, ph: float, sb: StrBuf) -> nil
```

Render vertical-axis statistical guide overlays (min, max, mean, median, +/-1 sigma band) with non-overlapping badges.

Parameters:
- `fig`: Figure instance carrying stat guide flags.
- `vals`: Sample observations along the Y axis.
- `yLo`: Plot Y-axis lower bound.
- `yHi`: Plot Y-axis upper bound.
- `ml`: Plot left pixel coordinate.
- `mt`: Plot top pixel coordinate.
- `pw`: Plot width in pixels.
- `ph`: Plot height in pixels.
- `sb`: Output StrBuf.

### `renderSvgStatGuidesX`

```up
func renderSvgStatGuidesX(fig: Figure, vals: List<float>, xLo: float, xHi: float, ml: float, mt: float, pw: float, ph: float, sb: StrBuf) -> nil
```

Render horizontal-axis statistical guide overlays (min, max, mean, median, +/-1 sigma band) for horizontal bars, ranges, and diffs.

Parameters:
- `fig`: Figure instance.
- `vals`: Sample observations along the X axis.
- `xLo`: Plot X-axis lower bound.
- `xHi`: Plot X-axis upper bound.
- `ml`: Plot left pixel coordinate.
- `mt`: Plot top pixel coordinate.
- `pw`: Plot width in pixels.
- `ph`: Plot height in pixels.
- `sb`: Output StrBuf.

### `renderSvgTrendline`

```up
func renderSvgTrendline(fig: Figure, xs: List<float>, ys: List<float>, frame: PlotFrame, sb: StrBuf) -> nil
```

Render an OLS linear regression trendline with R^2 badge and optional 95% confidence interval band.

Parameters:
- `fig`: Figure instance.
- `xs`: X coordinates.
- `ys`: Y coordinates.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgCustomMarks`

```up
func renderSvgCustomMarks(fig: Figure, ml: float, mt: float, pw: float, ph: float, sb: StrBuf) -> nil
```

Render user-authored CustomMark vector primitives over the plot area.

Parameters:
- `fig`: Figure instance.
- `ml`: Plot left pixel coordinate.
- `mt`: Plot top pixel coordinate.
- `pw`: Plot width in pixels.
- `ph`: Plot height in pixels.
- `sb`: Output StrBuf.

<a id="svg-marks-basic"></a>
## Basic Cartesian SVG Marks

High-throughput vector renderers for line/spline/area/fillBetween, scatter/bubble/strip, bar/stacked bar, histogram, box, and symmetric/asymmetric error bars.

### `renderSvgLineDenseFast`

```up
func renderSvgLineDenseFast(fig: Figure, s: PlotSeries, frame: PlotFrame, sb: StrBuf) -> nil
```

Fast zero-allocation integer-pixel LUT polyline streamer for dense straight linear series (> 4000 finite points).

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries to stream.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgFillBetween`

```up
func renderSvgFillBetween(fig: Figure, s: PlotSeries, frame: PlotFrame, sb: StrBuf) -> nil
```

Render a shaded fillBetween envelope polygon between lower (s.extraA) and upper (s.ys) curves.

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries of kind KIND_FILL_BETWEEN.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgLineOrArea`

```up
func renderSvgLineOrArea(fig: Figure, s: PlotSeries, si: int, frame: PlotFrame, sb: StrBuf) -> nil
```

Render a line, spline, or area series with NaN/Inf gap breaking, optional LTTB downsampling, and vertex dots.

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries of kind KIND_LINE or KIND_AREA.
- `si`: Series index.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgScatterDenseFast`

```up
func renderSvgScatterDenseFast(fig: Figure, s: PlotSeries, frame: PlotFrame, sb: StrBuf) -> nil
```

Fast precomputed integer-pixel LUT scatter streamer for dense linear point clouds (> 2000 finite points).

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries of kind KIND_SCATTER.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgScatterOrBubble`

```up
func renderSvgScatterOrBubble(fig: Figure, s: PlotSeries, si: int, frame: PlotFrame, sb: StrBuf) -> nil
```

Render scatter, variable-radius bubble, or categorical jittered strip/swarm layers.

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries of kind KIND_SCATTER, KIND_BUBBLE, or KIND_STRIP.
- `si`: Series index.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgVerticalBars`

```up
func renderSvgVerticalBars(fig: Figure, frame: PlotFrame, sb: StrBuf) -> nil
```

Render vertical grouped bar or stacked bar series with optional value labels.

Parameters:
- `fig`: Parent Figure.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgHistogram`

```up
func renderSvgHistogram(fig: Figure, s: PlotSeries, frame: PlotFrame, sb: StrBuf) -> nil
```

Render histogram bars aligned to bin edges.

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries of kind KIND_HIST.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgBox`

```up
func renderSvgBox(fig: Figure, frame: PlotFrame, sb: StrBuf) -> nil
```

Render Tukey box plots (IQR boxes, median bar, whiskers, caps, and outlier circles).

Parameters:
- `fig`: Parent Figure carrying fig.boxes.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgErrorBar`

```up
func renderSvgErrorBar(fig: Figure, s: PlotSeries, frame: PlotFrame, sb: StrBuf) -> nil
```

Render symmetric or asymmetric vertical error bars with horizontal end caps and connecting line.

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries of kind KIND_ERRORBAR.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

<a id="svg-marks-matrix"></a>
## Matrix, Pie & Horizontal Bar Marks

Fast 256-entry LUT heatmaps, discrete colorbars, pie/donut charts, and horizontal / stacked-horizontal bar charts.

### `renderSvgDiscreteColorbar`

```up
func renderSvgDiscreteColorbar(fig: Figure, x: float, y: float, h: float, lo: float, hi: float, sb: StrBuf) -> nil
```

Render a flat 5-step discrete colorbar legend on the right side of heatmaps, contours, hexbins, or 2D KDE plots.

Parameters:
- `fig`: Parent Figure carrying theme and colormap.
- `x`: Left X coordinate of the colorbar.
- `y`: Top Y coordinate of the colorbar.
- `h`: Height of the colorbar in pixels.
- `lo`: Minimum scalar value.
- `hi`: Maximum scalar value.
- `sb`: Output StrBuf.

### `renderSvgHeatmap`

```up
func renderSvgHeatmap(fig: Figure, sb: StrBuf) -> nil
```

Render a 2D matrix heatmap with fast 256-entry colormap LUT, optional cell labels, and discrete 5-step colorbar.

Parameters:
- `fig`: Figure instance containing a KIND_HEATMAP series.
- `sb`: Output StrBuf.

### `renderSvgPie`

```up
func renderSvgPie(fig: Figure, sb: StrBuf) -> nil
```

Render a pie or donut chart with share labels and interactive side legend.

Parameters:
- `fig`: Figure instance containing a KIND_PIE series.
- `sb`: Output StrBuf.

### `renderSvgHBar`

```up
func renderSvgHBar(fig: Figure, sb: StrBuf) -> nil
```

Render horizontal bars or horizontal stacked bars with category truncation, direct value labels, and X statistical guides.

Parameters:
- `fig`: Figure instance containing horizontal bar series.
- `sb`: Output StrBuf.

<a id="svg-marks-sci"></a>
## Scientific & Statistical SVG Marks

Vector renderers for Violin+Swarm, Marching Squares Contour/Contourf, 2D Hexbin, 2D KDE, Polar/Wind Rose, Range, and Diff charts.

### `renderSvgViolin`

```up
func renderSvgViolin(fig: Figure, frame: PlotFrame, sb: StrBuf) -> nil
```

Render mirrored KDE violin plots with IQR bar, median dot, and optional beeswarm/strip sample overlay.

Parameters:
- `fig`: Parent Figure.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgContour`

```up
func renderSvgContour(fig: Figure, s: PlotSeries, frame: PlotFrame, sb: StrBuf) -> nil
```

Render Marching Squares contour isolines and optional filled scalar contour cells over a Cartesian frame.

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries of kind KIND_CONTOUR or KIND_CONTOURF.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgHexbin`

```up
func renderSvgHexbin(fig: Figure, s: PlotSeries, frame: PlotFrame, sb: StrBuf) -> nil
```

Render a 2D hexagonal density bin plot using axial hex aggregation and flat colormap fills.

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries of kind KIND_HEXBIN.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgKde2d`

```up
func renderSvgKde2d(fig: Figure, s: PlotSeries, frame: PlotFrame, sb: StrBuf) -> nil
```

Render a 2D Gaussian KDE density plot combining filled density cells with Marching Squares iso-contours.

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries of kind KIND_KDE2D.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgPolarOrWindRose`

```up
func renderSvgPolarOrWindRose(fig: Figure, isWindRose: bool, sb: StrBuf) -> nil
```

Render polar coordinate curves or wind rose radial sector histograms with concentric rings and compass labels.

Parameters:
- `fig`: Figure instance containing KIND_POLAR or KIND_WINDROSE series.
- `isWindRose`: Render filled directional wedges when true, polar polylines when false.
- `sb`: Output StrBuf.

### `renderSvgRange`

```up
func renderSvgRange(fig: Figure, sb: StrBuf) -> nil
```

Render horizontal or vertical range (dumbbell) interval charts with widest-spread focal highlight and stat guides.

Parameters:
- `fig`: Figure instance containing a KIND_RANGE series.
- `sb`: Output StrBuf.

### `renderSvgRangeVertical`

```up
func renderSvgRangeVertical(fig: Figure, s: PlotSeries, lo: float, hi: float, focalIdx: int, allVals: List<float>, sb: StrBuf) -> nil
```

Render vertical range (dumbbell) interval bars when ORIENT_VERTICAL is selected.

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries of kind KIND_RANGE.
- `lo`: Minimum value.
- `hi`: Maximum value.
- `focalIdx`: Index with widest spread.
- `allVals`: Combined endpoint values for statistical guides.
- `sb`: Output StrBuf.

### `renderSvgDiff`

```up
func renderSvgDiff(fig: Figure, sb: StrBuf) -> nil
```

Render vertical or horizontal diverging signed-delta diff charts with net/mean badge and statistical guides.

Parameters:
- `fig`: Figure instance containing a KIND_DIFF series.
- `sb`: Output StrBuf.

<a id="svg-marks-hierarchy"></a>
## Hierarchical, Flow & Executive Marks

Vector renderers for Treemap, Tree, Graph, Sankey/Alluvial flow diagrams, Styled Table, Funnel, Gauge, and Radar charts.

### `advRenderTreemapRange`

```up
func advRenderTreemapRange(fig: Figure, indices: List<int>, start: int, end: int, rx: float, ry: float, rw: float, rh: float, sb: StrBuf) -> nil
```

Recursively partition and render proportional treemap tiles inside rectangle (rx, ry, rw, rh).

Parameters:
- `fig`: Parent Figure.
- `indices`: Sorted index order.
- `start`: Start slice index (inclusive).
- `end`: End slice index (exclusive).
- `rx`: Left X coordinate.
- `ry`: Top Y coordinate.
- `rw`: Width in pixels.
- `rh`: Height in pixels.
- `sb`: Output StrBuf.

### `renderSvgTreemap`

```up
func renderSvgTreemap(fig: Figure, sb: StrBuf) -> nil
```

Render a hierarchical proportional treemap chart.

Parameters:
- `fig`: Figure instance containing a KIND_TREEMAP series.
- `sb`: Output StrBuf.

### `renderSvgTree`

```up
func renderSvgTree(fig: Figure, sb: StrBuf) -> nil
```

Render a hierarchical node-link tree diagram with smooth Bezier branches and pill cards.

Parameters:
- `fig`: Figure instance containing a KIND_TREE series.
- `sb`: Output StrBuf.

### `renderSvgGraph`

```up
func renderSvgGraph(fig: Figure, sb: StrBuf) -> nil
```

Render a node-link network graph diagram with curved edges and labeled pill nodes.

Parameters:
- `fig`: Figure instance containing a KIND_GRAPH series.
- `sb`: Output StrBuf.

### `renderSvgSankey`

```up
func renderSvgSankey(fig: Figure, sb: StrBuf) -> nil
```

Render a multi-column Sankey / Alluvial flow diagram with proportional vertical nodes and cubic Bezier flow ribbons.

Parameters:
- `fig`: Figure instance containing a KIND_SANKEY series.
- `sb`: Output StrBuf.

### `renderSvgTable`

```up
func renderSvgTable(fig: Figure, sb: StrBuf) -> nil
```

Render a publication-grade styled data table with smart numeric right-alignment and semantic delta coloring.

Parameters:
- `fig`: Figure instance containing a KIND_TABLE series.
- `sb`: Output StrBuf.

### `renderSvgFunnel`

```up
func renderSvgFunnel(fig: Figure, sb: StrBuf) -> nil
```

Render an executive conversion funnel (flow columns for <= 6 stages, compact horizontal bars for 7+ stages).

Parameters:
- `fig`: Figure instance containing a KIND_FUNNEL series.
- `sb`: Output StrBuf.

### `renderSvgGauge`

```up
func renderSvgGauge(fig: Figure, sb: StrBuf) -> nil
```

Render a radial semi-circular KPI gauge with progress arc and target marker.

Parameters:
- `fig`: Figure instance containing a KIND_GAUGE series.
- `sb`: Output StrBuf.

### `renderSvgRadar`

```up
func renderSvgRadar(fig: Figure, sb: StrBuf) -> nil
```

Render a polar radar / spider polygon chart over shared radial axes.

Parameters:
- `fig`: Figure instance containing KIND_RADAR series.
- `sb`: Output StrBuf.

<a id="svg-marks-geo-fin"></a>
## Geographic & Financial Marks

Vector renderers for Natural Earth 50m Robinson WorldMap, OHLC Candlestick, Stock+Volume, and Waterfall charts.

### `worldLookupCodeIndex`

```up
func worldLookupCodeIndex(codes: List<str>, vals: List<float>, iso: str, region: str) -> int
```

Look up the scalar metric value mapped to a country ISO-A2 code or parent continent code.

Parameters:
- `codes`: Input region or ISO-A2 code list.
- `vals`: Corresponding scalar values.
- `iso`: Country ISO-A2 code (for example "US" or "KR").
- `region`: Parent continent code ("NA", "SA", "EU", "AF", "AS", or "OC").

Returns: Matched index in codes, or -1 if unmatched.

### `renderSvgWorldMap`

```up
func renderSvgWorldMap(fig: Figure, sb: StrBuf) -> nil
```

Render the Natural Earth 50m Robinson vector world choropleth map supporting both 6 continent codes and 174 ISO-A2 country codes.

Parameters:
- `fig`: Figure instance containing a KIND_WORLDMAP series.
- `sb`: Output StrBuf.

### `renderSvgCandlestick`

```up
func renderSvgCandlestick(fig: Figure, s: PlotSeries, frame: PlotFrame, sb: StrBuf) -> nil
```

Render financial OHLC candlesticks inside a Cartesian PlotFrame.

Parameters:
- `fig`: Parent Figure.
- `s`: PlotSeries of kind KIND_CANDLE.
- `frame`: Computed PlotFrame.
- `sb`: Output StrBuf.

### `renderSvgStock`

```up
func renderSvgStock(fig: Figure, sb: StrBuf) -> nil
```

Render a combined OHLC stock candlestick + trading volume dual-panel chart.

Parameters:
- `fig`: Figure instance containing a KIND_STOCK series.
- `sb`: Output StrBuf.

### `renderSvgWaterfall`

```up
func renderSvgWaterfall(fig: Figure, sb: StrBuf) -> nil
```

Render a cumulative financial waterfall chart with connector lines and positive/negative delta coloring.

Parameters:
- `fig`: Figure instance containing a KIND_WATERFALL series.
- `sb`: Output StrBuf.

<a id="advanced"></a>
## Advanced Renderer Facade

Backward-compatible facade re-exporting scientific, hierarchical, geographic, financial, and annotation SVG renderers.

### `advEscape`

```up
func advEscape(s: str) -> str
```

Escape XML special characters (alias for svgEscape).

Parameters:
- `s`: Raw text string.

Returns: XML-escaped string.

### `advNum`

```up
func advNum(v: float) -> str
```

Format a screen-space float to 1 decimal place (alias for svgNum).

Parameters:
- `v`: Numeric coordinate.

Returns: Formatted coordinate string.

### `advCompactMetric`

```up
func advCompactMetric(v: float) -> str
```

Format a large metric compactly using k/M suffixes (alias for svgCompactMetric).

Parameters:
- `v`: Numeric value.

Returns: Compact metric string.

### `advIsNumericCell`

```up
func advIsNumericCell(cell: str) -> bool
```

Heuristic check determining whether a table cell string is numeric (alias for svgIsNumericCell).

Parameters:
- `cell`: Table cell text.

Returns: True when cell is numeric.

<a id="export"></a>
## Exporters & Interactive Embeds

Disk SVG/PNG/High-DPI PNG/PDF/HTML/Embed exporters, interactive zoom/pan/crosshair/keyboard-nav embeds, show(), upterm OSC 7770, and upnote JSON.

### `pngComputeBounds`

```up
func pngComputeBounds(fig: Figure) -> List<float>
```

Compute raster domain bounds [xMin, xMax, yMin, yMax] for fast PNG rendering.

Parameters:
- `fig`: Figure instance.

Returns: 4-element float list [xMin, xMax, yMin, yMax].

### `renderPngDpi`

```up
func renderPngDpi(fig: Figure, scale: int) -> Bytes
```

Rasterize a Figure at an integer pixel scale factor (1 = @1x, 2 = @2x, 3 = @3x) into a lossless RFC 2083 PNG.

Parameters:
- `fig`: Configured Figure instance.
- `scale`: Integer DPI scale multiplier clamped to [1, 4].

Returns: Valid PNG image bytes with scaled dimensions (width*scale x height*scale).

### `pngDrawSeries`

```up
func pngDrawSeries(fig: Figure, si: int, canvas: IndexedCanvas, isHBar: bool, sc: int, ml: int, mt: int, pw: int, ph: int, xMin: float, xMax: float, yMin: float, yMax: float, invX: float, invY: float, xOffBase: float, yOffBase: float, cAxis: int) -> nil
```

Draw a single PlotSeries onto an IndexedCanvas at integer DPI scale sc.

Parameters:
- `fig`: Parent Figure.
- `si`: Series index.
- `canvas`: Target IndexedCanvas.
- `isHBar`: True for horizontal bars.
- `sc`: DPI scale multiplier.
- `ml`: Left margin pixels.
- `mt`: Top margin pixels.
- `pw`: Plot width pixels.
- `ph`: Plot height pixels.
- `xMin`: Lower X domain bound.
- `xMax`: Upper X domain bound.
- `yMin`: Lower Y domain bound.
- `yMax`: Upper Y domain bound.
- `invX`: X scale factor.
- `invY`: Y scale factor.
- `xOffBase`: Precomputed X offset.
- `yOffBase`: Precomputed Y offset.
- `cAxis`: Axis color palette index.

### `renderPng`

```up
func renderPng(fig: Figure) -> Bytes
```

Rasterize a Figure at 1x resolution onto a lossless palette-indexed framebuffer and encode as RFC 2083 PNG.

Parameters:
- `fig`: Configured Figure instance.

Returns: Valid PNG image bytes.

### `saveSvg`

```up
func saveSvg(outPath: str, fig: Figure) -> nil
```

Save a Figure as a vector SVG file.

Parameters:
- `outPath`: Output .svg path.
- `fig`: Figure to export.

```up
import { figure, saveSvg, themeDark } from up.plot
func main() {
    fig = figure().setTitle("Latency Scatter").setTheme(themeDark()).addScatter("Runs", [1.0, 2.0, 3.0, 4.0], [12.0, 18.0, 15.0, 24.0], "").setTrendline(true)
    saveSvg("scatter.svg", fig)
}
```

### `savePng`

```up
func savePng(outPath: str, fig: Figure) -> nil
```

Save a Figure as a raster PNG file at @1x resolution.

Parameters:
- `outPath`: Output .png path.
- `fig`: Figure to export.

### `savePngDpi`

```up
func savePngDpi(outPath: str, fig: Figure, scale: int) -> nil
```

Save a Figure as a high-DPI (@2x / @3x) raster PNG file.

Parameters:
- `outPath`: Output .png path.
- `fig`: Figure to export.
- `scale`: Integer DPI scale multiplier (2 for @2x, 3 for @3x).

```up
import { figure, savePngDpi, themeDark } from up.plot
func main() {
    fig = figure().setTitle("Retina PNG").setTheme(themeDark()).addBar("Score", ["A", "B", "C"], [42.0, 68.0, 85.0], "")
    savePngDpi("chart_2x.png", fig, 2)
}
```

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

Serialize Figure series metadata and finite coordinates as compact JSON for interactive HTML viewers.

Parameters:
- `fig`: Figure instance.

Returns: JSON array string of series objects.

### `buildEmbedControlsJs`

```up
func buildEmbedControlsJs(fig: Figure, dataJson: str) -> str
```

Build the toolbar export and zoom/pan controller JS block for interactive HTML embeds.

Parameters:
- `fig`: Figure instance.
- `dataJson`: Pre-serialized JSON series data.

Returns: JavaScript fragment string.

### `buildEmbedScript`

```up
func buildEmbedScript(fig: Figure, dataJson: str) -> str
```

Build the client-side interactive JavaScript controller (Zoom/Pan, Crosshair Snap, Legend Toggle, Keyboard Point Navigation, SVG/PNG/CSV Download).

Parameters:
- `fig`: Figure instance.
- `dataJson`: Pre-serialized JSON series data.

Returns: Inline script tag string.

### `renderEmbed`

```up
func renderEmbed(fig: Figure) -> str
```

Render a self-contained, drop-in interactive HTML embed widget with zoom/pan, crosshair snap, legend toggling, keyboard point navigation, and SVG/PNG/CSV export.

Parameters:
- `fig`: Figure to embed.

Returns: Embeddable HTML fragment string (zero external dependencies).

### `saveEmbed`

```up
func saveEmbed(outPath: str, fig: Figure) -> nil
```

Save a self-contained interactive HTML embed snippet for web pages or docs.

Parameters:
- `outPath`: Output .html path.
- `fig`: Figure to export.

```up
import { figure, saveEmbed, themeDark } from up.plot
func main() {
    fig = figure().setTitle("Interactive Funnel").setTheme(themeDark()).addFunnel(["Visit", "Install", "Build"], [1000.0, 520.0, 310.0])
    saveEmbed("funnel_embed.html", fig)
}
```

### `renderHtml`

```up
func renderHtml(fig: Figure) -> str
```

Render a Figure as a standalone interactive HTML document.

Parameters:
- `fig`: Figure to export.

Returns: Standalone interactive HTML document string.

### `saveHtml`

```up
func saveHtml(outPath: str, fig: Figure) -> nil
```

Save a Figure as a standalone interactive HTML file.

Parameters:
- `outPath`: Output .html path.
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
func saveSubplotsHtml(outPath: str, sp: Subplots) -> nil
```

Save a multi-panel Subplots grid as a standalone interactive HTML file.

Parameters:
- `outPath`: Output .html path.
- `sp`: Subplots container to export.

### `renderFacetHtml`

```up
func renderFacetHtml(fg: FacetGrid) -> str
```

Render a FacetGrid as a standalone HTML document.

Parameters:
- `fg`: FacetGrid container to export.

Returns: Standalone HTML document string.

### `saveFacetHtml`

```up
func saveFacetHtml(outPath: str, fg: FacetGrid) -> nil
```

Save a FacetGrid as a standalone HTML file.

Parameters:
- `outPath`: Output .html path.
- `fg`: FacetGrid container to export.

### `toUpnotePlotJson`

```up
func toUpnotePlotJson(fig: Figure) -> str
```

Serialize a Figure into the rich MIME envelope consumed by upnote and upterm notebooks.

Parameters:
- `fig`: Figure instance.

Returns: JSON string representing an application/vnd.up.plot+json payload.

### `encodeUptermRichPlot`

```up
func encodeUptermRichPlot(fig: Figure) -> str
```

Encode a Figure as an upterm OSC 7770 rich-output protocol sequence.

Parameters:
- `fig`: Figure instance.

Returns: OSC 7770 terminal escape sequence.

### `renderTerminal`

```up
func renderTerminal(fig: Figure, mode: str) -> str
```

Render a Figure for inline terminal display (upterm OSC 7770, iTerm2 OSC 1337, Kitty Graphics, or Unicode Braille).

Parameters:
- `fig`: Figure to render.
- `mode`: Terminal mode: "auto", "upterm", "osc1337", "iterm2", "kitty", or "braille".

Returns: Terminal-ready string.

### `show`

```up
func show(fig: Figure) -> str
```

Display a Figure interactively in the active environment (upnote embed, upterm rich view, or standalone HTML file).

Parameters:
- `fig`: Figure to display.

Returns: Descriptor of the emitted channel ("upnote", "upterm") or saved HTML file path.
