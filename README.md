# BIL545 · Veri Madenciliğinde İleri Konular · 2026–2027 Güz

**Konu:** 9.19 İstanbul'da Airbnb ilanları  
**Soru (tek cümle):** Bir ilanın yapısal, konum ve ev sahibi özelliklerinden fiyat dilimi (ucuz / orta / pahalı) ne kadar doğru tahmin edilebilir ve bunu hangi özellikler belirler?  
**Hedef:** Fiyat dilimi (`price` sütunundan türetilen sınıflar)  
**Grup tipi:** 5 kişi (temel kapsam + Ek paket 1 + Ek paket 2)

## Grup
| | Ad Soyad | Öğrenci No |
|---|---|---|
| Üye 1 | Nurseda Akgül | 244329048 |
| Üye 2 | Kübra Girit Kopuz | 244329057 |
| Üye 3 | Barış Refik Aykent | 244329058 |
| Üye 4 | Elif Öztürk | 244329059 |
| Üye 5 | Alicem Elverdi | 244329066 |

**Grup adı:** Grup04  
**Ekip sözcüsü:** Barış Refik Aykent

## Veri kümesi ve lisans
| Alan | Bilgi |
|---|---|
| Kaynak | [Inside Airbnb](http://insideairbnb.com/get-the-data/): İstanbul, Marmara, Türkiye |
| Dosya | `listings.csv.gz` (detaylı ilan dosyası, ≈75 sütun) |
| Anlık görüntü tarihi | `2026-09-25` (dönem boyunca sabit) |
| Lisans | CC BY 4.0 |

## Verinin indirilmesi
Veri depoya konmaz. Proje 1 defterinin "Veriyi yükleme" hücresi dosyayı şu adresten indirir:

```
https://data.insideairbnb.com/turkey/marmara/istanbul/<SNAPSHOT>/data/listings.csv.gz
```

Proje 2 de veriyi depoda tutmaz: ortak defterin "Proje 1'den devralınanlar" hücresi ham veriyi aynı adresten indirip Proje 1'in temizlenmiş verisini, modelini ve kat dışı tahminlerini oturumda yeniden üretir.

## Depo yapısı ve defterlerin çalıştırılması

| Klasör | İçerik | Teslim | Ayrıntı |
|---|---|---|---|
| `proje1/` | Proje 1 · fiyat dilimi sınıflandırması (vize) | 8. hafta | [`proje1/README.md`](proje1/README.md) |
| `proje2/` | Proje 2 · kümeleme, aykırı gözlem, alt grup ve adillik (final) | 14. hafta (en geç 5 Ocak 2027) | [`proje2/README.md`](proje2/README.md) |

1. Defteri Colab'da açın: [Proje 1](https://colab.research.google.com/github/efulii/datamining/blob/main/proje1/BIL545_Proje1_Birlesik.ipynb) · [Proje 2](https://colab.research.google.com/github/efulii/datamining/blob/main/proje2/BIL545_Proje2.ipynb).
2. **Çalışma Zamanı → Tümünü çalıştır.** Sürümler ilk hücrede yazdırılır (scikit-learn 1.6.1, pandas 2.2.3), tohum `SEED = 42`. Proje 2 defteri baştan sona yaklaşık 21 dakikada hatasız çalışıyor.

## Sonuç özeti

**Proje 1:** Rastgele orman fiyat dilimini makro F1 0,663 ile tahmin ediyor (rastgele tahmin 0,334). En önemli girdiler en az konaklama süresi, evin büyüklüğü, lisans durumu ve konum; en büyük tuzak aynı ev sahibinin benzer ilanları (veriyi ev sahibine göre bölmezsek skor yaklaşık 8 puan şişiyor). Ayrıntı: [`proje1/README.md`](proje1/README.md).

**Proje 2:** Proje 1 modeline ve verisine üç yeni açıdan baktık. Kısaca:

| Soru | Ne bulduk? |
|---|---|
| **İlanlar doğal gruplara ayrılıyor mu?** (Bölüm 1) | Evet: fiyatı hiç görmeden, yalnız evin yapısıyla 4 kararlı grup çıktı (küçük ve az donanımlı, küçük ve donanımlı, aile tipi daire, büyük grup evi). Fiyat bu gruplarda düzenli artıyor. Ama gruplar fiyatı yalnız kişi kapasitesinden daha iyi açıklamıyor; değerleri ilanları tanımlamakta. |
| **Sıra dışı ilanlar ne?** (Bölüm 2) | En aykırı 20 ilanın 12'si veri hatası (yanlış fiyat ya da otelin bütününü tek ilanda gösteren yapı bilgisi). Bu ilanları eğitimden çıkarmak modeli değiştirmiyor: model bu hatalara karşı dayanıklı. |
| **Model bazı gruplara haksızlık ediyor mu?** (Bölüm 3) | Ortalama hata gruplar arasında benzer, ama yönü değişiyor. En büyük fark süper ev sahiplerinde: gerçekten pahalı ilanlarını, diğer ev sahiplerine göre çok daha sık "pahalı" buluyor (fark 0,263). Gruba göre eşikle fark 0,043'e iniyor, bedeli küçük (makro F1'de −0,011). |
| **Grup bilgisi modele yardım eder mi?** (Ek paket 1) | Hayır: grup etiketini eklemek ya da her gruba ayrı model kurmak skoru değiştirmiyor. Gruplar modelin nerede zayıf olduğunu gösteriyor: küçük evlerde ucuz, büyüklerde pahalı tahmine kayıyor. |
| **Model neye bakıyor?** (Ek paket 2) | Önce en az konaklama süresine, sonra evin büyüklüğüne ve lisans durumuna. Ev sahibi bilgisinin kendi etkisi yok denecek kadar küçük, ama en az konaklama süresi süper ev sahiplerini kısmen ele veriyor: grup bilgisi modelden çıkarılsa bile dolaylı yoldan kullanılabiliyor. |

