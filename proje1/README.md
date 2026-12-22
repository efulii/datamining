# Proje 1 · Fiyat dilimi sınıflandırması (vize)

**Konu:** 9.19 İstanbul'da Airbnb ilanları  
**Soru (tek cümle):** Bir ilanın yapısal, konum ve ev sahibi özelliklerinden fiyat dilimi (ucuz / orta / pahalı) ne kadar doğru tahmin edilebilir ve bunu hangi özellikler belirler?  
**Hedef:** Fiyat dilimi (`price` sütunundan terciller ile türetilen üç sınıf: ucuz < 2.750 TL, orta, pahalı ≥ 5.100 TL)  
**Teslim:** 8. hafta · Grup, veri ve lisans bilgisi: [ana README](../README.md)

## Dosyalar

| Dosya | İçerik |
|---|---|
| [`BIL545_Proje1_Birlesik.ipynb`](BIL545_Proje1_Birlesik.ipynb) | **Teslim edilen birleşik defter** (bütün bölümler) |
| `BIL545_Proje1_Bolum1_Kubra.ipynb` | Bölüm 1 çalışma defteri · Kübra Girit Kopuz |
| `BIL545_Proje1_Bolum2_Baris.ipynb`, `bolum2_baris/` | Bölüm 2 çalışma defteri ve betikleri · Barış Refik Aykent |
| `BIL545_Proje1_Bolum3_Elif.ipynb` | Bölüm 3 çalışma defteri · Elif Öztürk |
| `BIL545_Proje1_Ek2_Nurseda.ipynb.ipynb` | Ek paket 2 çalışma defteri · Nurseda Akgül |

## Defterin çalıştırılması

1. `BIL545_Proje1_Birlesik.ipynb` dosyasını Colab'da açın: [Colab'da aç](https://colab.research.google.com/github/efulii/datamining/blob/main/proje1/BIL545_Proje1_Birlesik.ipynb).
2. **Çalışma Zamanı → Tümünü çalıştır.** Sürümler ilk hücrede yazdırılır (scikit-learn 1.6.1, pandas 2.2.3), tohum `SEED = 42`.
3. Veri depoda değildir; "Veriyi yükleme" hücresi `listings.csv.gz` dosyasını Inside Airbnb'den indirir (adres ana README'de).
4. Bölüm 2.5, Proje 2'nin kullandığı çıktıları üretir: temizlenmiş veri, model ve protokol (bkz. [`../proje2/README.md`](../proje2/README.md)).

## Sonuç özeti
İstanbul'daki 24.553 Airbnb ilanını fiyatına göre üç dilime ayırdık (ucuz < 2.750 TL, orta, pahalı ≥ 5.100 TL) ve ilanın özelliklerinden hangi dilimde olduğunu tahmin etmeye çalıştık. Kısaca öğrendiklerimiz:

| | Ne bulduk? |
|---|---|
| **En iyi skor** | Rastgele orman makro F1'de **0,663**, yani ilanların 3'te 2'sinin doğru dilimde olduğunu ortaya koyuyor. Rastgele tahmin 0,334'te kalıyor. Gradyan artırma biraz daha yüksek çıktı (0,667), ama gradyan artırma ile arasındaki fark anlamlı olmadığı için rastgele ormanı tercih ettik. |
| **En zor dilim** | Orta dilim. Hem ucuzla hem pahalıyla sınırı olduğu için model en çok burada karışıyor. Ucuzu pahalı sanma gibi büyük hatalar ise az. |
| **Fiyatı en çok belirleyenler** | En az kaç gece kalınması gerektiği (aylık kiralanan evler gecelik hesapta çok daha ucuz görünüyor), evin büyüklüğü (kapasite, yatak odası), lisans durumu ve konum. |
| **En büyük tuzak** | Aynı ev sahibinin birbirine çok benzeyen ilanları var. Bunlar hem eğitime hem teste düşerse model ezberleyip skoru yaklaşık **8 puan** şişiriyor. Bu yüzden bütün deneylerde veriyi ev sahibine göre böldük. |
| **İstatistik testler** | İlanları birbirinden bağımsız sayan testler olmayan bir farkı "anlamlı" gösterdi. Ev sahibini hesaba katan testlerde bu fark kayboldu. |
| **Birliktelik kuralları** | Örneğin "en az 100 gece → ucuz" ve "kısa kalış + 3 ve daha fazla yatak odası → pahalı" gibi kurallar, modelin önemli bulduğu özelliklerle aynı hikâyeyi anlatıyor. Weka aynı kuralları buldu. |
| **Ek paket 1** | Budanmış küçük bir ağaç (36 yaprak), 4.000'den fazla yapraklı budanmamış ağaçtan daha iyi. Ormanın kendi OOB skoru gerçek test skorundan çok daha iyimser (0,754'e karşı 0,659). Hiçbir anlamı olmayan rastgele bir sütun bile Gini öneminde ortalarda çıkabiliyor. |
| **Ek paket 2** | Öznitelik seçimi ormanı iyileştirmedi. En iyi durumda (ormanın kendi önemiyle 30 sütun) skor aynı kaldı, diğer yöntemlerde düştü. |

