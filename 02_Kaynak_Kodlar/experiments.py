"""Ödev yönergesindeki deneysel çalışmaları yürütür."""
import argparse
import csv
import math
import random
import statistics
import time
from pathlib import Path
from algorithms import greedy, dp_memoization, dp_tabulation

ROOT = Path(__file__).resolve().parents[1]
RESULT_DIR = ROOT / "03_Deneysel_Sonuclar"
GRAPH_DIR = RESULT_DIR / "grafikler"
N_VALUES = [100, 250, 500, 1000]
CAPACITIES = [1000, 2500, 5000, 10000]
DATA_TYPES = ["iliskisiz", "guclu_iliskili"]


def create_dataset(n, data_type, seed):
    rng = random.Random(seed)
    weights = [rng.randint(1, 100) for _ in range(n)]
    if data_type == "iliskisiz":
        values = [rng.randint(1, 1000) for _ in range(n)]
    elif data_type == "guclu_iliskili":
        values = [w + 10 for w in weights]
    else:
        raise ValueError("Bilinmeyen veri türü.")
    return weights, values


def elapsed_call(function, weights, values, capacity):
    start = time.perf_counter()
    result = function(weights, values, capacity)
    return time.perf_counter() - start, result


def save_raw_checkpoint(rows):
    if not rows:
        return
    RESULT_DIR.mkdir(parents=True, exist_ok=True)
    with (RESULT_DIR / "benchmark_results_partial.csv").open(
        "w", newline="", encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def run_experiments(repeats=5, n_values=None, capacities=None):
    n_values, capacities = n_values or N_VALUES, capacities or CAPACITIES
    GRAPH_DIR.mkdir(parents=True, exist_ok=True)
    RESULT_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    for data_type in DATA_TYPES:
        for n in n_values:
            for capacity in capacities:
                for repeat in range(1, repeats + 1):
                    weights, values = create_dataset(
                        n, data_type, 20260000 + n * 100 + capacity + repeat
                    )
                    for name, function in [
                        ("Greedy", greedy), ("Memoization", dp_memoization),
                        ("Tabulation", dp_tabulation)
                    ]:
                        seconds, (value, selected) = elapsed_call(
                            function, weights, values, capacity
                        )
                        rows.append({
                            "veri_turu": data_type, "n": n, "W": capacity,
                            "tekrar": repeat, "algoritma": name,
                            "sure_saniye": f"{seconds:.9f}",
                            "bulunan_deger": value,
                            "secilen_toplam_agirlik": sum(weights[i] for i in selected)
                        })
                        save_raw_checkpoint(rows)
                    print(f"Tamamlandı: tür={data_type}, n={n}, W={capacity}, tekrar={repeat}")
    with (RESULT_DIR / "benchmark_results.csv").open(
        "w", newline="", encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    write_summary(rows)
    make_plots(rows)
    return RESULT_DIR / "benchmark_results.csv"


def write_summary(rows):
    grouped = {}
    for row in rows:
        key = (row["veri_turu"], row["n"], row["W"], row["algoritma"])
        grouped.setdefault(key, []).append(row)
    summary = []
    for (data_type, n, capacity, algorithm), group in sorted(grouped.items()):
        times = [float(item["sure_saniye"]) for item in group]
        mean_time = statistics.mean(times)
        greedy_gap = ""
        if algorithm == "Greedy":
            opt_rows = [r for r in rows if r["veri_turu"] == data_type
                        and r["n"] == n and r["W"] == capacity
                        and r["algoritma"] == "Tabulation"]
            gaps = []
            for greedy_row, opt_row in zip(group, opt_rows):
                optimum, g_value = int(opt_row["bulunan_deger"]), int(greedy_row["bulunan_deger"])
                gaps.append(0.0 if optimum == 0 else (optimum - g_value) / optimum * 100)
            greedy_gap = f"{statistics.mean(gaps):.4f}"
        theoretical = {"Greedy": n * math.log2(max(n, 2)),
                       "Memoization": n * capacity, "Tabulation": n * capacity}[algorithm]
        summary.append({
            "veri_turu": data_type, "n": n, "W": capacity,
            "algoritma": algorithm, "ortalama_sure_saniye": f"{mean_time:.9f}",
            "tekrar_sayisi": len(group),
            "sure_teorik_fonksiyon_orani": f"{mean_time / theoretical:.12g}",
            "greedy_sapma_yuzdesi": greedy_gap
        })
    with (RESULT_DIR / "summary_results.csv").open(
        "w", newline="", encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=list(summary[0].keys()))
        writer.writeheader()
        writer.writerows(summary)


def make_plots(rows):
    try:
        import matplotlib.pyplot as plt
    except ImportError as error:
        raise SystemExit("Grafikler için matplotlib kurun: python -m pip install matplotlib") from error
    for data_type in DATA_TYPES:
        for algorithm in ["Greedy", "Memoization", "Tabulation"]:
            plt.figure()
            for capacity in sorted({r["W"] for r in rows}):
                points = []
                for n in sorted({r["n"] for r in rows}):
                    matches = [float(r["sure_saniye"]) for r in rows
                               if r["veri_turu"] == data_type and r["algoritma"] == algorithm
                               and r["W"] == capacity and r["n"] == n]
                    if matches:
                        points.append((n, statistics.mean(matches)))
                if points:
                    plt.plot([p[0] for p in points], [p[1] for p in points],
                             marker="o", label=f"W={capacity}")
            plt.xlabel("Nesne sayısı (n)")
            plt.ylabel("Ortalama çalışma süresi (saniye)")
            plt.title(f"{data_type} veri – {algorithm}")
            plt.legend()
            plt.grid(True)
            plt.savefig(GRAPH_DIR / f"{data_type}_{algorithm.lower()}_sure_n.png",
                        dpi=160, bbox_inches="tight")
            plt.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--repeats", type=int, default=5)
    args = parser.parse_args()
    if args.quick:
        n_values, capacities, repeats = [20, 40], [100, 250], 1
    else:
        n_values, capacities, repeats = N_VALUES, CAPACITIES, args.repeats
    output = run_experiments(repeats, n_values, capacities)
    print(f"\nDeneyler tamamlandı. CSV: {output}")
    print(f"Özet: {RESULT_DIR / 'summary_results.csv'}")
    print(f"Grafikler: {GRAPH_DIR}")


if __name__ == "__main__":
    main()
