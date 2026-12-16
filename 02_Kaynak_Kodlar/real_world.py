"""30 seçenekli seyahat çantası örneği: fayda puanı ve ağırlık kısıtı."""

import csv
from pathlib import Path

from algorithms import greedy, dp_tabulation

# Ağırlıklar gram, değerler göreli fayda puanıdır.
ITEMS = [
    ("Pasaport", 50, 100), ("Cüzdan", 120, 95), ("Telefon", 200, 100),
    ("Telefon şarj cihazı", 180, 85), ("Powerbank", 250, 90),
    ("Kulaklık", 80, 65), ("Dizüstü bilgisayar", 1400, 95),
    ("Laptop şarj cihazı", 350, 75), ("Tablet", 500, 70),
    ("Tişört 1", 180, 55), ("Tişört 2", 180, 50),
    ("Pantolon", 450, 65), ("Şort", 220, 45), ("İç çamaşırı seti", 250, 70),
    ("Çorap seti", 120, 60), ("Sweatshirt", 500, 60),
    ("Hafif mont", 650, 75), ("Yağmurluk", 300, 65),
    ("Spor ayakkabı", 700, 70), ("Terlik", 250, 35),
    ("Diş fırçası ve macun", 130, 80), ("Şampuan", 200, 45),
    ("Deodorant", 150, 50), ("Güneş kremi", 180, 60),
    ("İlk yardım çantası", 220, 85), ("Su matarası", 300, 65),
    ("Kitap", 350, 40), ("Not defteri", 180, 45),
    ("Güneş gözlüğü", 90, 55), ("Küçük havlu", 250, 40),
]

CAPACITY_GRAMS = 5000


def main():
    names = [item[0] for item in ITEMS]
    weights = [item[1] for item in ITEMS]
    values = [item[2] for item in ITEMS]

    greedy_value, greedy_selected = greedy(weights, values, CAPACITY_GRAMS)
    optimal_value, optimal_selected = dp_tabulation(
        weights, values, CAPACITY_GRAMS
    )

    def describe(indices):
        return [
            {
                "esya": names[i],
                "agirlik_gram": weights[i],
                "fayda_puani": values[i],
            }
            for i in indices
        ]

    greedy_weight = sum(weights[i] for i in greedy_selected)
    optimal_weight = sum(weights[i] for i in optimal_selected)
    gap = (
        0.0 if optimal_value == 0
        else (optimal_value - greedy_value) / optimal_value * 100
    )

    print("SEYAHAT ÇANTASI SEÇİM PROBLEMİ")
    print(f"Kapasite: {CAPACITY_GRAMS} gram")
    print(f"Seçenek sayısı: {len(ITEMS)}")
    print(f"Greedy: puan={greedy_value}, ağırlık={greedy_weight} g")
    print(f"DP optimum: puan={optimal_value}, ağırlık={optimal_weight} g")
    print(f"Greedy sapması: %{gap:.2f}")

    print("\nGreedy ile seçilenler:")
    for item in describe(greedy_selected):
        print(f"- {item['esya']}: {item['agirlik_gram']} g, "
              f"{item['fayda_puani']} puan")

    print("\nDP ile seçilenler:")
    for item in describe(optimal_selected):
        print(f"- {item['esya']}: {item['agirlik_gram']} g, "
              f"{item['fayda_puani']} puan")

    output = Path(__file__).resolve().parents[1] / "03_Deneysel_Sonuclar"
    output.mkdir(exist_ok=True)
    with (output / "gercek_hayat_karsilastirma.csv").open(
        "w", newline="", encoding="utf-8-sig"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(["algoritma", "toplam_fayda_puani", "toplam_agirlik_gram",
                         "kapasite_gram", "greedy_sapmasi_yuzde"])
        writer.writerow(["Greedy", greedy_value, greedy_weight,
                         CAPACITY_GRAMS, f"{gap:.4f}"])
        writer.writerow(["Tabulation (optimum)", optimal_value, optimal_weight,
                         CAPACITY_GRAMS, f"{gap:.4f}"])


if __name__ == "__main__":
    main()
