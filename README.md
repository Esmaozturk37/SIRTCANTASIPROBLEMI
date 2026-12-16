# 0/1 Sırt Çantası Problemi – Algoritma Analizi

**Ders:** Algoritma Analizi ve Tasarımı  
**Öğrenci:** Esma Öztürk  
**Öğrenci No:** 23360859021  
**Programlama dili:** Python

## Proje hakkında

Bu projede 0/1 Sırt Çantası Problemi farklı algoritma yaklaşımlarıyla ele alınmış, algoritmaların doğruluğu ve çalışma süreleri deneysel olarak karşılaştırılmıştır.

## Klasörler

- `02_Kaynak_Kodlar/`: Algoritmalar, testler ve deney betikleri.
- `01_Rapor/`: Nihai raporun GitHub üzerinde okunabilir özeti.
- `02_Kaynak_Kodlar/`: Algoritmalar, testler ve deney betikleri.
- `03_Deneysel_Sonuclar/`: Deney sonuçlarının açıklaması ve gerçek hayat karşılaştırması.
- `04_Test_Sonuclari/`: Test ve gerçek hayat örneği çıktıları.
- `SIRTCANTASIPROBLEMI.zip`: Önceki teslim arşivi.

**Not:** Biçimlendirilmiş Word raporu, Excel çalışma kitabı, grafik PNG dosyaları ve ham deney CSV'leri bu GitHub güncellemesinde henüz eklenmedi. Bunların ZIP tesliminden yerel Git deposuna aktarılıp ayrıca commit/push edilmesi gerekiyor.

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