**Sınırlar:** Elimizdeki fiyat, ev sahibinin istediği fiyat; gerçekten kiralanan fiyatı ya da doluluğu bilmiyoruz. Veri tek bir günün (25 Eylül 2026) fotoğrafı. Bulduklarımız ilişki, neden-sonuç değil: büyük bir ev açmak fiyatı yükseltmiyor, büyük evler zaten pahalı.

Ayrıntılar, grafikler ve bütün sayılar [`BIL545_Proje1_Birlesik.ipynb`](BIL545_Proje1_Birlesik.ipynb) defterinde. Proje 1'in sonucunun grafiklerle özeti: [Proje 2 sayfası → Proje 1 · Sonuç](https://claude.ai/artifact/4qdqCEroPyxHrkpgCbJfkP#p1).

## Katkı beyanı
| Üye | Çalıştığı alt başlıklar ve işler | Sunumda anlattığı alt başlık |
|---|---|---|
| Kübra Girit Kopuz | **Bölüm 1 (1.1–1.7):** veri künyesi, şüpheli öznitelik taraması ve sızıntı sütunlarının ayıklanması, eksik değer analizi ve `add_indicator` deneyi, kategorik kodlama karşılaştırması, ilana / ev sahibine göre bölme karşılaştırması, baseline ve ilk model, Weka ile bağımsız kontrol (ZeroR ve J48); bütün bölümlerin kullandığı **model tablosu ve ortak değerlendirme hattı** (`on_isleme`, `CV_GRUP`, `degerlendir`); Kaufman vd. (2012) okuma notu; kod, analiz ve yorumlar; sunum hazırlığı. | Bölüm 1 |
| Barış Refik Aykent | **Bölüm 2 (2.1–2.5):** model karşılaştırması, karar ağacının yorumu, iç içe ÇD ile iyimser yanlılık, istatistik testler (5×2cv t, Alpaydın F, Nadeau–Bengio, McNemar, bootstrap, Holm) ve Proje 2'ye aktarım (model, OOF tahminleri, protokol dosyası); Dietterich (1998) okuma notu; kod, analiz ve yorumlar. **Ortak bölümler:** varsayım defteri ve kaynakların derlenmesi, README; sunum hazırlığı. | Bölüm 2 |
| Elif Öztürk | **Bölüm 3 (3.1–3.4):** veri küpü ve kavram hiyerarşileri, dilimleme / yukarı toplama ve Simpson paradoksu analizi, işlem tablosu ve ayrıklaştırma (seçenek B), Apriori ve FP-Growth, lift–Kulczynski karşılaştırması, kuralların alan bilgisiyle yorumu, Weka Apriori ile birebir kontrol; Wu, Chen ve Han (2010) okuma notu; kod, analiz ve yorumlar; sunum hazırlığı. | Bölüm 3 |
| Alicem Elverdi | **Ek paket 1 (E1.1–E1.3):** budama eğrisi ve bir standart hata kuralı, ağaç sayısı ile test ve OOB hatası, Gini önemi ile permütasyon öneminin rastgele kontrol sütunlarıyla karşılaştırılması; kod, analiz ve yorumlar; sunum hazırlığı. | Ek paket 1 |
| Nurseda Akgül | **Ek paket 2 (E2.1–E2.3):** filtre, sarmalayıcı (RFE) ve gömülü öznitelik seçimi, ev sahibine göre alt örneklemlerle kararlılık analizi, seçimin katkısının Nadeau–Bengio testiyle ölçülmesi ve K duyarlılığı; Meinshausen ve Bühlmann (2010) okuma notu; kod, analiz ve yorumlar; sunum hazırlığı. | Ek paket 2 |

Yapay zekâ beyanı ve kaynaklar birleşik defterin sonundadır.
