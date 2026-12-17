use image::codecs::png::PngEncoder;
use image::{ExtendedColorType, ImageEncoder};
use plotters::prelude::*;
use std::env;
use std::time::Instant;

fn verify_svg(s: &str, min_bytes: usize) -> bool {
    s.len() >= min_bytes && s.contains("<svg") && s.contains("</svg>")
}

fn verify_png(b: &[u8], exp_w: u32, exp_h: u32) -> bool {
    if b.len() < 1000 {
        return false;
    }
    let sig: [u8; 8] = [137, 80, 78, 71, 13, 10, 26, 10];
    if b[0..8] != sig {
        return false;
    }
    let w = u32::from_be_bytes([b[16], b[17], b[18], b[19]]);
    let h = u32::from_be_bytes([b[20], b[21], b[22], b[23]]);
    w == exp_w && h == exp_h
}

fn format_runs_json(name: &str, runs: &[f64], n_bytes: usize, valid: bool) -> String {
    let mut sorted = runs.to_vec();
    sorted.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let n = sorted.len();
    let med = if n % 2 == 0 && n >= 2 {
        (sorted[n / 2 - 1] + sorted[n / 2]) * 0.5
    } else {
        sorted[n / 2]
    };
    let mn = sorted[0];
    let mx = sorted[n - 1];
    let runs_str: Vec<String> = runs.iter().map(|v| format!("{:.3}", v)).collect();
    format!(
        "\"{}\":{{\"median_ms\":{:.3},\"min_ms\":{:.3},\"max_ms\":{:.3},\"bytes\":{},\"valid\":{},\"runs_ms\":[{}]}}",
        name,
        med,
        mn,
        mx,
        n_bytes,
        valid,
        runs_str.join(",")
    )
}

fn diverging_color(v: f64) -> RGBColor {
    let t = ((v + 1.0) * 0.5).clamp(0.0, 1.0);
    let r = (37.0 + t * (225.0 - 37.0)) as u8;
    let g = (99.0 + (1.0 - (t - 0.5).abs() * 2.0) * 110.0) as u8;
    let b = (235.0 - t * (235.0 - 72.0)) as u8;
    RGBColor(r, g, b)
}

