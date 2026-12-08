# Proje 2 · Kümeleme, aykırı gözlem, alt grup analizi

Teslim ve sunum: **14. hafta**. Ortak defter: [`BIL545_Proje2.ipynb`](BIL545_Proje2.ipynb) · [Colab'da aç](https://colab.research.google.com/github/efulii/datamining/blob/main/proje2/BIL545_Proje2.ipynb)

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

## Kümeleme atölyesi (Bölüm 1, etkileşimli)

[İstanbul Kümeleme Atölyesi](https://claude.ai/artifact/4qdqCEroPyxHrkpgCbJfkP): 1.1–1.4 adımlarını ayar değiştirerek dene (ölçekleme, sütunlar, k, Hopkins formülü, HDBSCAN boyutu, sızıntı denemesi). Yorumlar, okuma notu ve varsayım defteri Bölüm 1 defterinden alınır.
Kaynak: `atolye/`. Defter değişince: `python atolye/topla.py` (veri.json) ve `python atolye/yap.py` (index.html).

## Görev dağılımı

| Bölüm | Konu | Sorumlu |
|---|---|---|
| Bölüm 1 | Kümeleme | Barış |
| Bölüm 2 | Aykırı gözlem | Kübra |
| Bölüm 3 | Alt grup analizi | Elif |
| Ek paket 1 | Kümeler ve sınıflandırma | Nurseda |
| Ek paket 2 | Popüler konular | Alicem |

## Çalışma düzeni

1. Herkes kendi bölümünü kendi defterinde çalışır (`proje2/BIL545_Proje2_<Bölüm>_<Ad>.ipynb`).
2. Ortak defter (`BIL545_Proje2.ipynb`) şablondur; bölümler hazır olunca burada birleştirilir. Birleşik deftere herkes yalnız kendi hücrelerini koyar.
3. Colab'dan GitHub'a kaydetmek için: **Dosya → GitHub'a bir kopya kaydet** → depo `efulii/datamining`, dal `main`, yol `proje2/<dosya adı>.ipynb`.