**Ortak sonuç:** Model ortalama başarımda sağlam ve veri hatalarına dayanıklı; zayıflığı ortalamada değil, gruplar arasındaki hatanın yönünde.

**Sınırlar:** Fiyat ev sahibinin istediği fiyat, gerçekleşen kira değil. Veri tek bir günün (25 Eylül 2026) fotoğrafı. Bulduklarımız ilişki, neden-sonuç değil. Veride cinsiyet, yaş ya da köken bilgisi yok; adillik yalnız ev sahibine ait özelliklerle ölçüldü.

Grafiklerle anlatım: [İstanbul Airbnb · Proje 2 sayfası](https://claude.ai/artifact/4qdqCEroPyxHrkpgCbJfkP) (Proje 1'in sonucu, bütün bölümler, kritik kodlar, teslim durumu).

## Katkı beyanı (Proje 2)
| Üye | Çalıştığı alt başlıklar ve işler | Sunumda anlattığı alt başlık |
|---|---|---|
| Üye 1 · Nurseda Akgül | Ek paket 1 · Kümeler ve sınıflandırma: E1.1 (kümelere göre hata), E1.2 (küme bilgisi öznitelik olarak, sızıntısız hat), E1.3 (küme başına model); kod, analiz, yorum | Ek paket 1 |
| Üye 2 · Kübra Girit Kopuz | Bölüm 2 · Aykırı gözlem: 2.1 (Isolation Forest ve LOF, iki sıralamanın uyumu), 2.2 (en aykırı 20 ilanın tek tek incelenmesi ve sınıflanması), 2.3 (aykırıları çıkarmanın/işaretlemenin modele etkisi, 5 kurulum × 25 bölme); kod, analiz, yorum; Bölüm 2 okuma notu; varsayım defterinde Bölüm 2 satırları; Proje 1'den devralınanlar ve düzeltmeler | Bölüm 2 (2.1–2.3) |
| Üye 3 · Barış Refik Aykent | Bölüm 1 · Kümeleme: 1.1 (Hopkins eğilimi, sütun karıştırmalı sıfır modelle kıyas, ölçekleme kararı), 1.2 (Ben-Hur kararlılık analizi ve dirsek ile k seçimi), 1.3 (k-ortalamalar ve HDBSCAN karşılaştırması, tekrarlı satırların etkisi), 1.4 (küme profilleri, fiyat dilimiyle dış doğrulama, harita); kod, analiz, yorum; Bölüm 1 okuma notu; varsayım defterinde Bölüm 1 satırları; Ek paket 1 için küme etiketleri (`b1_kumeler.csv`); etkileşimli kümeleme atölyesi; grup bilgisi; sonuç ve sınırlılıklar; ekip sözcüsü olarak birleştirme: bölümlerin ortak deftere taşınması, ortak defterin baştan sona çalıştırılması, README | Bölüm 1 (1.1–1.4) |
| Üye 4 · Elif Öztürk | Bölüm 3 · Alt grup analizi ve adillik: 3.0 (alt grupların tanımı ve gerekçesi), 3.1 (alt gruplarda hata ve adillik ölçütleri), 3.2 (nedenler), 3.3 (gruba göre eşik denemesi); Bölüm 3 okuma notu; varsayım defterinde Bölüm 3 satırları; Tez ve araştırma yönleri | Bölüm 3 (3.0–3.3) |
| Üye 5 · Alicem Elverdi | Ek paket 2 · Popüler konular: E2.0 (seçenek), E2.1 (analiz); model kartı; kod, analiz, yorum | Ek paket 2 |

Proje 1'in katkı beyanı: [`proje1/README.md`](proje1/README.md). Yapay zekâ beyanları her defterin sonundadır.
