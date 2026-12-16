# Deneysel Sonuçlar

Bu klasör, deneylerde üretilen CSV tabloları, Excel özet çalışma kitabı ve grafiklerin yer aldığı bölümdür.

## Deney tasarımı

- Büyük deney: 2 veri türü × 4 nesne sayısı × 4 kapasite × 5 tekrar × 3 algoritma = 480 süre ölçümü.
- Küçük deney: 2 veri türü × (5 Brute Force boyutu + 5 Backtracking boyutu) × 5 tekrar = 100 süre ölçümü.
- Veri türleri: ilişkisiz ve güçlü ilişkili (değer = ağırlık + 10).
- Büyük deneyde n = 100, 250, 500, 1000 ve W = 1000, 2500, 5000, 10000 kullanılmıştır.

## Temel sonuçlar

Greedy ortalama 0,004175 sn; Tabulation 0,460360 sn; Memoization 4,711994 sn ölçülmüştür. Greedy'nin ortalama optimalden sapması %0,310'dur. Bu değer Greedy için optimum garantisi oluşturmaz.

## Dosyalar

- CSVLER/benchmark_results.csv: Büyük deneyin 480 ham ölçümü.
- CSVLER/summary_results.csv: Büyük deneyin özet sonuçları.
- CSVLER/small_algorithm_benchmarks.csv: Brute Force ve Backtracking küçük deneyleri.
- CSVLER/gercek_hayat_karsilastirma.csv: Seyahat çantası örneği.
- DENEYSONUCLARIDZENLIGORUNUMTABLO.xlsx: Düzenlenmiş deney tablosu.
- grafikler/: Algoritmaların süre ve karşılaştırma grafik dosyaları.

Deney süreleri donanım, Python sürümü ve sistem yüküne göre değişebilir.
