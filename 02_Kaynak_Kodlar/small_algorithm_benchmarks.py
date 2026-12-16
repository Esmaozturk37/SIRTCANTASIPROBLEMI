"""Brute Force ve Backtracking için küçük n performans ölçümleri.

Brute Force en fazla n=25, Backtracking en fazla n=50 olarak tutulur.
Bu deney ayrı çalıştırılır; büyük n-W matrisini gereksiz yere yavaşlatmaz.
"""

import csv
import random
import statistics
import time
from pathlib import Path

from algorithms import brute_force, backtracking, greedy, dp_tabulation

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "03_Deneysel_Sonuclar" / "small_algorithm_benchmarks.csv"


def dataset(n, data_type, seed):
    rng = random.Random(seed)
    weights = [rng.randint(1, 100) for _ in range(n)]
    values = (
        [rng.randint(1, 1000) for _ in range(n)]
        if data_type == "iliskisiz"
        else [w + 10 for w in weights]
    )
    return weights, values


def measure(function, weights, values, capacity):
    start = time.perf_counter()
    value, _ = function(weights, values, capacity)
    return time.perf_counter() - start, value


def main(repeats=5):
    rows = []
    plans = [
        ("Brute Force", brute_force, [10, 15, 20, 22, 25]),
        ("Backtracking", backtracking, [10, 20, 30, 40, 50]),
    ]
    for data_type in ["iliskisiz", "guclu_iliskili"]:
        for name, function, sizes in plans:
            for n in sizes:
                # Kapasite sabit ve veri aralığıyla uyumlu tutulur.
                capacity = 250
                times = []
                for repeat in range(1, repeats + 1):
                    weights, values = dataset(
                        n, data_type, 203000 + n * 10 + repeat
                    )
                    seconds, result = measure(
                        function, weights, values, capacity
                    )
                    greedy_value, _ = greedy(weights, values, capacity)
                    optimal_value, _ = dp_tabulation(weights, values, capacity)
                    times.append(seconds)
                    rows.append({
                        "veri_turu": data_type,
                        "algoritma": name,
                        "n": n,
                        "W": capacity,
                        "tekrar": repeat,
                        "sure_saniye": f"{seconds:.9f}",
                        "bulunan_deger": result,
                        "greedy_degeri": greedy_value,
                        "optimal_degeri": optimal_value,
                        "greedy_sapma_yuzde": (
                            f"{(optimal_value - greedy_value) / optimal_value * 100:.6f}"
                            if optimal_value else "0.000000"
                        ),
                        "sure_2_us_n_orani": f"{seconds / (2 ** n):.12g}",
                        "sure_n_log_n_orani": (
                            f"{seconds / (n * __import__('math').log2(max(n, 2))):.12g}"
                        ),
                    })
                print(
                    f"{name}: tür={data_type}, n={n}, "
                    f"ortalama={statistics.mean(times):.6f} sn"
                )

    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"CSV kaydedildi: {OUT}")


if __name__ == "__main__":
    main()
