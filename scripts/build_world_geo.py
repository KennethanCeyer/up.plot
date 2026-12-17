#!/usr/bin/env python3
"""
Generate high-precision Natural Earth 50m Robinson-projected vector world map data
for both native `up.plot` (`src/world_data.up`) and the website (`website/src/data/worldGeo.upx`).

Source geometry:
  - Natural Earth 50m Admin 0 Countries via TopoJSON (`world-atlas@2/countries-50m.json`, Public Domain)
  - Country ISO-A2 & Continent metadata from Natural Earth 50m (`ne_50m_admin_0_countries.geojson`)

Because simplification runs once per shared TopoJSON arc before ring assembly,
all adjacent international borders match vertex-for-vertex with zero gaps or slivers.
"""
import json
import math
import os
import urllib.request

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPO_CACHE = "/tmp/countries-50m.topo.json"
NE50_CACHE = "/tmp/ne_50m.geojson"

TOPO_URL = "https://cdn.jsdelivr.net/npm/world-atlas@2/countries-50m.json"
NE50_URL = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson"

# Exact Robinson projection lookup table (every 5 degrees latitude, 0..90)
ROB_X = [
    1.0000, 0.9986, 0.9954, 0.9900, 0.9822, 0.9730, 0.9600, 0.9427, 0.9216,
    0.8962, 0.8679, 0.8350, 0.7986, 0.7597, 0.7186, 0.6732, 0.6213, 0.5722, 0.5322,
]
ROB_Y = [
    0.0000, 0.0620, 0.1240, 0.1860, 0.2480, 0.3100, 0.3720, 0.4340, 0.4958,
    0.5571, 0.6176, 0.6769, 0.7346, 0.7903, 0.8435, 0.8936, 0.9394, 0.9761, 1.0000,
]

CONT_TO_CODE = {
    "North America": "NA",
    "South America": "SA",
    "Europe": "EU",
    "Africa": "AF",
    "Asia": "AS",
    "Oceania": "OC",
}

LAT_MIN = -58.0
LAT_MAX = 84.0


