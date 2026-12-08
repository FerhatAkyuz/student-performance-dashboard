# Öğrenci Performans Analizi Raporu

_Otomatik üretildi: 08.12.2026 · `python main.py`_

![Dashboard](figures/00_dashboard.png)

## 1. Genel Özet

| Metrik | Değer |
| --- | --- |
| Öğrenci sayısı | 600 |
| Ortalama genel not | 61.1 |
| Medyan genel not | 62.3 |
| Standart sapma | 18.32 |
| Vize / Final ortalaması | 61.04 / 61.14 |
| Geçme oranı | %73.7 |
| Ortalama katsayı (4.0) | 1.46 |
| Ortalama devamsızlık | 5.0 gün |
| Finale girmeyen öğrenci | 15 |

## 2. Temel Bulgular

1. **Devamsızlık başarıyı en güçlü etkileyen değişken.** Devamsızlık ile genel not arasında Pearson r = **-0.63** (Spearman ρ = -0.616). Regresyona göre her ek devamsızlık günü genel notu ortalama **-2.95 puan** değiştiriyor.
2. **0-2 gün devamsızlığı olan öğrencilerin geçme oranı %93**, sınırı aşan öğrencilerde bu oran %0. 35 öğrenci devamsızlık sınırını (12 gün) aştı.
3. **En başarılı bölüm İşletme** (ort. 63.6), **en düşük ortalama Elektrik-Elektronik Mühendisliği** (ort. 58.2). Aradaki fark 5.4 puan.
4. **Sınıf seviyesi arttıkça ortalama yükseliyor:** 1. sınıf 59.0 → 4. sınıf 64.7.
5. **Final, genel notu vizeden daha çok belirliyor** (r = 0.95 vs 0.85); bu, %60 final ağırlığıyla tutarlı.
6. **Dağılım şekli:** çarpıklık -0.38 (hafif sola çarpık), Q1 = 49.2, Q3 = 73.6, IQR = 24.4. IQR yöntemine göre 5 aykırı değer var; bunların 2 tanesi finale girmeyen öğrenciler.

## 3. En Başarılı 10 Öğrenci

| sıra | ogrenci_id | ad_soyad | bolum | sinif | vize | final | devamsizlik | genel_not | harf_notu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 202304001 | Tolga Güneş | İşletme | 4 | 100 | 100 | 3 | 100 | AA |
| 2 | 202405020 | Arda Avcı | Psikoloji | 3 | 100 | 100 | 2 | 100 | AA |
| 3 | 202506011 | Simge Kurt | İktisat | 2 | 100 | 100 | 1 | 100 | AA |
| 4 | 202306002 | Büşra Akın | İktisat | 4 | 98 | 100 | 0 | 99.2 | AA |
| 5 | 202306014 | Seda Sarı | İktisat | 4 | 97 | 100 | 0 | 98.8 | AA |
| 6 | 202304022 | Arda Sarı | İşletme | 4 | 100 | 98 | 1 | 98.8 | AA |
| 7 | 202602029 | Cem Özkan | Elektrik-Elektronik Mühendisliği | 1 | 95 | 100 | 0 | 98 | AA |
| 8 | 202505001 | Ahmet Güneş | Psikoloji | 2 | 99 | 97 | 0 | 97.8 | AA |
| 9 | 202501025 | Simge Çelik | Bilgisayar Mühendisliği | 2 | 98 | 96 | 2 | 96.8 | AA |
| 10 | 202601008 | Duygu Aslan | Bilgisayar Mühendisliği | 1 | 97 | 96 | 2 | 96.4 | AA |

## 4. En Başarısız 10 Öğrenci

| sıra | ogrenci_id | ad_soyad | bolum | sinif | vize | final | devamsizlik | genel_not | harf_notu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 202502009 | Duygu Polat | Elektrik-Elektronik Mühendisliği | 2 | 0 | 0 | 25 | 0 | FF |
| 2 | 202601034 | Onur Ünal | Bilgisayar Mühendisliği | 1 | 0 | 5 | 5 | 3 | FF |
| 3 | 202302005 | Efe Güler | Elektrik-Elektronik Mühendisliği | 4 | 4 | 12 | 16 | 8.8 | FF |
| 4 | 202301004 | Furkan Şahin | Bilgisayar Mühendisliği | 4 | 30 | 0 | 10 | 12 | FF |
| 5 | 202401021 | Derya Sarı | Bilgisayar Mühendisliği | 3 | 17 | 9 | 20 | 12.2 | FF |
| 6 | 202401006 | Mert Özkan | Bilgisayar Mühendisliği | 3 | 8 | 17 | 23 | 13.4 | FF |
| 7 | 202401026 | Hande Demir | Bilgisayar Mühendisliği | 3 | 42 | 0 | 5 | 16.8 | FF |
| 8 | 202605008 | Kaan Turan | Psikoloji | 1 | 28 | 13 | 16 | 19 | FF |
| 9 | 202503025 | İbrahim Keskin | Endüstri Mühendisliği | 2 | 17 | 21 | 21 | 19.4 | FF |
| 10 | 202501002 | Şeyma Akın | Bilgisayar Mühendisliği | 2 | 16 | 22 | 1 | 19.6 | FF |

## 5. Bölümlere Göre Başarı

![Bölümler](figures/02_bar_bolum_ortalamalari.png)