fn run_cold() {
    let n = 1000usize;
    let mut xs = Vec::with_capacity(n);
    let mut ys = Vec::with_capacity(n);
    for i in 0..n {
        let x = (i as f64) * 0.05;
        xs.push(x);
        ys.push(x.sin() * 40.0 + 50.0);
    }
    let mut svg_buf = String::new();
    {
        let root = SVGBackend::with_string(&mut svg_buf, (820, 460)).into_drawing_area();
        root.fill(&WHITE).unwrap();
        let mut chart = ChartBuilder::on(&root)
            .caption("Cold Start 1k", ("sans-serif", 16))
            .margin(16)
            .x_label_area_size(32)
            .y_label_area_size(48)
            .build_cartesian_2d(0.0f64..50.0f64, 0.0f64..100.0f64)
            .unwrap();
        chart.configure_mesh().draw().unwrap();
        chart
            .draw_series(LineSeries::new(
                xs.iter().zip(ys.iter()).map(|(&x, &y)| (x, y)),
                &RGBColor(96, 165, 250),
            ))
            .unwrap();
        root.present().unwrap();
    }
    let ok = verify_svg(&svg_buf, 2000);
    println!(
        "PLOTTERS_COLD={{\"bytes\":{},\"valid\":{}}}",
        svg_buf.len(),
        ok
    );
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.iter().any(|a| a == "--cold") {
        run_cold();
        return;
    }

    let repeats: usize = env::var("BENCH_RUNS")
        .ok()
        .and_then(|s| s.parse::<usize>().ok())
        .filter(|&v| v >= 5)
        .unwrap_or(5);
    let warmup: usize = 1;

    // 1. 100,000-point line
    let n_line = 100_000usize;
    let mut lx = Vec::with_capacity(n_line);
    let mut ly = Vec::with_capacity(n_line);
    for i in 0..n_line {
        let x = (i as f64) * 0.001;
        lx.push(x);
        ly.push(x.sin() * 40.0 + (x * 0.37).cos() * 15.0 + 50.0);
    }

    // 2. 25,000-point scatter
    let n_scat = 25_000usize;
    let mut sx = Vec::with_capacity(n_scat);
    let mut sy = Vec::with_capacity(n_scat);
    for i in 0..n_scat {
        sx.push(((i * 48271) % 10000) as f64 * 0.01);
        sy.push(((i * 16807 + 137) % 10000) as f64 * 0.01);
    }

    // 3. 12-category x 4-series grouped bar
    let mut bar_series: Vec<Vec<f64>> = vec![Vec::with_capacity(12); 4];
    for i in 0..12 {
        let fi = i as f64;
        bar_series[0].push(45.0 + (fi * 0.5).sin() * 18.0 + fi * 1.4);
        bar_series[1].push(38.0 + (fi * 0.6).cos() * 14.0 + fi * 1.1);
        bar_series[2].push(31.0 + (fi * 0.8 + 1.0).sin() * 12.0 + fi * 0.9);
        bar_series[3].push(24.0 + (fi * 0.4 + 0.5).cos() * 10.0 + fi * 0.7);
    }

    // 4. 20x20 heatmap
    let mut hm_vals = vec![0.0f64; 400];
    for r in 0..20 {
        for c in 0..20 {
            hm_vals[r * 20 + c] =
                ((r * 20 + c) as f64 * 0.17).sin() * ((r as isize - c as isize) as f64 * 0.23).cos();
        }
    }

    // 5. 2x2 dashboard subplots datasets
    let mut d_lx = Vec::with_capacity(2000);
    let mut d_ly = Vec::with_capacity(2000);
    let mut d_sx = Vec::with_capacity(2000);
    let mut d_sy = Vec::with_capacity(2000);
    for i in 0..2000 {
        let x = (i as f64) * 0.01;
        d_lx.push(x);
        d_ly.push(x.sin() * 35.0 + 50.0);
        d_sx.push(((i * 48271) % 10000) as f64 * 0.01);
        d_sy.push(((i * 16807 + 137) % 10000) as f64 * 0.01);
    }
    let d_b0 = [42.0, 51.0, 48.0, 62.0, 59.0, 68.0, 74.0, 81.0];
    let d_b1 = [35.0, 41.0, 44.0, 52.0, 50.0, 57.0, 63.0, 69.0];
    let mut d_hm = vec![0.0f64; 100];
    for r in 0..10 {
        for c in 0..10 {
            d_hm[r * 10 + c] = ((r * 10 + c) as f64 * 0.21).sin();
        }
    }

    // 6 & 7. 10,000-point PNG datasets
    let n_png = 10_000usize;
    let mut plx = Vec::with_capacity(n_png);
    let mut ply = Vec::with_capacity(n_png);
    let mut psx = Vec::with_capacity(n_png);
    let mut psy = Vec::with_capacity(n_png);
    for i in 0..n_png {
        let x = (i as f64) * 0.01;
        plx.push(x);
        ply.push(x.sin() * 40.0 + (x * 0.37).cos() * 15.0 + 50.0);
        psx.push(((i * 48271) % 10000) as f64 * 0.01);
        psy.push(((i * 16807 + 137) % 10000) as f64 * 0.01);
    }

    let palette = [
        RGBColor(96, 165, 250),
        RGBColor(52, 211, 153),
        RGBColor(251, 191, 36),
        RGBColor(167, 139, 250),
    ];

    // Workload 1: line_100k_svg
    let mut r_line = Vec::with_capacity(repeats);
    let mut b_line = 0usize;
    let mut v_line = true;
    for it in 0..(warmup + repeats) {
        let t0 = Instant::now();
        let mut svg_buf = String::new();
        {
            let root = SVGBackend::with_string(&mut svg_buf, (820, 460)).into_drawing_area();
            root.fill(&WHITE).unwrap();
            let mut chart = ChartBuilder::on(&root)
                .caption("Signal 100k", ("sans-serif", 16))
                .margin(16)
                .x_label_area_size(32)
                .y_label_area_size(48)
                .build_cartesian_2d(0.0f64..100.0f64, -10.0f64..110.0f64)
                .unwrap();
            chart.configure_mesh().draw().unwrap();
            chart
                .draw_series(LineSeries::new(
                    lx.iter().zip(ly.iter()).map(|(&x, &y)| (x, y)),
                    &palette[0],
                ))
                .unwrap();
            root.present().unwrap();
        }
        let dt = t0.elapsed().as_secs_f64() * 1000.0;
        if it >= warmup {
            r_line.push(dt);
            b_line = svg_buf.len();
            if !verify_svg(&svg_buf, 200_000) {
                v_line = false;
            }
        }
    }

    // Workload 2: scatter_25k_svg
    let mut r_scat = Vec::with_capacity(repeats);
    let mut b_scat = 0usize;
    let mut v_scat = true;
    for it in 0..(warmup + repeats) {
        let t0 = Instant::now();
        let mut svg_buf = String::new();
        {
            let root = SVGBackend::with_string(&mut svg_buf, (820, 460)).into_drawing_area();
            root.fill(&WHITE).unwrap();
            let mut chart = ChartBuilder::on(&root)
                .caption("Scatter 25k", ("sans-serif", 16))
                .margin(16)
                .x_label_area_size(32)
                .y_label_area_size(48)
                .build_cartesian_2d(0.0f64..100.0f64, 0.0f64..100.0f64)
                .unwrap();
            chart.configure_mesh().draw().unwrap();
            chart
                .draw_series(
                    sx.iter()
                        .zip(sy.iter())
                        .map(|(&x, &y)| Circle::new((x, y), 3i32, palette[0].filled())),
                )
                .unwrap();
            root.present().unwrap();
        }
        let dt = t0.elapsed().as_secs_f64() * 1000.0;
        if it >= warmup {
            r_scat.push(dt);
            b_scat = svg_buf.len();
            if !verify_svg(&svg_buf, 200_000) {
                v_scat = false;
            }
        }
    }

    // Workload 3: bar_multi_svg
    let mut r_bar = Vec::with_capacity(repeats);
    let mut b_bar = 0usize;
    let mut v_bar = true;
    for it in 0..(warmup + repeats) {
        let t0 = Instant::now();
        let mut svg_buf = String::new();
        {
            let root = SVGBackend::with_string(&mut svg_buf, (820, 460)).into_drawing_area();
            root.fill(&WHITE).unwrap();
            let mut chart = ChartBuilder::on(&root)
                .caption("Multi-Series Bar", ("sans-serif", 16))
                .margin(16)
                .x_label_area_size(32)
                .y_label_area_size(48)
                .build_cartesian_2d(0.0f64..12.0f64, 0.0f64..90.0f64)
                .unwrap();
            chart.configure_mesh().draw().unwrap();
            for (si, series) in bar_series.iter().enumerate() {
                let col = palette[si];
                let off = 0.1 + (si as f64) * 0.2;
                chart
                    .draw_series(series.iter().enumerate().map(|(ci, &v)| {
                        let x0 = (ci as f64) + off;
                        Rectangle::new([(x0, 0.0), (x0 + 0.17, v)], col.filled())
                    }))
                    .unwrap();
            }
            root.present().unwrap();
        }
        let dt = t0.elapsed().as_secs_f64() * 1000.0;
        if it >= warmup {
            r_bar.push(dt);
            b_bar = svg_buf.len();
            if !verify_svg(&svg_buf, 3000) {
                v_bar = false;
            }
        }
    }

    // Workload 4: heatmap_svg
    let mut r_heat = Vec::with_capacity(repeats);
    let mut b_heat = 0usize;
    let mut v_heat = true;
    for it in 0..(warmup + repeats) {
        let t0 = Instant::now();
        let mut svg_buf = String::new();
        {
            let root = SVGBackend::with_string(&mut svg_buf, (820, 460)).into_drawing_area();
            root.fill(&WHITE).unwrap();
            let mut chart = ChartBuilder::on(&root)
                .caption("Matrix 20x20", ("sans-serif", 16))
                .margin(16)
                .x_label_area_size(32)
                .y_label_area_size(48)
                .build_cartesian_2d(0i32..20i32, 0i32..20i32)
                .unwrap();
            chart.configure_mesh().draw().unwrap();
            chart
                .draw_series((0..20i32).flat_map(|r| {
                    let vals_ref = &hm_vals;
                    (0..20i32).map(move |c| {
                        let v = vals_ref[(r as usize) * 20 + (c as usize)];
                        Rectangle::new([(c, r), (c + 1, r + 1)], diverging_color(v).filled())
                    })
                }))
                .unwrap();
            root.present().unwrap();
        }
        let dt = t0.elapsed().as_secs_f64() * 1000.0;
        if it >= warmup {
            r_heat.push(dt);
            b_heat = svg_buf.len();
            if !verify_svg(&svg_buf, 10_000) {
                v_heat = false;
            }
        }
    }

    // Workload 5: subplots_dashboard_svg (2x2)
    let mut r_sub = Vec::with_capacity(repeats);
    let mut b_sub = 0usize;
    let mut v_sub = true;
    for it in 0..(warmup + repeats) {
        let t0 = Instant::now();
        let mut svg_buf = String::new();
        {
            let root = SVGBackend::with_string(&mut svg_buf, (960, 640)).into_drawing_area();
            root.fill(&WHITE).unwrap();
            let areas = root.split_evenly((2, 2));

            let mut c0 = ChartBuilder::on(&areas[0])
                .caption("Signal 2k", ("sans-serif", 14))
                .margin(12)
                .x_label_area_size(24)
                .y_label_area_size(36)
                .build_cartesian_2d(0.0f64..20.0f64, 10.0f64..90.0f64)
                .unwrap();
            c0.configure_mesh().draw().unwrap();
            c0.draw_series(LineSeries::new(
                d_lx.iter().zip(d_ly.iter()).map(|(&x, &y)| (x, y)),
                &palette[0],
            ))
            .unwrap();

            let mut c1 = ChartBuilder::on(&areas[1])
                .caption("Scatter 2k", ("sans-serif", 14))
                .margin(12)
                .x_label_area_size(24)
                .y_label_area_size(36)
                .build_cartesian_2d(0.0f64..100.0f64, 0.0f64..100.0f64)
                .unwrap();
            c1.configure_mesh().draw().unwrap();
            c1.draw_series(
                d_sx.iter()
                    .zip(d_sy.iter())
                    .map(|(&x, &y)| Circle::new((x, y), 2i32, palette[1].filled())),
            )
            .unwrap();

            let mut c2 = ChartBuilder::on(&areas[2])
                .caption("Quarterly", ("sans-serif", 14))
                .margin(12)
                .x_label_area_size(24)
                .y_label_area_size(36)
                .build_cartesian_2d(0.0f64..8.0f64, 0.0f64..90.0f64)
                .unwrap();
            c2.configure_mesh().draw().unwrap();
            c2.draw_series(d_b0.iter().enumerate().map(|(i, &v)| {
                let x = i as f64 + 0.12;
                Rectangle::new([(x, 0.0), (x + 0.35, v)], palette[0].filled())
            }))
            .unwrap();
            c2.draw_series(d_b1.iter().enumerate().map(|(i, &v)| {
                let x = i as f64 + 0.50;
                Rectangle::new([(x, 0.0), (x + 0.35, v)], palette[2].filled())
            }))
            .unwrap();

            let mut c3 = ChartBuilder::on(&areas[3])
                .caption("Correlation", ("sans-serif", 14))
                .margin(12)
                .x_label_area_size(24)
                .y_label_area_size(36)
                .build_cartesian_2d(0i32..10i32, 0i32..10i32)
                .unwrap();
            c3.configure_mesh().draw().unwrap();
            c3.draw_series((0..10i32).flat_map(|r| {
                let hm_ref = &d_hm;
                (0..10i32).map(move |c| {
                    let v = hm_ref[(r as usize) * 10 + (c as usize)];
                    Rectangle::new([(c, r), (c + 1, r + 1)], diverging_color(v).filled())
                })
            }))
            .unwrap();

            root.present().unwrap();
        }
        let dt = t0.elapsed().as_secs_f64() * 1000.0;
        if it >= warmup {
            r_sub.push(dt);
            b_sub = svg_buf.len();
            if !verify_svg(&svg_buf, 30_000) {
                v_sub = false;
            }
        }
    }

    // Workload 6: line_10k_png
    let mut r_lpng = Vec::with_capacity(repeats);
    let mut b_lpng = 0usize;
    let mut v_lpng = true;
    for it in 0..(warmup + repeats) {
        let t0 = Instant::now();
        let mut rgb = vec![0u8; 820 * 460 * 3];
        {
            let root = BitMapBackend::with_buffer(&mut rgb, (820, 460)).into_drawing_area();
            root.fill(&WHITE).unwrap();
            let mut chart = ChartBuilder::on(&root)
                .caption("Line 10k PNG", ("sans-serif", 16))
                .margin(16)
                .x_label_area_size(32)
                .y_label_area_size(48)
                .build_cartesian_2d(0.0f64..100.0f64, -10.0f64..110.0f64)
                .unwrap();
            chart.configure_mesh().draw().unwrap();
            chart
                .draw_series(LineSeries::new(
                    plx.iter().zip(ply.iter()).map(|(&x, &y)| (x, y)),
                    &palette[0],
                ))
                .unwrap();
            root.present().unwrap();
        }
        let mut png_out = Vec::new();
        PngEncoder::new(&mut png_out)
            .write_image(&rgb, 820, 460, ExtendedColorType::Rgb8)
            .unwrap();
        let dt = t0.elapsed().as_secs_f64() * 1000.0;
        if it >= warmup {
            r_lpng.push(dt);
            b_lpng = png_out.len();
            if !verify_png(&png_out, 820, 460) {
                v_lpng = false;
            }
        }
    }

    // Workload 7: scatter_10k_png
    let mut r_spng = Vec::with_capacity(repeats);
    let mut b_spng = 0usize;
    let mut v_spng = true;
    for it in 0..(warmup + repeats) {
        let t0 = Instant::now();
        let mut rgb = vec![0u8; 820 * 460 * 3];
        {
            let root = BitMapBackend::with_buffer(&mut rgb, (820, 460)).into_drawing_area();
            root.fill(&WHITE).unwrap();
            let mut chart = ChartBuilder::on(&root)
                .caption("Scatter 10k PNG", ("sans-serif", 16))
                .margin(16)
                .x_label_area_size(32)
                .y_label_area_size(48)
                .build_cartesian_2d(0.0f64..100.0f64, 0.0f64..100.0f64)
                .unwrap();
            chart.configure_mesh().draw().unwrap();
            chart
                .draw_series(
                    psx.iter()
                        .zip(psy.iter())
                        .map(|(&x, &y)| Circle::new((x, y), 3i32, palette[0].filled())),
                )
                .unwrap();
            root.present().unwrap();
        }
        let mut png_out = Vec::new();
        PngEncoder::new(&mut png_out)
            .write_image(&rgb, 820, 460, ExtendedColorType::Rgb8)
            .unwrap();
        let dt = t0.elapsed().as_secs_f64() * 1000.0;
        if it >= warmup {
            r_spng.push(dt);
            b_spng = png_out.len();
            if !verify_png(&png_out, 820, 460) {
                v_spng = false;
            }
        }
    }

    let all_ok = v_line && v_scat && v_bar && v_heat && v_sub && v_lpng && v_spng;
    println!(
        "PLOTTERS_JSON={{{},{},{},{},{},{},{},\"valid\":{}}}",
        format_runs_json("line_100k_svg", &r_line, b_line, v_line),
        format_runs_json("scatter_25k_svg", &r_scat, b_scat, v_scat),
        format_runs_json("bar_multi_svg", &r_bar, b_bar, v_bar),
        format_runs_json("heatmap_svg", &r_heat, b_heat, v_heat),
        format_runs_json("subplots_dashboard_svg", &r_sub, b_sub, v_sub),
        format_runs_json("line_10k_png", &r_lpng, b_lpng, v_lpng),
        format_runs_json("scatter_10k_png", &r_spng, b_spng, v_spng),
        all_ok
    );
}
