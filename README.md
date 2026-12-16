# 🎒 0/1 Sırt Çantası Problemi
### Algoritma Analizi ve Tasarımı • Python ile algoritma karşılaştırması

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Problem-0%2F1%20Knapsack-6A5ACD?style=for-the-badge" alt="0/1 Knapsack">
  <img src="https://img.shields.io/badge/Status-Completed-2E8B57?style=for-the-badge" alt="Completed">
</p>

<p align="center">
  <b>0/1 Sırt Çantası Problemini farklı algoritmalarla çöz, sonuçları test et ve performanslarını deneysel olarak karşılaştır.</b>
</p>

---

## 📌 Proje hakkında

Bu proje, **0/1 Sırt Çantası Problemi** için farklı algoritma tasarım yaklaşımlarını uygulamak ve bu yaklaşımların doğruluk ile çalışma sürelerini karşılaştırmak amacıyla hazırlanmıştır.

Problemde, belirli bir ağırlık kapasitesine sahip çantaya toplam ağırlık sınırını aşmadan en yüksek değeri sağlayacak eşyalar seçilir. Her eşya ya seçilir ya da seçilmez; yani bir eşya parçalı olarak alınamaz.

Çalışmada teorik algoritma yaklaşımları Python ile uygulanmış; otomatik testler, deney betikleri, CSV çıktıları, Excel tablosu ve grafiklerle sonuçlar incelenmiştir.

## 🧠 İncelenen algoritmalar

| Algoritma | Yaklaşım | Projedeki rolü |
|---|---|---|
| **Brute Force** | Tüm olasılıkları deneme | Küçük örneklerde temel karşılaştırma |
| **Greedy** | Yerel olarak en iyi seçimi yapma | Hızlı sezgisel çözüm |
| **Backtracking** | Uygun olmayan dalları eleme | Arama uzayını daraltma |
| **Memoization** | Alt problem sonuçlarını saklama | Dinamik programlama |
| **Tabulation** | Tabloyu alt problemlerden doldurma | Dinamik programlama |

> **Önemli:** Greedy yaklaşımı her 0/1 sırt çantası örneğinde optimum sonucu garanti etmez. Bu nedenle sonuçları optimum çözüm üreten yöntemlerle karşılaştırılır.

## 📊 Deneysel çalışma

Deneylerde algoritmaların çalışma süreleri ve çözüm kalitesi farklı problem örnekleri üzerinden incelenir.

- Güçlü ilişkili ve ilişkisiz veri kümeleri için deneyler yürütülür.
- Greedy, Memoization ve Tabulation sonuçları karşılaştırılır.
- Küçük problem boyutlarında Brute Force ve Backtracking süreleri ölçülür.
- Deney çıktıları CSV dosyalarında saklanır.
- Grafikler ve düzenlenmiş sonuç tablosu üzerinden karşılaştırma yapılır.

### Grafiklerden örnek

<p align="center">
  <img src="03_Deneysel_Sonuclar/grafikler/iliskisiz_greedy.png" alt="İlişkisiz veri kümesinde Greedy deney grafiği" width="78%">
</p>

<p align="center">
  <i>Diğer deney grafikleri 03_Deneysel_Sonuclar/grafikler klasöründe yer alır.</i>
</p>

## 🗂️ Proje yapısı

```text
SIRTCANTASIPROBLEMI/
├── 01_Rapor/
│   └── NİHAİRAPOR.docx
├── 02_Kaynak_Kodlar/
│   ├── algorithms.py
│   ├── experiments.py
│   ├── main.py
│   ├── real_world.py
│   ├── small_algorithm_benchmarks.py
│   └── test_algorithms.py
├── 03_Deneysel_Sonuclar/
│   ├── CSVLER/
│   ├── grafikler/
│   └── DENEYSONUCLARIDZENLIGORUNUMTABLO.xlsx
├── 04_Test_Sonuclari/
├── README.md
└── requirements.txt
```

## ⚙️ Kurulum

**Gereksinimler:** Python 3.10 veya üzeri.

Depoyu bilgisayarına klonla:

```bash
git clone https://github.com/Esmaozturk37/SIRTCANTASIPROBLEMI.git
cd SIRTCANTASIPROBLEMI
```

Gerekli Python paketlerini yükle:

```bash
python -m pip install -r requirements.txt
```

## ▶️ Çalıştırma

Ana proje örneklerini çalıştırmak için:

```bash
cd 02_Kaynak_Kodlar
python main.py
```

Otomatik testleri çalıştır:

```bash
python -m unittest -v test_algorithms.py
```

Gerçek hayat senaryosunu çalıştır:

```bash
python real_world.py
```

Küçük algoritma karşılaştırmasını çalıştır:

```bash
python small_algorithm_benchmarks.py
```

Deneyleri çalıştır:

```bash
python experiments.py
```

Daha kısa bir deney kontrolü için:

```bash
python experiments.py --quick
```

## 📁 Rapor ve sonuç dosyaları

- 📄 [Nihai proje raporu (Word)](01_Rapor/N%C4%B0HA%C4%B0RAPOR.docx)
- 📊 [Deney sonuçları tablosu (Excel)](03_Deneysel_Sonuclar/DENEYSONUCLARIDZENLIGORUNUMTABLO.xlsx)
- 🧾 [CSV deney verileri](03_Deneysel_Sonuclar/CSVLER/)
- 📈 [Deney grafikleri](03_Deneysel_Sonuclar/grafikler/)
- 🧪 [Test ve çalışma çıktıları](04_Test_Sonuclari/)

## 🎥 Proje videosu

[Proje videosunu YouTube üzerinden izle](https://youtu.be/0Y0lB1ZXfVE)

## 👩‍💻 Proje bilgileri

| | |
|---|---|
| **Ders** | Algoritma Analizi ve Tasarımı |
| **Proje** | 0/1 Sırt Çantası Problemi |
| **Öğrenci** | Esma Öztürk |
| **Öğrenci numarası** | 23360859021 |
| **Programlama dili** | Python |

## 🤝 Akademik dürüstlük

Üretken yapay zekâ desteği planlama, hata ayıklama ve açıklamaların gözden geçirilmesi aşamalarında kullanılmıştır. Proje kodları ve elde edilen çıktılar çalışma ortamında kontrol edilmiştir.

---

<p align="center">
  <b>Algoritmaların yalnızca nasıl çalıştığını değil, farklı koşullarda nasıl performans gösterdiğini de incelemek için hazırlandı. 🎒</b>
</p>