| bolum | ogrenci_sayisi | ortalama_not | medyan_not | std | vize_ort | final_ort | ort_devamsizlik | gecme_orani_% | ort_katsayi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| İşletme | 115 | 63.64 | 64.6 | 17.73 | 64.29 | 63.21 | 4.75 | 80.87 | 1.63 |
| Psikoloji | 88 | 62.43 | 65 | 17.43 | 62.25 | 62.55 | 4.81 | 73.86 | 1.47 |
| Endüstri Mühendisliği | 88 | 61.63 | 65.4 | 17.89 | 60.45 | 62.42 | 5.27 | 73.86 | 1.48 |
| İktisat | 80 | 61.32 | 61.2 | 18.33 | 62.8 | 60.32 | 5.52 | 71.25 | 1.47 |
| Bilgisayar Mühendisliği | 140 | 59.57 | 61.8 | 18.89 | 59.56 | 59.57 | 4.81 | 72.14 | 1.38 |
| Elektrik-Elektronik Mühendisliği | 89 | 58.2 | 59.6 | 19.29 | 57 | 59 | 5.09 | 68.54 | 1.32 |

![Box plot](figures/05_boxplot_bolum_notlari.png)

## 6. Sınıflara Göre Başarı

![Sınıflar](figures/03_bar_sinif_ortalamalari.png)

| sinif | ogrenci_sayisi | ortalama_not | medyan_not | std | vize_ort | final_ort | ort_devamsizlik | gecme_orani_% | ort_katsayi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 183 | 58.97 | 60.6 | 17.44 | 58.19 | 59.5 | 4.83 | 71.58 | 1.3 |
| 2 | 152 | 59.65 | 61.5 | 18.88 | 60.07 | 59.37 | 5.27 | 69.74 | 1.36 |
| 3 | 130 | 62.05 | 62.1 | 18.2 | 62.18 | 61.96 | 5.08 | 76.92 | 1.54 |
| 4 | 135 | 64.7 | 66.4 | 18.55 | 64.91 | 64.56 | 4.86 | 77.78 | 1.7 |

## 7. Devamsızlık ve Başarı İlişkisi

![Devamsızlık](figures/07_scatter_devamsizlik_basari.png)

| devamsizlik_grubu | ogrenci_sayisi | ortalama_not | medyan_not | std | vize_ort | final_ort | ort_devamsizlik | gecme_orani_% | ort_katsayi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0-2 | 173 | 73.7 | 75.6 | 15.2 | 74.31 | 73.29 | 1.3 | 93.06 | 2.3 |
| 3-5 | 218 | 63.06 | 64 | 14.79 | 62.62 | 63.36 | 3.92 | 84.4 | 1.53 |
| 6-8 | 121 | 54.87 | 56.2 | 13.8 | 54.08 | 55.39 | 6.93 | 63.64 | 0.95 |
| 9-12 | 53 | 44.87 | 44.4 | 13.67 | 46.11 | 44.04 | 9.98 | 37.74 | 0.45 |
| 13+ (sınır aşımı) | 35 | 32.74 | 34 | 13.34 | 32.31 | 33.03 | 15.89 | 0 | 0.14 |

![Devamsızlık grupları](figures/08_bar_devamsizlik_gruplari.png)

## 8. Not Dağılımı

![Histogram](figures/01_histogram_not_dagilimi.png)

| harf_notu | ogrenci_sayisi | yuzde |
| --- | --- | --- |
| AA | 30 | 5 |
| BA | 24 | 4 |
| BB | 36 | 6 |
| CB | 48 | 8 |
| CC | 61 | 10.2 |
| DC | 141 | 23.5 |
| DD | 109 | 18.2 |
| FF | 151 | 25.2 |

![Başarı grupları](figures/04_pie_basari_gruplari.png)

### Dönem sonu durum dağılımı

| durum | ogrenci_sayisi | yuzde |
| --- | --- | --- |
| Geçti | 442 | 73.7 |
| Kaldı (Final Barajı) | 84 | 14 |
| Kaldı | 39 | 6.5 |
| Devamsızlıktan Kaldı | 35 | 5.8 |

## 9. Korelasyon Analizi

![Korelasyon](figures/06_heatmap_korelasyon.png)

| index | vize | final | devamsizlik | sinif | genel_not |
| --- | --- | --- | --- | --- | --- |
| vize | 1 | 0.66 | -0.63 | 0.14 | 0.85 |
| final | 0.66 | 1 | -0.55 | 0.09 | 0.95 |
| devamsizlik | -0.63 | -0.55 | 1 | 0 | -0.63 |
| sinif | 0.14 | 0.09 | 0 | 1 | 0.12 |
| genel_not | 0.85 | 0.95 | -0.63 | 0.12 | 1 |

## 10. Öneriler

- **Erken uyarı sistemi:** Dönem ortasında devamsızlığı 6 günü geçen öğrenciler danışmanlarına otomatik bildirilmeli; bu grupta geçme oranı belirgin şekilde düşüyor.
- **Elektrik-Elektronik Mühendisliği için destek:** En düşük ortalamaya sahip bölümde ek çalışma saatleri / akran mentorluğu programı denenebilir.
- **1. sınıf uyum programı:** En düşük ortalama 1. sınıflarda; oryantasyon ve çalışma becerileri atölyeleri faydalı olabilir.
- **Final barajı takibi:** Kalan öğrencilerin önemli bir kısmı final barajına takılıyor; vizesi düşük öğrencilere final öncesi tekrar dersleri önerilebilir.

---
_Not: Veri seti sentetiktir (gerçek öğrencilere ait değildir); `src/generate_dataset.py` ile tekrar üretilebilir._
