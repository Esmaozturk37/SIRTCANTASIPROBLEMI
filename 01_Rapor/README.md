# Nihai Rapor – 0/1 Sırt Çantası Problemi

**Bursa Teknik Üniversitesi – Bilgisayar Mühendisliği**  
**Ders:** Algoritma Analizi ve Tasarımı  
**Öğrenci:** Esma Öztürk  
**Öğrenci No:** 23360859021

## Çalışmanın amacı

Bu çalışmada 0/1 sırt çantası problemi Brute Force, Greedy, Backtracking, Memoization ve Tabulation yaklaşımlarıyla çözülmüş; yöntemler doğruluk ve çalışma süresi açısından karşılaştırılmıştır.

## Matematiksel model

Amaç, toplam vᵢxᵢ değerini en büyüklemektir. Kısıtlar toplam wᵢxᵢ ≤ W ve xᵢ ∈ {0,1} şeklindedir.

## Algoritmalar ve karmaşıklık

| Algoritma | Zaman karmaşıklığı | Ek bellek | Optimum garantisi |
|---|---:|---:|---|
| Brute Force | O(n·2ⁿ) | O(n) | Evet |
| Greedy | O(n log n) | O(n) | Hayır |
| Backtracking | En kötü O(n·2ⁿ) | O(n) | Evet |
| Memoization | O(nW) | O(nW) | Evet |
| Tabulation | Θ(nW) | Θ(nW) | Evet |

Dinamik programlama yöntemleri için Θ(nW), W'nin sayısal değerine bağlı sözde polinom bir karmaşıklıktır.

## Deneysel yöntem

- Büyük deney: iki veri türü, n = 100/250/500/1000, W = 1000/2500/5000/10000; her kombinasyon beş tekrar ve Greedy, Memoization, Tabulation ile ölçülmüştür. Toplam 480 süre kaydı vardır.
- Küçük deney: Brute Force için n = 10/15/20/22/25; Backtracking için n = 10/20/30/40/50; iki veri türü ve beş tekrar. Toplam 100 süre kaydı vardır.
- Doğrulama: 100 rastgele örnekte Backtracking, Memoization ve Tabulation sonuçları Brute Force referansıyla karşılaştırılmıştır.

## Öne çıkan bulgular

| Algoritma | Ortalama süre |
|---|---:|
| Greedy | 0,004175 sn |
| Tabulation | 0,460360 sn |
| Memoization | 4,711994 sn |

Greedy'nin ortalama sapması %0,310 olmuş ve 160 karşılaştırmanın %17,5'inde optimum değeri bulmuştur. Tabulation bu deney setinde Memoization'dan ortalama yaklaşık 10,2 kat hızlıdır. Brute Force süresi n=10'da yaklaşık 0,000623 saniyeden n=25'te 37,803751 saniyeye çıkmıştır.

## Gerçek hayat örneği

30 seyahat eşyası ve 5000 gram kapasite ile yapılan örnekte Greedy 4880 gramla 1580 puan, Tabulation ise 4930 gramla 1585 puan elde etmiştir. Greedy'nin optimumdan sapması yaklaşık %0,3155'tir.

## Sonuç

Greedy çok hızlıdır ancak optimum garantisi yoktur. Optimum çözüm gerektiğinde dinamik programlama uygundur. Brute Force küçük örneklerde referans çözüm olarak, Backtracking ise budamanın etkili olduğu durumlarda kullanılabilir. Deney süreleri kullanılan bilgisayar ve sistem yüküne bağlıdır.

**Not:** Bu dosya Word raporunun GitHub üzerinde okunabilir metinsel özetidir. Nihai biçimlendirilmiş Word raporu, Excel çalışma kitabı ve grafik görselleri ZIP teslim arşivinde bulunmaktadır.
