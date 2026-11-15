# Bölüm 2 · Sınıflandırma ve dürüst model değerlendirme (Barış)

Kod, çıktılar ve yorumların tamamı **`proje1/BIL545_Proje1_Bolum2_Baris.ipynb`** defterinde (2.1–2.5 hücreleri, yorum hücreleri ve Dietterich okuma notu).
Defterin Hazırlık + Bölüm 1 kısmı Kübra'nın V2 defteriyle (ve `BIL545_Proje1_Bolum3_Elif.ipynb` ile) birebir aynıdır; Bölüm 2 hücreleri bunların üzerine çalışır.

**Ortam:** scikit-learn 1.9.1, pandas 3.0.5, `SEED = 42`. Bütün değerlendirmeler `CV_GRUP` ile (ev sahibine göre katmanlı gruplu bölme, 5 kat × 5 tekrar). Ölçüt makro F1.

> **Not (2026-11-15):** Ekibin birleşik defteri `proje1/BIL545_Proje1_Birlesik.ipynb` Colab'da **scikit-learn 1.6.1 / pandas 2.2.3** ile çalıştırıldı. `StratifiedGroupKFold` bölmeleri sürüme bağlı olduğu için oradaki Bölüm 2 sayıları bu sayfadakilerden 0,002–0,005 kadar farklı (ör. RF 0,663 ± 0,014, HistGB 0,667 ± 0,015; HistGB − RF için 5×2 t p = 0,45). Birleşik defterdeki Bölüm 2 yorumları o defterin kendi çıktılarına göre yazıldı. Sonuçlar iki sürümde de aynı: topluluklar önde, HistGB − RF farkı anlamlı değil, RF − LR anlamlı.

## Sonuç özeti

| Bölüm | Sonuç |
|---|---|
| 2.1 Model karşılaştırması | Gradyan artırma 0,670 ± 0,016 · Rastgele orman 0,665 ± 0,016 · Lojistik regresyon 0,630 ± 0,011 · k-NN 0,605 ± 0,010 · Ağaç (yaprak ≥ 20) 0,604 ± 0,016 · Ağaç (sınırsız) 0,567 ± 0,015 · Rastgele tahmin 0,335 |
| 2.2 Karar ağacı | Kök: "en az konaklama > 20 gece?" (25/25 katta). Sağ dal neredeyse tamamen 100 gecelik teklifler (medyan 2.096 TL'ye karşı 4.483 TL) → ölçüm etkisi / vekil hedef |
| 2.3 Optimist yanlılık | `best_score_` 0,613 · iç içe ÇD 0,612 (seçim yanlılığı ≈ 0). Satıra göre ayar +0,067 şişiyor ve daha kötü ağacı seçtiriyor; RF OOB +0,083 şişik |
| 2.4 İstatistiksel test | HistGB − RF (+0,005) **anlamlı değil** (5×2 F p = 0,14; Holm p = 0,076; ev sahibi bootstrap p = 0,10). RF − LR bütün testlerde anlamlı (pozitif kontrol) |
| 2.5 Aktarım | **Rastgele orman** (300 ağaç, yaprak ≥ 2, ayarsız). Kat dışı makro F1 0,664 |

## Dosyalar

| Dosya | İçerik |
|---|---|
| `kod/b2_1_model_karsilastirma.py` | 2.1 hücresi: 8 model, tablo, kutu grafiği, eşli farklar |
| `kod/b2_2_agac_yorumu.py` | 2.2 hücresi: ölçeksiz ağaç hattı, `export_text`, düğüm tablosu, 25 katta kararlılık |
| `kod/b2_3_optimist_yanlilik.py` | 2.3 hücresi: `GridSearchCV` (gruplu) ile iç içe ÇD, aday sayısı eğrisi, satıra göre ayar, OOB |
| `kod/b2_4_istatistiksel_test.py` | 2.4 hücresi: gruplu 5×2 ÇD t (Dietterich) ve F (Alpaydın), düzeltilmiş t, McNemar |
| `kod/b2_4b_duyarlilik.py` | 2.4 devam (sonradan eklenen sağlamlık analizi): 5×2 t pay duyarlılığı, ev sahibi bootstrap, Holm |
| `kod/b2_5_aktarim.py` | 2.5 hücresi: RF hattı, kat dışı tahminler, `p1_*` dosyalarının kaydı ve geri okuma kontrolü |
| `sonuclar/*.png` | 2.1–2.4 grafikleri |
| `sonuclar/p1_protokol.json` | Proje 2 protokolü: dilim sınırları, öznitelikler, bölme, skorlar, sürümler, uyarılar |

`p1_hat.joblib` (37 MB) ve `p1_temiz_veri.csv` (7,8 MB) depoya konmadı (README: veri depoya konmaz); defterin 2.5 hücresi bunları Colab'da üretir.

## Proje 2 ve Bölüm 3 için uyarılar

- Hata ve alt grup analizleri `p1_temiz_veri.csv` içindeki `p1_oof_*` (kat dışı) sütunlarıyla yapılmalı; `p1_hat.joblib`'in eğitim ilanlarına tahmini ezber içerir (makro F1 0,955).
- Yeni bölmelerde `host_id` gruplaması korunmalı.
- "En az konaklama" (kısa dönem / 100+ gece) ayrı bir alt grup ya da veri küpü boyutu olarak ele alınmalı.
- `CV_GRUP` bölmeleri scikit-learn sürümüne bağlı; 1.9.1 dışında skorlar yaklaşık 0,005 oynayabilir.
