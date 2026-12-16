# 0/1 Sırt Çantası Problemi – Algoritma Analizi

**Ders:** Algoritma Analizi ve Tasarımı  
**Öğrenci:** Esma Öztürk  
**Öğrenci No:** 23360859021  
**Programlama dili:** Python

## Proje hakkında

Bu projede 0/1 Sırt Çantası Problemi farklı algoritma yaklaşımlarıyla ele alınmış, algoritmaların doğruluğu ve çalışma süreleri deneysel olarak karşılaştırılmıştır.

## Klasörler

- `02_Kaynak_Kodlar/`: Algoritmalar, testler ve deney betikleri.
- `03_Deneysel_Sonuclar/CSVLER/`: Deneylerden elde edilen CSV tabloları.
- `04_Test_Sonuclari/`: Test ve örnek çalışma çıktıları.
- `SIRTCANTASIPROBLEMI.zip`: Önceki teslim arşivi.

## Kurulum

Python 3.10 veya üzeri gereklidir. Proje kök dizininde:

```bash
python -m pip install -r requirements.txt
```

## Çalıştırma

```bash
cd 02_Kaynak_Kodlar
python main.py
python -m unittest -v test_algorithms.py
python real_world.py
python small_algorithm_benchmarks.py
python experiments.py
```

Hızlı deney kontrolü için `python experiments.py --quick` kullanılabilir.

## Deney kapsamı

- Büyük deneylerde Greedy, Memoization ve Tabulation yaklaşımları karşılaştırılır.
- Küçük deneylerde Brute Force ve Backtracking süreleri ölçülür.
- Otomatik testlerde rastgele örnekler üzerinden algoritmaların sonuçları kontrol edilir.
- Gerçek hayat örneğinde seyahat çantası için eşya seçimi yapılır.

## Akademik dürüstlük

Üretken yapay zekâ desteği planlama, hata ayıklama ve açıklamaların gözden geçirilmesi aşamalarında kullanılmış; proje çıktıları çalışma ortamında kontrol edilmiştir.
