"""0/1 Sırt Çantası algoritmaları.

Her fonksiyon (toplam_deger, secilen_indeksler) döndürür.
İndeksler, girdideki nesnelerin 0'dan başlayan konumlarıdır.
"""

from functools import lru_cache


def _validate(weights, values, capacity):
    if len(weights) != len(values):
        raise ValueError("Ağırlık ve değer listelerinin uzunluğu aynı olmalıdır.")
    if capacity < 0:
        raise ValueError("Çanta kapasitesi negatif olamaz.")
    if any(w <= 0 for w in weights):
        raise ValueError("Bütün ağırlıklar pozitif tam sayı olmalıdır.")
    if any(v < 0 for v in values):
        raise ValueError("Değerler negatif olamaz.")


def brute_force(weights, values, capacity):
    """Tüm 2^n alt kümeleri dener. Yalnızca küçük n değerlerinde kullanılmalıdır."""
    _validate(weights, values, capacity)
    n = len(weights)
    best_value = 0
    best_items = []

    for mask in range(1 << n):
        total_weight = 0
        total_value = 0
        chosen = []
        for i in range(n):
            if mask & (1 << i):
                total_weight += weights[i]
                if total_weight > capacity:
                    break
                total_value += values[i]
                chosen.append(i)
        else:
            if total_value > best_value:
                best_value = total_value
                best_items = chosen

    return best_value, best_items


def greedy(weights, values, capacity):
    """Değer/ağırlık oranı en yüksek nesneleri önce seçer; optimal garanti vermez."""
    _validate(weights, values, capacity)
    order = sorted(
        range(len(weights)),
        key=lambda i: values[i] / weights[i],
        reverse=True
    )
    remaining = capacity
    total_value = 0
    chosen = []

    for i in order:
        if weights[i] <= remaining:
            chosen.append(i)
            remaining -= weights[i]
            total_value += values[i]

    return total_value, sorted(chosen)


def backtracking(weights, values, capacity):
    """Kesirli sırt çantası üst sınırıyla budama yapan geri izleme."""
    _validate(weights, values, capacity)
    n = len(weights)
    order = sorted(
        range(n),
        key=lambda i: values[i] / weights[i],
        reverse=True
    )
    sorted_w = [weights[i] for i in order]
    sorted_v = [values[i] for i in order]

    best_value = 0
    best_items = []

    def upper_bound(level, current_weight, current_value):
        if current_weight > capacity:
            return 0
        bound = float(current_value)
        total_weight = current_weight
        j = level
        while j < n and total_weight + sorted_w[j] <= capacity:
            total_weight += sorted_w[j]
            bound += sorted_v[j]
            j += 1
        if j < n:
            bound += (capacity - total_weight) * (
                sorted_v[j] / sorted_w[j]
            )
        return bound

    def search(level, current_weight, current_value, chosen):
        nonlocal best_value, best_items

        if current_weight > capacity:
            return
        if current_value > best_value:
            best_value = current_value
            best_items = chosen.copy()
        if level == n:
            return
        if upper_bound(level, current_weight, current_value) <= best_value:
            return

        # Önce nesneyi çantaya koymayı deneriz.
        chosen.append(order[level])
        search(
            level + 1,
            current_weight + sorted_w[level],
            current_value + sorted_v[level],
            chosen
        )
        chosen.pop()

        # Sonra nesneyi almama dalını deneriz.
        search(level + 1, current_weight, current_value, chosen)

    search(0, 0, 0, [])
    return best_value, sorted(best_items)


def dp_memoization(weights, values, capacity):
    """Yukarıdan aşağı belleklemeli DP; özyineleme yerine açık yığın kullanır.

    Böylece n=1000 gibi girdilerde Python çağrı yığını sınırına takılmaz.
    Her (i, kalan_kapasite) alt problemi yalnızca bir kez hesaplanır.
    """
    _validate(weights, values, capacity)
    n = len(weights)
    memo = {}

    # Postorder DFS: önce alt problemleri yığına ekle, sonra mevcut durumu hesapla.
    stack = [(0, capacity, False)]

    while stack:
        i, remaining, expanded = stack.pop()
        state = (i, remaining)

        if state in memo:
            continue

        if i == n or remaining == 0:
            memo[state] = 0
            continue

        if not expanded:
            stack.append((i, remaining, True))
            without_state = (i + 1, remaining)
            if without_state not in memo:
                stack.append((i + 1, remaining, False))

            if weights[i] <= remaining:
                with_state = (i + 1, remaining - weights[i])
                if with_state not in memo:
                    stack.append((i + 1, remaining - weights[i], False))
        else:
            without_item = memo[(i + 1, remaining)]
            if weights[i] <= remaining:
                with_item = values[i] + memo[
                    (i + 1, remaining - weights[i])
                ]
                memo[state] = max(without_item, with_item)
            else:
                memo[state] = without_item

    optimum = memo[(0, capacity)]
    chosen = []
    remaining = capacity

    for i in range(n):
        if remaining == 0:
            break
        current = memo[(i, remaining)]
        without_item = memo.get((i + 1, remaining), 0)
        if current != without_item:
            chosen.append(i)
            remaining -= weights[i]

    return optimum, chosen


def dp_tabulation(weights, values, capacity):
    """Aşağıdan yukarı tablolu dinamik programlama."""
    _validate(weights, values, capacity)
    n = len(weights)
    table = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        item_weight = weights[i - 1]
        item_value = values[i - 1]
        for current_capacity in range(capacity + 1):
            table[i][current_capacity] = table[i - 1][current_capacity]
            if item_weight <= current_capacity:
                candidate = (
                    item_value
                    + table[i - 1][current_capacity - item_weight]
                )
                table[i][current_capacity] = max(
                    table[i][current_capacity], candidate
                )

    chosen = []
    current_capacity = capacity
    for i in range(n, 0, -1):
        if table[i][current_capacity] != table[i - 1][current_capacity]:
            chosen.append(i - 1)
            current_capacity -= weights[i - 1]

    chosen.reverse()
    return table[n][capacity], chosen


ALGORITHMS = {
    "Brute Force": brute_force,
    "Greedy": greedy,
    "Backtracking": backtracking,
    "Memoization": dp_memoization,
    "Tabulation": dp_tabulation,
}
