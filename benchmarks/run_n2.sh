#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."
PYTHON_BIN="${BENCH_PYTHON:-python3}"

echo "=== up.plot Fair Benchmark Setup ==="

# Install fontconfig/freetype (for Rust plotters) and headless Chromium libs (for Plotly + Kaleido) on Linux
if command -v apt-get >/dev/null 2>&1 && command -v sudo >/dev/null 2>&1; then
  sudo apt-get update -qq || true
  sudo apt-get install -y -qq \
    libfontconfig1-dev libfreetype6-dev fonts-dejavu-core \
    libnss3 libnspr4 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 \
    libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 \
    libgbm1 libasound2t64 libxshmfence1 libpango-1.0-0 libcairo2 || true
fi

# Ensure Kaleido has a working headless browser before timing starts
echo "Verifying Plotly + Kaleido static SVG/PNG backend..."
"$PYTHON_BIN" - <<'PY_KALEIDO'
import plotly, kaleido
import plotly.graph_objects as go
print(f"plotly={plotly.__version__}, kaleido={getattr(kaleido, '__version__', 'unknown')}", flush=True)
fig = go.Figure(go.Scatter(x=[0, 1], y=[0, 1]))
try:
    b = fig.to_image(format="svg", width=200, height=100)
    assert b"<svg" in b
    print("Kaleido SVG probe succeeded directly.", flush=True)
except Exception as e:
    print(f"Kaleido initial probe failed ({e}); provisioning headless Chromium via kaleido...", flush=True)
    if hasattr(kaleido, "get_chrome_sync"):
        kaleido.get_chrome_sync()
    else:
        import choreographer
        choreographer.get_browser_sync()
    b = fig.to_image(format="svg", width=200, height=100)
    assert b"<svg" in b
    p = fig.to_image(format="png", width=200, height=100)
    assert p[:8] == b"\x89PNG\r\n\x1a\n"
    print("Kaleido SVG+PNG probe succeeded after browser provisioning.", flush=True)
PY_KALEIDO

# Build native up.plot (-O3) benchmark binary
echo "Building up.plot (-O3) benchmark binary..."
UP_PATH=src up build -O3 --no-cache -o /tmp/bench_upplot_bin benchmarks/bench_upplot.up

# Build native Rust plotters (--release) benchmark binary
echo "Building Rust plotters (--release) benchmark binary..."
export PATH="$HOME/.cargo/bin:$PATH"
cargo build --release --manifest-path benchmarks/rust_plotters/Cargo.toml

# Drop OS page caches right before timed execution (if permitted on GCP VM)
if command -v sudo >/dev/null 2>&1 && [ -w /proc/sys/vm/drop_caches ] || sudo -n true 2>/dev/null; then
  sync && sudo sh -c 'echo 3 > /proc/sys/vm/drop_caches' || true
fi

# Execute full fair benchmark harness
"$PYTHON_BIN" benchmarks/bench_n2.py

# Generate Light/Dark benchmark SVGs directly from benchmarks/results.json
"$PYTHON_BIN" benchmarks/generate_bench_charts.py benchmarks/results.json
