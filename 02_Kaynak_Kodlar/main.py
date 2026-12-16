"""Küçük örnek üzerinde algoritmaları çalıştıran başlangıç programı."""

from algorithms import ALGORITHMS

weights = [2, 3, 4, 5]
values = [3, 4, 5, 8]
capacity = 8

print("0/1 Sırt Çantası - örnek çalışma")
print(f"Ağırlıklar : {weights}")
print(f"Değerler   : {values}")
print(f"Kapasite   : {capacity}\n")

for name, algorithm in ALGORITHMS.items():
    try:
        total_value, selected = algorithm(weights, values, capacity)
        total_weight = sum(weights[i] for i in selected)
        print(
            f"{name:15} | Değer: {total_value:3} | "
            f"Ağırlık: {total_weight:2} | Nesneler: {selected}"
        )
    except Exception as error:
        print(f"{name}: Hata - {error}")