def fetch_cached(url, path):
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "up.plot-geo-builder/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            with open(path, "wb") as fh:
                fh.write(resp.read())
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def robinson(lon, lat):
    lat = max(-90.0, min(90.0, lat))
    lon = max(-180.0, min(180.0, lon))
    alat = abs(lat)
    idx = min(17, int(alat // 5.0))
    frac = (alat - idx * 5.0) / 5.0
    plen = ROB_X[idx] + (ROB_X[idx + 1] - ROB_X[idx]) * frac
    pdfe = ROB_Y[idx] + (ROB_Y[idx + 1] - ROB_Y[idx]) * frac
    return 0.8487 * math.radians(lon) * plen, 1.3523 * pdfe * (1.0 if lat >= 0 else -1.0)


def build_projector():
    xs = [robinson(lon, lat)[0] for lon in (-180.0, 180.0) for lat in range(-58, 85, 2)]
    ys = [robinson(lon, lat)[1] for lon in (-180.0, 180.0) for lat in range(-58, 85, 2)]
    rob_w = max(xs) - min(xs)
    rob_h = max(ys) - min(ys)
    avail_w = 744.0
    avail_h = 336.0
    scale = min(avail_w / rob_w, avail_h / rob_h)
    cx = 410.0
    cy = 66.0 + (avail_h - rob_h * scale) * 0.5 + max(ys) * scale

    def proj(lon, lat):
        rx, ry = robinson(lon, lat)
        return cx + rx * scale, cy - ry * scale

    return proj


def rdp(pts, eps):
    if len(pts) <= 2:
        return pts
    dmax, idx = 0.0, 0
    x1, y1 = pts[0]
    x2, y2 = pts[-1]
    dx, dy = x2 - x1, y2 - y1
    denom = math.hypot(dx, dy)
    for i in range(1, len(pts) - 1):
        px, py = pts[i]
        d = (
            math.hypot(px - x1, py - y1)
            if denom < 1e-9
            else abs(dy * px - dx * py + x2 * y1 - y2 * x1) / denom
        )
        if d > dmax:
            dmax, idx = d, i
    if dmax > eps:
        return rdp(pts[: idx + 1], eps)[:-1] + rdp(pts[idx:], eps)
    return [pts[0], pts[-1]]


def poly_area(pts):
    a = 0.0
    n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        a += x1 * y2 - x2 * y1
    return abs(a) * 0.5


def poly_centroid(pts):
    """Area-weighted polygon centroid."""
    a = 0.0
    cx = 0.0
    cy = 0.0
    n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        cross = x1 * y2 - x2 * y1
        a += cross
        cx += (x1 + x2) * cross
        cy += (y1 + y2) * cross
    if abs(a) < 1e-9:
        return sum(p[0] for p in pts) / max(1, n), sum(p[1] for p in pts) / max(1, n)
    return cx / (3.0 * a), cy / (3.0 * a)


def fmt_rel_path(pts):
    """Compact relative SVG path with 0.1px precision."""
    x0, y0 = round(pts[0][0], 1), round(pts[0][1], 1)
    out = [f"M{x0:g},{y0:g}"]
    px, py = x0, y0
    for x, y in pts[1:]:
        nx, ny = round(x, 1), round(y, 1)
        dx, dy = round(nx - px, 1), round(ny - py, 1)
        if dx == 0 and dy == 0:
            continue
        out.append(f"l{dx:g},{dy:g}")
        px, py = nx, ny
    if len(out) < 3:
        return ""
    out.append("z")
    return "".join(out)


def split_antimeridian_ring(lonlat_ring):
    """Split a closed lon/lat ring that crosses +/-180 into clean East (>=0) and West (<0) rings."""
    east = []
    west = []
    n = len(lonlat_ring)
    if n < 3:
        return []
    # Remove duplicate closing point if present
    pts = list(lonlat_ring)
    if abs(pts[0][0] - pts[-1][0]) < 1e-6 and abs(pts[0][1] - pts[-1][1]) < 1e-6:
        pts = pts[:-1]
    n = len(pts)
    for i in range(n):
        lon1, lat1 = pts[i]
        lon2, lat2 = pts[(i + 1) % n]
        if lon1 >= 0:
            east.append((lon1, lat1))
        else:
            west.append((lon1, lat1))
        if abs(lon2 - lon1) > 180.0:
            # Interpolate crossing latitude at +/-180
            d1 = (180.0 - lon1) if lon1 >= 0 else (lon1 + 180.0)
            d2 = (180.0 - lon2) if lon2 >= 0 else (lon2 + 180.0)
            t = d1 / max(1e-9, d1 + d2)
            lat_c = lat1 + (lat2 - lat1) * t
            if lon1 >= 0:
                east.append((180.0, lat_c))
                west.append((-180.0, lat_c))
            else:
                west.append((-180.0, lat_c))
                east.append((180.0, lat_c))
    res = []
    if len(east) >= 3:
        res.append(east)
    if len(west) >= 3:
        res.append(west)
    return res


def esc_up(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def main():
    topo = fetch_cached(TOPO_URL, TOPO_CACHE)
    ne50 = fetch_cached(NE50_URL, NE50_CACHE)
    proj = build_projector()

    # Metadata lookup from Natural Earth 50m
    by_n3 = {}
    by_name = {}
    for feat in ne50["features"]:
        p = feat["properties"]
        cont = CONT_TO_CODE.get(p.get("CONTINENT", ""), "")
        iso2 = p.get("ISO_A2_EH", "")
        if not iso2 or iso2 == "-99":
            iso2 = p.get("ISO_A2", "")
        name = p.get("NAME", "")
        if name == "Somaliland":
            iso2, cont = "SO", "AF"
        elif name == "N. Cyprus":
            iso2, cont = "CY", "AS"
        elif name == "Kosovo":
            iso2, cont = "XK", "EU"
        elif name == "Norway":
            iso2, cont = "NO", "EU"
        elif name == "France":
            iso2, cont = "FR", "EU"
        elif name == "Taiwan":
            iso2, cont = "TW", "AS"
        n3 = str(p.get("ISO_N3", "")).zfill(3) if p.get("ISO_N3") not in (None, "-99", "") else ""
        if n3 and (n3 not in by_n3 or p.get("TYPE") in ("Sovereign country", "Country")):
            by_n3[n3] = (iso2, cont, name)
        by_name[name.lower()] = (iso2, cont, name)
        for k in ("ADMIN", "NAME_LONG", "FORMAL_EN", "BRK_NAME", "SOVEREIGNT"):
            v = p.get(k)
            if v and v.lower() not in by_name:
                by_name[v.lower()] = (iso2, cont, name)

    # Decode TopoJSON arcs in lon/lat AND project/simplify topological arcs once
    sx, sy = topo["transform"]["scale"]
    tx, ty = topo["transform"]["translate"]
    raw_arcs = []
    proj_arcs = []
    for arc in topo["arcs"]:
        x, y = 0, 0
        ll = []
        for dx, dy in arc:
            x += dx
            y += dy
            ll.append((x * sx + tx, y * sy + ty))
        raw_arcs.append(ll)
        proj_arcs.append(rdp([proj(lon, lat) for lon, lat in ll], 0.35))

    def assemble_proj_ring(arc_indices):
        ring = []
        for idx in arc_indices:
            pts = proj_arcs[idx] if idx >= 0 else list(reversed(proj_arcs[~idx]))
            ring.extend(pts[1:] if ring else pts)
        return ring

    def assemble_raw_ring(arc_indices):
        ring = []
        for idx in arc_indices:
            pts = raw_arcs[idx] if idx >= 0 else list(reversed(raw_arcs[~idx]))
            ring.extend(pts[1:] if ring else pts)
        return ring

    def has_lon_jump(ll_ring):
        for i in range(len(ll_ring)):
            if abs(ll_ring[i][0] - ll_ring[(i + 1) % len(ll_ring)][0]) > 180.0:
                return True
        return False

    countries = []
    # Merge duplicates by ISO (e.g. Somaliland + Somalia -> SO, N. Cyprus + Cyprus -> CY)
    by_iso = {}

    def add_country_poly(iso2, region, name, pts):
        area = poly_area(pts)
        if area < 1.0:
            return
        d = fmt_rel_path(pts)
        if not d:
            return
        cx, cy = poly_centroid(pts)
        if iso2 not in by_iso:
            by_iso[iso2] = {
                "iso": iso2,
                "region": region,
                "name": name,
                "paths": [],
                "best_area": -1.0,
                "cx": cx,
                "cy": cy,
            }
        rec = by_iso[iso2]
        rec["paths"].append(d)
        if area > rec["best_area"]:
            rec["best_area"] = area
            rec["name"] = name
            rec["cx"] = cx
            rec["cy"] = cy

    for geom in topo["objects"]["countries"]["geometries"]:
        gid = str(geom.get("id", "")).zfill(3) if geom.get("id") is not None else ""
        gname = geom.get("properties", {}).get("name", "")
        if gname in ("Antarctica", "Fr. S. Antarctic Lands"):
            continue
        meta = by_n3.get(gid) or by_name.get(gname.lower())
        if not meta:
            continue
        iso2, region, cname = meta
        if not region or not iso2 or iso2 == "-99":
            continue

        polys = [geom["arcs"]] if geom["type"] == "Polygon" else geom["arcs"]
        for poly in polys:
            outer_arcs = poly[0]
            ll_ring = assemble_raw_ring(outer_arcs)
            # Split French Guiana (in South America) from Metropolitan France
            target_iso, target_region, target_name = iso2, region, cname
            if iso2 == "FR":
                avg_lon = sum(p[0] for p in ll_ring) / max(1, len(ll_ring))
                if avg_lon < -30.0:
                    target_iso, target_region, target_name = "GF", "SA", "French Guiana"

            if has_lon_jump(ll_ring):
                for sub_ll in split_antimeridian_ring(ll_ring):
                    sub_proj = rdp([proj(lon, lat) for lon, lat in sub_ll], 0.35)
                    if len(sub_proj) >= 3:
                        add_country_poly(target_iso, target_region, target_name, sub_proj)
            else:
                ring_pts = assemble_proj_ring(outer_arcs)
                if len(ring_pts) >= 4 and math.hypot(ring_pts[0][0] - ring_pts[-1][0], ring_pts[0][1] - ring_pts[-1][1]) < 0.05:
                    ring_pts = ring_pts[:-1]
                if len(ring_pts) >= 3:
                    add_country_poly(target_iso, target_region, target_name, ring_pts)

    # Sort deterministically by region then ISO code
    region_order = {"NA": 0, "SA": 1, "EU": 2, "AF": 3, "AS": 4, "OC": 5}
    countries = sorted(by_iso.values(), key=lambda r: (region_order.get(r["region"], 9), r["iso"]))

    # Exact Robinson globe outline (-180..+180, LAT_MIN..LAT_MAX)
    globe_pts = []
    for lat in range(int(LAT_MIN), int(LAT_MAX) + 1, 4):
        globe_pts.append(proj(180.0, float(lat)))
    for lat in range(int(LAT_MAX), int(LAT_MIN) - 1, -4):
        globe_pts.append(proj(-180.0, float(lat)))
    globe_d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in globe_pts) + " Z"

    # Meridians (-120, -60, 0, 60, 120)
    meridians = []
    for lon in (-120.0, -60.0, 0.0, 60.0, 120.0):
        mpts = [proj(lon, float(lat)) for lat in range(int(LAT_MIN), int(LAT_MAX) + 1, 6)]
        meridians.append("M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in mpts))

    # Parallels (-30, 0, 30, 60)
    parallels = []
    for lat in (-30.0, 0.0, 30.0, 60.0):
        x1, y1 = proj(-180.0, lat)
        x2, y2 = proj(180.0, lat)
        parallels.append((round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), lat == 0.0))

    total_path_bytes = sum(len("".join(c["paths"])) for c in countries)
    print(f"[world_geo] Built {len(countries)} countries, total SVG path bytes = {total_path_bytes:,}")

    # 1. Write src/world_data.up
    up_lines = [
        "# up.plot.world_data: Natural Earth 50m Robinson-projected vector world map geometry (Public Domain)",
        "# Auto-generated by scripts/build_world_geo.py from world-atlas@2/countries-50m.json.",
        "",
        "## Return the exact Robinson-projected ocean globe silhouette SVG path for the 820x460 base map canvas.",
        "##",
        "## @return Closed SVG path string for the Robinson globe outline.",
        "func worldGlobePath() -> str {",
        f'    return "{globe_d}"',
        "}",
        "",
        "## Return Robinson-projected meridian graticule SVG paths (-120, -60, 0, 60, 120 deg).",
        "##",
        "## @return List of SVG path strings for major meridians.",
        "func worldMeridianPaths() -> List<str> {",
        "    return [",
    ]
    for i, m in enumerate(meridians):
        comma = "," if i + 1 < len(meridians) else ""
        up_lines.append(f'        "{m}"{comma}')
    up_lines += [
        "    ]",
        "}",
        "",
        "## Return Robinson-projected parallel graticule line endpoints [x1, y, x2] for -30, 0, +30, +60 deg.",
        "##",
        "## @return Flat list of [x1, y, x2] triples for the four major latitude parallels.",
        "func worldParallelCoords() -> List<float> {",
        "    return [",
    ]
    for i, (x1, y1, x2, y2, _) in enumerate(parallels):
        comma = "," if i + 1 < len(parallels) else ""
        up_lines.append(f"        {x1}, {y1}, {x2}{comma}")
    up_lines += [
        "    ]",
        "}",
        "",
        "## Return ISO 3166-1 alpha-2 country codes for all embedded Natural Earth 50m world polygons.",
        "##",
        "## @return Parallel list of 2-letter ISO country codes.",
        "func worldCountryIsos() -> List<str> {",
        "    return [" + ", ".join(f'"{c["iso"]}"' for c in countries) + "]",
        "}",
        "",
        "## Return continent region codes (NA, SA, EU, AF, AS, OC) parallel to worldCountryIsos().",
        "##",
        "## @return Parallel list of 2-letter region codes.",
        "func worldCountryRegions() -> List<str> {",
        "    return [" + ", ".join(f'"{c["region"]}"' for c in countries) + "]",
        "}",
        "",
        "## Return human-readable English country names parallel to worldCountryIsos().",
        "##",
        "## @return Parallel list of country names.",
        "func worldCountryNames() -> List<str> {",
        "    return [" + ", ".join(f'"{esc_up(c["name"])}"' for c in countries) + "]",
        "}",
        "",
        "## Return Robinson-projected Natural Earth 50m SVG path strings parallel to worldCountryIsos().",
        "##",
        "## @return Parallel list of compact relative SVG path strings.",
        "func worldCountryPaths() -> List<str> {",
        "    return [",
    ]
    for i, c in enumerate(countries):
        comma = "," if i + 1 < len(countries) else ""
        d = "".join(c["paths"])
        up_lines.append(f'        "{d}"{comma}')
    up_lines += [
        "    ]",
        "}",
        "",
        "## Return country visual centroid X coordinates (820x460 canvas) parallel to worldCountryIsos().",
        "##",
        "## @return Parallel list of centroid X coordinates.",
        "func worldCountryCentersX() -> List<float> {",
        "    return [" + ", ".join(f'{c["cx"]:.1f}' for c in countries) + "]",
        "}",
        "",
        "## Return country visual centroid Y coordinates (820x460 canvas) parallel to worldCountryIsos().",
        "##",
        "## @return Parallel list of centroid Y coordinates.",
        "func worldCountryCentersY() -> List<float> {",
        "    return [" + ", ".join(f'{c["cy"]:.1f}' for c in countries) + "]",
        "}",
        "",
    ]

    up_path = os.path.join(REPO_ROOT, "src", "world_data.up")
    with open(up_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(up_lines))
    print(f"[world_geo] Wrote {up_path} ({os.path.getsize(up_path):,} bytes)")

    # 2. Write website/src/data/worldGeo.upx
    region_centers = {
        "NA": {"name": "North America", "lx": 208, "ly": 152},
        "SA": {"name": "South America", "lx": 292, "ly": 294},
        "EU": {"name": "Europe", "lx": 442, "ly": 134},
        "AF": {"name": "Africa", "lx": 446, "ly": 244},
        "AS": {"name": "Asia", "lx": 584, "ly": 176},
        "OC": {"name": "Oceania", "lx": 674, "ly": 324},
    }
    web_countries = [
        {
            "iso": c["iso"],
            "region": c["region"],
            "name": c["name"],
            "cx": round(c["cx"], 1),
            "cy": round(c["cy"], 1),
            "d": "".join(c["paths"]),
        }
        for c in countries
    ]
    web_regions = [
        {"code": code, "name": info["name"], "lx": info["lx"], "ly": info["ly"]}
        for code, info in region_centers.items()
    ]
    web_parallels = [
        {"x1": x1, "y": y1, "x2": x2, "equator": eq}
        for (x1, y1, x2, _, eq) in parallels
    ]

    upx_text = "\n".join([
        "// Auto-generated by scripts/build_world_geo.py from Natural Earth 50m (world-atlas@2/countries-50m.json).",
        f"export const WORLD_GLOBE_D = {json.dumps(globe_d)}",
        f"export const WORLD_MERIDIANS = {json.dumps(meridians)}",
        f"export const WORLD_PARALLELS = {json.dumps(web_parallels)}",
        f"export const WORLD_REGIONS = {json.dumps(web_regions)}",
        f"export const WORLD_COUNTRIES = {json.dumps(web_countries, separators=(',', ':'))}",
        "",
    ])
    upx_path = os.path.join(REPO_ROOT, "website", "src", "data", "worldGeo.upx")
    with open(upx_path, "w", encoding="utf-8") as fh:
        fh.write(upx_text)
    print(f"[world_geo] Wrote {upx_path} ({os.path.getsize(upx_path):,} bytes)")


if __name__ == "__main__":
    main()
