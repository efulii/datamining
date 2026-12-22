# Proje 2 · Kümeleme, aykırı gözlem, alt grup analizi ve adillik (final)

**Soru (tek cümle):** Proje 1'de fiyat dilimini (ucuz / orta / pahalı) tahmin eden modelin verisinde doğal gruplar, aykırı ilanlar ve alt gruplara göre hata farkları var mı, ve bunlar modelin güvenilirliği hakkında ne söylüyor?  
**Teslim:** 14. hafta, en geç **5 Ocak 2027** (teslim sunumdan bir gün önce; geç teslimde günlük %5 kesinti, 3 günden sonra kabul yok). Teslim iki yere: GitHub (`proje2/`) ve STIX (ortak defter); iki kopya aynı olmalı.  
Grup, veri ve lisans bilgisi: [ana README](../README.md) · Proje 1: [`../proje1/README.md`](../proje1/README.md)

## Defterin çalıştırılması

1. Ortak defteri Colab'da açın: [`BIL545_Proje2.ipynb`](BIL545_Proje2.ipynb) · [Colab'da aç](https://colab.research.google.com/github/efulii/datamining/blob/main/proje2/BIL545_Proje2.ipynb).
2. **Çalışma Zamanı → Tümünü çalıştır.** İlk hücre sürümleri yazdırır ve tohumu sabitler (`SEED = 42`). Model scikit-learn **1.6.1** ve pandas 2.2.3 ile kaydedildi; farklı bir sürümde yükleme hücresi uyarı verir.
3. Veri depoya konmaz: "Proje 1'den devralınanlar" hücresi Proje 1'in çıktılarını (temizlenmiş veri, model, protokol) indirir; Bölüm 2'nin kanıt tablosu ham ilan dosyasını Inside Airbnb'den indirir.
4. Süre: baştan sona yaklaşık 21 dakika (Colab, CPU). En uzun hücreler 2.3, 3.3, E1.2–E1.3 ve E2.1.

## Dosyalar

| Dosya | İçerik |
|---|---|
| [`BIL545_Proje2.ipynb`](BIL545_Proje2.ipynb) | **Teslim edilen ortak defter** (bütün bölümler, model kartı, sonuç, beyanlar) |
| `BIL545_Proje2_Bolum1_Baris.ipynb` | Bölüm 1 çalışma defteri · Barış Refik Aykent |
| `BIL545_Proje2_Bolum2_Kubra.ipynb` | Bölüm 2 çalışma defteri · Kübra Girit Kopuz |
| `BIL545_Proje2_Bolum3_Elif.ipynb` | Bölüm 3 çalışma defteri · Elif Öztürk |
| `BIL545_Proje2_EkPaket1_Nurseda (1).ipynb` | Ek paket 1 çalışma defteri · Nurseda Akgül |
| `BIL545_Proje2_EkPaket2_Alicem.ipynb` | Ek paket 2 çalışma defteri · Alicem Elverdi |
| `veri/` | Proje 1'in çıktıları ve Bölüm 1'in küme etiketleri (yalnız bu çalışma deposunda; resmi teslim deposuna konmaz) |
| `atolye/` | Proje 2 sayfasının kaynağı (aşağıda) |

## Durum (22.12.2026)

Güncel kontrol: [Proje 2 sayfası → Teslim durumu](https://claude.ai/artifact/4qdqCEroPyxHrkpgCbJfkP#durum) (depodan `atolye/durum.py` ile okunur). Bütün bölümler ortak defterde; ortak defter Colab'da **Tümünü çalıştır** ile baştan sona hatasız çalışıyor.

| Parça | Sorumlu | Durum |
|---|---|---|
| Bölüm 1 · Kümeleme | Barış | Ortak defterde |
| Bölüm 2 · Aykırı gözlem | Kübra | Ortak defterde |
| Bölüm 3 · Alt grup analizi ve adillik | Elif | Ortak defterde |
| Ek paket 1 · Kümeler ve sınıflandırma | Nurseda | Ortak defterde |
| Ek paket 2 · Popüler konular | Alicem | Ortak defterde |
| Model kartı | Alicem | Tamam |
| Grup bilgisi, Sonuç ve sınırlılıklar | Barış | Tamam |
| Proje 1'den devralınanlar ve düzeltmeler | Kübra | Taslak, onay bekliyor |
| Tez ve araştırma yönleri | Elif | Taslak, onay bekliyor |
| Yapay zekâ beyanı | Kübra, Nurseda | Taslak, onay bekliyor |

## Bulgular

| Bölüm | Ne bulduk? |
|---|---|
| **1 · Kümeleme** | Fiyat görmeden, yalnız evin yapısıyla 4 kararlı küme (Ben-Hur kararlılığı, k=4 medyan Jaccard 0,976): az donanımlı küçük, donanımlı küçük, aile tipi daire, büyük grup evi. Fiyat K1'den K4'e düzenli artıyor (K1'in %59'u ucuz, K4'ün %82'si pahalı). En ilginç ayrım aynı büyüklükteki K1/K2 arasında: tek fark donanım (9'a karşı 35 olanak). Ama kümeler fiyatı tek başına kapasiteden daha iyi açıklamıyor (Cramér's V 0,341'e karşı 0,353); değerleri segment tanımında. HDBSCAN bu veride ev tipi yığınlarını küme sanıyor. |
| **2 · Aykırı gözlem** | Isolation Forest kendi içinde kararlı (Spearman 0,990), ama LOF ile uyumu düşük (0,357) ve en aykırı 20 ilanda ortak yok: IF büyük evleri, LOF sıradan küçük evleri, fiyat kuralı fiyatın iki ucunu seçiyor. İncelenen 20 ilandan 12'si veri hatası (5 fiyat, 7 yapı), 3'ü gerçek ama olağandışı. Aykırıları çıkarmak ya da işaretlemek modeli anlamlı biçimde değiştirmiyor (bütün farklar ±0,004 içinde). |
| **3 · Alt grup ve adillik** | Hata oranı gruplar arasında benzer, ama yönü tersine dönüyor (100+ gecelik tekliflerde düşük, 5+ kişilik evlerde yüksek tahmin). En büyük adillik farkı süper ev sahibinde: fırsat eşitliği farkı 0,263 ± 0,042. Model grupların taban oranını biliyor; fark argmax karar kuralında büyüyor. Gruba göre eşikle fark 0,043'e iniyor, bedeli makro F1'de −0,011. |
| **Ek paket 1 · Kümeler ve sınıflandırma** | Model en zayıf küçük evlerde: hata oranı en yüksek K2'de (0,377; kümenin en sık dilimini tahmin eden baseline 0,594), makro F1 en düşük K1'de (0,527). K4'te model, her ilana "pahalı" demekten yalnız biraz iyi (hata 0,164'e karşı 0,187). Küme etiketini hattın içinde (sızıntısız) öznitelik yapmak başarımı değiştirmiyor (−0,0004 ± 0,0050, p = 0,89). Küme başına ayrı model biraz geride kalıyor (−0,0031 ± 0,0052, Holm p = 0,87); kayıp küçük K1 ve K4'te. Sonuç: kümeler modeli iyileştirmiyor, modelin nerede zayıf olduğunu açıklıyor. |
| **Ek paket 2 · Açıklanabilirlik** | Model fiyat dilimine önce en az konaklama süresine (permütasyon önemi 0,042), sonra kapasite, yatak odası ve lisans durumuna bakıyor; ev sahibine ait girdilerin kendi önemi gürültü düzeyinde. 150 ağaca inmek açıklamayı değiştirmedi (Spearman 0,906). Ama en az konaklama süresi süper ev sahibini 0,748 AUC ile ele veriyor: grup bilgisi modelden çıkarılsa bile vekil üzerinden kullanılabilir. |

## Proje 1'den gelenler (`veri/`)

| Dosya | İçerik |
|---|---|
| `p1_temiz_veri.csv` | 24.553 ilan: model girdileri, hedef (`y`), `host_id`, bağlam ve kat dışı tahminler (`p1_oof_*`) |
| `p1_hat.joblib` | Proje 1 modeli: ön işleme + rastgele orman (**150 ağaç**), bütün veride eğitilmiş |
| `p1_protokol.json` | Eşikler, öznitelikler, bölme, skorlar, sürümler, uyarılar |

Teslim defterinin aynı sürümlerle (scikit-learn 1.6.1, pandas 2.2.3, numpy 2.4.6) yeniden çalıştırılmasıyla üretildi. **Tek değişiklik: ağaç sayısı 300 → 150.** Gerekçe Proje 1 Ek paket 1'in doyum eğrisi (E1.2): hata yaklaşık 150 ağaçta doyuyor; Proje 2'de model defalarca yeniden eğitileceği için süre yarıya iniyor.

| | 300 ağaç (Proje 1 teslim) | 150 ağaç (Proje 2) |
|---|---|---|
| Makro F1, 25 bölme | 0,663 ± 0,014 | 0,662 ± 0,014 |
| Kat dışı makro F1 | 0,664 | 0,664 |
| Model dosyası | 37 MB | 19 MB |

Bu değişiklik ortak defterin "Proje 1'den devralınanlar ve düzeltmeler" bölümünde raporlanmalı. Ortak defterin "Proje 1'den devralınanlar" kod hücresi bu dosyaları buradan indirir. Hata analizlerinde son modelin eğitim ilanlarına tahmini değil, **kat dışı tahminler** kullanılmalı.

Veri: [Inside Airbnb](https://insideairbnb.com/), İstanbul, 25.09.2026 · CC BY 4.0.

## Bölüm 1'den gelenler (Ek paket 1 için)

| Dosya | İçerik |
|---|---|
| `veri/b1_kumeler.csv` | 24.553 ilan: `id`, `kume_no` (1–4), `kume` (ad). `p1_temiz_veri.csv` ile `id` üzerinden birleşir |

Kümeler: K1 Az donanımlı küçük (5.961), K2 Donanımlı küçük (10.617), K3 Aile tipi daire (6.021), K4 Büyük grup evi (1.954). Ayar: `kapasite, yatak_odasi, yatak, banyo_sayisi, olanak_sayisi` → medyan doldurma → log1p → StandardScaler → KMeans(k=4, n_init=10, random_state=42); numaralar ortalama kapasiteye göre. Ayrıntı: [`BIL545_Proje2_Bolum1_Baris.ipynb`](BIL545_Proje2_Bolum1_Baris.ipynb) (1.4 ve "Ek paket 1 için çıktı").

**E1.2 uyarısı:** Bu dosya bütün veride kurulmuş kümeleri içerir; E1.1 (kümelere göre hata) ve E1.3 için uygundur. E1.2'de küme etiketini öznitelik yaparken aynı adımlar hattın içinde, her katta yalnız eğitim kısmında öğrenilmelidir, yoksa sızıntı olur.

## Proje 2 sayfası (etkileşimli)

[İstanbul Airbnb · Proje 2](https://claude.ai/artifact/4qdqCEroPyxHrkpgCbJfkP): Proje 1'in sonucu (başlangıç noktası) ve bütün bölümler aşağı doğru tek sayfada (Bölüm 1 Barış, Bölüm 2 Kübra, Bölüm 3 Elif, Ek paket 1 Nurseda, Ek paket 2 Alicem), her bölümde defterdeki grafikler, tablolar ve sahibinin yorumu; sonda **Teslim durumu**. Bölüm 1 ayrıca etkileşimli bir kümeleme atölyesidir (ayar değiştirerek deneme, sızıntı denemesi).
Kaynak: `atolye/`. Bölümler, ortak defterde tamamlanmışsa oradan, değilse sahibinin kendi defterinden alınır (`bolumler.py`); durum `durum.py` ile depodan okunur. Yeniden üretmek için: `python atolye/topla.py` (Bölüm 1 verisi, yalnız Bölüm 1 değişince) ve `python atolye/yap.py`.

## Görev dağılımı

| Bölüm | Konu | Sorumlu | Ortak defterde ayrıca |
|---|---|---|---|
| Bölüm 1 | Kümeleme | Barış | Ekip sözcüsü: birleştirme (ortak defter, README), grup bilgisi, sonuç ve sınırlılıklar |
| Bölüm 2 | Aykırı gözlem | Kübra | Proje 1'den devralınanlar ve düzeltmeler |
| Bölüm 3 | Alt grup analizi | Elif | Tez ve araştırma yönleri |
| Ek paket 1 | Kümeler ve sınıflandırma | Nurseda | |
| Ek paket 2 | Popüler konular | Alicem | Model kartı |

## Katkı beyanı

Ayrıntılı tablo: ortak defterin sonundaki "Katkı beyanı" ve [ana README](../README.md#katkı-beyanı-proje-2). Yapay zekâ beyanları ortak defterin sonunda.

## Çalışma düzeni

1. Herkes kendi bölümünü kendi defterinde çalışır (`proje2/BIL545_Proje2_<Bölüm>_<Ad>.ipynb`).
2. Ortak defter (`BIL545_Proje2.ipynb`) şablondur; bölümler hazır olunca burada birleştirilir. Birleşik deftere herkes yalnız kendi hücrelerini koyar.
3. Colab'dan GitHub'a kaydetmek için: **Dosya → GitHub'a bir kopya kaydet** → depo `efulii/datamining`, dal `main`, yol `proje2/<dosya adı>.ipynb`.
