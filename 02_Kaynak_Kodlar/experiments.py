"""Ödev yönergesindeki deneysel çalışmaları yürütür.

Varsayılan tam deney: n=100,250,500,1000; W=1000,2500,5000,10000;
iki veri türü ve her kombinasyon için 5 tekrar.

Örnek:
    python experiments.py --quick
    python experiments.py
"""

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
    """Ağırlıklar 1-100 aralığındadır; değerler yönergeye uygun üretilir."""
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
    """Kesinti olursa o ana kadarki ölçümler kaybolmasın diye CSV'yi günceller."""
    if not rows:
        return
    RESULT_DIR.mkdir(parents=True, exist_ok=True)
    path = RESULT_DIR / "benchmark_results_partial.csv"
    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def run_experiments(repeats=5, n_values=None, capacities=None):
    n_values = n_values or N_VALUES
    capacities = capacities or CAPACITIES
    GRAPH_DIR.mkdir(parents=True, exist_ok=True)
    RESULT_DIR.mkdir(parents=True, exist_ok=True)

    rows = []
    for data_type in DATA_TYPES:
        for n in n_values:
            for capacity in capacities:
                for repeat in range(1, repeats + 1):
                    weights, values = create_dataset(
                        n, data_type, seed=20260000 + n * 100 + capacity + repeat
                    )

                    # Her algoritma aynı veri örneği üzerinde ölçülür.
                    for name, function in [
                        ("Greedy", greedy),
                        ("Memoization", dp_memoization),
                        ("Tabulation", dp_tabulation),
                    ]:
                        seconds, (value, selected) = elapsed_call(
                            function, weights, values, capacity
                        )
                        rows.append({
                            "veri_turu": data_type,
                            "n": n,
                            "W": capacity,
                            "tekrar": repeat,
                            "algoritma": name,
                            "sure_saniye": f"{seconds:.9f}",
                            "bulunan_deger": value,
                            "secilen_toplam_agirlik": sum(weights[i] for i in selected),
                        })
                        save_raw_checkpoint(rows)
                    print(
                        f"Tamamlandı: tür={data_type}, n={n}, W={capacity}, "
                        f"tekrar={repeat}"
                    )

    raw_path = RESULT_DIR / "benchmark_results.csv"
    with raw_path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    write_summary(rows)
    make_plots(rows)
    return raw_path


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
            # DP tabulation is the exact optimum reference for the same instance.
            opt_rows = [
                r for r in rows
                if r["veri_turu"] == data_type
                and r["n"] == n and r["W"] == capacity
                and r["algoritma"] == "Tabulation"
            ]
            gaps = []
            for greedy_row, opt_row in zip(group, opt_rows):
                optimum = int(opt_row["bulunan_deger"])
                g_value = int(greedy_row["bulunan_deger"])
                gaps.append(0.0 if optimum == 0 else (optimum - g_value) / optimum * 100)
            greedy_gap = f"{statistics.mean(gaps):.4f}"

        theoretical = {
            "Greedy": n * math.log2(max(n, 2)),
            "Memoization": n * capacity,
            "Tabulation": n * capacity,
        }[algorithm]
        summary.append({
            "veri_turu": data_type,
            "n": n,
            "W": capacity,
            "algoritma": algorithm,
            "ortalama_sure_saniye": f"{mean_time:.9f}",
            "tekrar_sayisi": len(group),
            "sure_teorik_fonksiyon_orani": f"{mean_time / theoretical:.12g}",
            "greedy_sapma_yuzdesi": greedy_gap,
        })

    path = RESULT_DIR / "summary_results.csv"
    with path.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(summary[0].keys()))
        writer.writeheader()
        writer.writerows(summary)


def make_plots(rows):
    try:
        import matplotlib.pyplot as plt
    except ImportError as error:
        raise SystemExit(
            "Grafikler için matplotlib kurun: python -m pip install matplotlib"
        ) from error

    # W değerleri ayrı seriler olarak gösterilir; her girdi türü için ayrı grafik.
    for data_type in DATA_TYPES:
        for algorithm in ["Greedy", "Memoization", "Tabulation"]:
            plt.figure()
            for capacity in sorted({r["W"] for r in rows}):
                points = []
                for n in sorted({r["n"] for r in rows}):
                    matches = [
                        float(r["sure_saniye"]) for r in rows
                        if r["veri_turu"] == data_type
                        and r["algoritma"] == algorithm
                        and r["W"] == capacity and r["n"] == n
                    ]
                    if matches:
                        points.append((n, statistics.mean(matches)))
                if points:
                    plt.plot(
                        [p[0] for p in points],
                        [p[1] for p in points],
                        marker="o",
                        label=f"W={capacity}",
                    )
            plt.xlabel("Nesne sayısı (n)")
            plt.ylabel("Ortalama çalışma süresi (saniye)")
            plt.title(f"{data_type} veri – {algorithm}")
            plt.legend()
            plt.grid(True)
            filename = f"{data_type}_{algorithm.lower()}_sure_n.png"
            plt.savefig(GRAPH_DIR / filename, dpi=160, bbox_inches="tight")
            plt.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--quick", action="store_true",
        help="Hızlı kontrol için küçük örnek boyutları ve 1 tekrar kullanır."
    )
    parser.add_argument("--repeats", type=int, default=5)
    args = parser.parse_args()

    if args.quick:
        n_values = [20, 40]
        capacities = [100, 250]
        repeats = 1
    else:
        n_values = N_VALUES
        capacities = CAPACITIES
        repeats = args.repeats

    output = run_experiments(repeats, n_values, capacities)
    print(f"\nDeneyler tamamlandı. CSV: {output}")
    print(f"Özet: {RESULT_DIR / 'summary_results.csv'}")
    print(f"Grafikler: {GRAPH_DIR}")


if __name__ == "__main__":
    main()
