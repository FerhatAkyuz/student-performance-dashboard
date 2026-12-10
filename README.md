# 🎓 Student Performance Dashboard

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-11557C)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13-4C72B0)
![Tests](https://img.shields.io/badge/tests-25%20passed-success)
![License](https://img.shields.io/badge/license-MIT-green)

## 👋 Merhaba, yolculuğumun üçüncü durağına hoş geldin!

Veri bilimine adım atalı çok olmadı ve bu proje, bu yolculuktaki **üçüncü adımım**. İlk iki projemde temelleri tanımaya ve gerçek bir veri setinde grupları karşılaştırmaya çalışmıştım; bu sefer biraz daha cesur davranıp ham bir veri setinden başlayarak anlamlı sonuçlar çıkarabilen, baştan sona işleyen bir analiz projesi kurmak istedim.

Bu konuyu seçmemin sebebi basit: Hepimiz bir zamanlar öğrenciydik, vize-final stresini, "bu dönem devamsızlıktan kalır mıyım?" endişesini yaşadık. Bu yüzden verinin anlattığı hikâyeyi gerçekten hissedebileceğim bir konu olsun istedim. Merak ettiğim soru da şuydu: *Bir öğrencinin başarısını asıl ne belirliyor?*

Bu projede veriyi temizlemeyi, doğrulamayı, ondan yeni bilgiler türetmeyi ve bulguları herkesin anlayabileceği grafiklere dönüştürmeyi öğrendim. Kodu da sadece "çalışsın" diye değil, okunabilir, test edilebilir ve tekrar kullanılabilir olsun diye düzenlemeye özen gösterdim.

Mükemmel olmadığını biliyorum, zaten amacım da bu değil. Her projede bir öncekinden biraz daha iyi olmak istiyorum. Önerin, fikrin ya da geri bildirimin varsa issue açman veya bana yazman beni çok mutlu eder. 🙌

---

## 📖 Proje Hakkında

Bir üniversitedeki **600 öğrencinin** vize, final ve devamsızlık verilerini analiz eden, uçtan uca bir **veri analizi projesi**. Proje; veri üretimi, veri doğrulama, özellik türetme, istatistiksel analiz, görselleştirme ve otomatik raporlama adımlarının tamamını tek komutla çalıştırır.

> **Ana soru:** Öğrenci başarısını hangi faktörler belirliyor ve hangi öğrenci grupları risk altında?

![Dashboard](reports/figures/00_dashboard.png)

---

## 📌 İçindekiler

- [Yolculuğumun Üçüncü Durağı](#-merhaba-yolculuğumun-üçüncü-durağına-hoş-geldin)
- [Öne Çıkan Bulgular](#-öne-çıkan-bulgular)
- [Proje Yapısı](#-proje-yapısı)
- [Veri Seti](#-veri-seti)
- [Not Hesaplama Kuralları](#-not-hesaplama-kuralları)
- [Kurulum ve Çalıştırma](#-kurulum-ve-çalıştırma)
- [Yapılan Analizler](#-yapılan-analizler)
- [Grafikler](#-grafikler)
- [Kullanılan Teknikler](#-kullanılan-teknikler)
- [Geliştirme Fikirleri](#-geliştirme-fikirleri)

---

## 🔍 Öne Çıkan Bulgular

| Metrik | Değer |
| --- | --- |
| Öğrenci sayısı | 600 |
| Ortalama genel not | **61.1** (medyan 62.3) |
| Geçme oranı | **%73.7** |
| Devamsızlık – not korelasyonu | **r = -0.63** |
| En başarılı bölüm | İşletme (63.6) |
| En düşük ortalama | Elektrik-Elektronik Müh. (58.2) |

1. **Devamsızlık, başarıyı en güçlü etkileyen değişken.** Her ek devamsızlık günü genel notu ortalama **~3 puan** düşürüyor. 0-2 gün devamsızlığı olan öğrencilerin geçme oranı **%93**, 9-12 gün olanlarda **%38**.
2. **Final belirleyici.** Final notunun genel notla korelasyonu (0.95) vizeden (0.85) yüksek; bu, %60 final ağırlığıyla tutarlı.
3. **Üst sınıflar daha başarılı.** Ortalama 1. sınıfta 59.0 iken 4. sınıfta 64.7'ye çıkıyor.
4. **Bölümler arası fark 5.4 puan.** Bilgisayar ve Elektrik-Elektronik Mühendisliği hem en düşük ortalamaya hem de en geniş not dağılımına (std ≈ 19) sahip.
5. **Kalan öğrencilerin yarısından fazlası final barajına takılıyor** (158 kalan öğrencinin 84'ü).

📄 Tüm tablolar ve bulgular: [`reports/analysis_report.md`](reports/analysis_report.md)

---

## 📁 Proje Yapısı

```
student-performance-dashboard/
│
├── data/
│   ├── raw/
│   │   └── students.csv              # Üretilen ham veri seti (600 öğrenci)
│   └── processed/
│       └── students_processed.csv    # Doğrulanmış + zenginleştirilmiş veri
│
├── notebooks/
│   └── eda.ipynb                     # Adım adım keşifsel veri analizi
│
├── reports/
│   ├── analysis_report.md            # Otomatik üretilen analiz raporu
│   ├── figures/                      # Tüm grafikler (PNG)
│   └── tables/                       # Analiz tabloları (CSV)
│
├── src/
│   ├── __init__.py
│   ├── config.py                     # Yollar, kurallar, renkler (tek merkez)
│   ├── grading.py                    # Genel not, harf notu, geçme/kalma kuralları
│   ├── generate_dataset.py           # Gerçekçi sentetik veri üretimi
│   ├── data_processing.py            # Yükleme, doğrulama, özellik türetme
│   ├── analysis.py                   # İstatistiksel analiz fonksiyonları
│   ├── visualization.py              # Matplotlib / Seaborn grafikleri + dashboard
│   └── report.py                     # CSV tabloları ve Markdown raporu
│
├── tests/
│   └── test_pipeline.py              # 25 birim testi (pytest)
│
├── main.py                           # Tüm pipeline'ı çalıştıran giriş noktası
├── requirements.txt
├── pytest.ini
├── .gitignore
├── LICENSE
└── README.md
```

### Dosyaların görevleri

| Dosya | Görevi |
| --- | --- |
| `main.py` | Pipeline'ı sırayla çalıştırır: veri üret → doğrula/işle → grafik → rapor. Komut satırı argümanları alır. |
| `src/config.py` | Dosya yolları, öğrenci sayısı, bölümler, not ağırlıkları, harf notu aralıkları ve renk paleti. Bir kural değişirse sadece burası değişir. |
| `src/grading.py` | İş kuralları: genel not hesaplama, harf notu, katsayı ve dönem sonu durumu. Veri üretimi ve işleme aynı fonksiyonları kullanır. |
| `src/generate_dataset.py` | Gizli "yetenek" değişkeni, bölüm zorluğu, sınıf etkisi ve devamsızlık ilişkisiyle gerçekçi veri üretir. `seed` sayesinde tekrar üretilebilir. |
| `src/data_processing.py` | Şema, aralık ve tekrar kontrolleri yapar; genel notu yeniden hesaplar; harf notu, durum, başarı grubu, devamsızlık grubu sütunlarını ekler. |
| `src/analysis.py` | Ortalama, top/bottom 10, bölüm-sınıf-devamsızlık analizleri, not dağılımı, korelasyon. Dosya yazmaz, DataFrame döndürür. |
| `src/visualization.py` | 8 ayrı grafik ve tek sayfalık dashboard üretir. Her grafik fonksiyonu bir `Axes`'e çizer, böylece hem tekil hem dashboard'da kullanılır. |
| `src/report.py` | Analiz tablolarını CSV'ye aktarır ve bulguları içeren Markdown raporunu yazar. |
| `tests/test_pipeline.py` | Not kuralları, harf notu sınırları, veri aralıkları, tekrar üretilebilirlik, doğrulama hataları ve analiz çıktıları için testler. |
| `notebooks/eda.ipynb` | Analizin hikâyesini adım adım anlatan, çıktıları görünür Jupyter notebook. |

---

## 🗂 Veri Seti

`data/raw/students.csv` — 600 satır, 8 sütun.

| Sütun | Tip | Açıklama |
| --- | --- | --- |
| `ogrenci_id` | str | Öğrenci numarası: `<giriş yılı><bölüm kodu><sıra>` (ör. `202401007`) |
| `ad_soyad` | str | Öğrencinin adı soyadı |
| `bolum` | str | 6 bölümden biri |
| `sinif` | int | 1-4 |
| `vize` | int | Ara sınav notu (0-100) |
| `final` | int | Final notu (0-100, 0 = sınava girmedi) |
| `devamsizlik` | int | Dönem boyunca devamsızlık (gün) |
| `genel_not` | float | **Otomatik hesaplanır:** `vize × 0.40 + final × 0.60` |

İşleme sonrası eklenen sütunlar (`data/processed/`): `harf_notu`, `katsayi`, `durum`, `gecti`, `finale_girmedi`, `basari_grubu`, `devamsizlik_grubu`.

**Veri nasıl üretildi?** Veri sentetiktir, gerçek kişilere ait değildir. Gerçekçi olması için:
- Her öğrencinin gizli bir akademik yetenek skoru vardır; vize ve final bu skordan türetildiği için birbiriyle ilişkilidir (r ≈ 0.66).
- Devamsızlık yetenekle ters orantılı, sağa çarpık (Poisson) bir dağılıma sahiptir ve notları ayrıca düşürür.
- Bölümlerin zorluk seviyeleri ve sınıf seviyesinin etkisi modele eklenmiştir.
- Öğrencilerin ~%2'si finale girmemiştir.

---

## 📐 Not Hesaplama Kuralları

| Kural | Değer |
| --- | --- |
| Genel not | Vize %40 + Final %60 |
| Geçme notu | 50 |
| Final barajı | 45 |
| Devamsızlık sınırı | 12 gün |

| Harf | AA | BA | BB | CB | CC | DC | DD | FF |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Alt sınır | 90 | 85 | 80 | 75 | 70 | 60 | 50 | 0 |
| Katsayı | 4.0 | 3.5 | 3.0 | 2.5 | 2.0 | 1.5 | 1.0 | 0.0 |

Durum önceliği: **Devamsızlıktan Kaldı → Kaldı (Final Barajı) → Kaldı → Geçti**

---

## 🚀 Kurulum ve Çalıştırma

```bash
# 1. Repoyu klonla
git clone https://github.com/<kullanici-adin>/student-performance-dashboard.git
cd student-performance-dashboard

# 2. Sanal ortam oluştur ve etkinleştir
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Bağımlılıkları yükle
pip install -r requirements.txt

# 4. Tüm pipeline'ı çalıştır
python main.py
```

**Seçenekler**

```bash
python main.py --skip-generate   # Mevcut CSV'yi kullan, yeni veri üretme
python main.py --n 1000          # 1000 öğrencilik veri üret
python main.py --seed 7          # Farklı bir rastgele veri seti üret
```

**Testler**

```bash
pytest -v
```

**Notebook**

```bash
jupyter notebook notebooks/eda.ipynb
```

Örnek konsol çıktısı:

```
============================================================
 ÖĞRENCİ PERFORMANS ÖZETİ
============================================================
 Öğrenci sayısı      : 600
 Ortalama genel not  : 61.1
 Medyan genel not    : 62.3
 Geçme oranı         : %73.7
 Devamsızlık-not r   : -0.63
------------------------------------------------------------
```

---

## 📊 Yapılan Analizler

| # | Analiz | Fonksiyon | Çıktı |
| --- | --- | --- | --- |
| 1 | Ortalama not ve genel özet | `summary_statistics` | Rapor §1 |
| 2 | En başarılı 10 öğrenci | `top_students` | `tables/top10_ogrenciler.csv` |
| 3 | En başarısız 10 öğrenci | `bottom_students` | `tables/bottom10_ogrenciler.csv` |
| 4 | Bölümlere göre başarı | `department_analysis` | `tables/bolum_analizi.csv` |
| 5 | Devamsızlık – başarı ilişkisi | `absence_analysis` | `tables/devamsizlik_analizi.csv` |
| 6 | Sınıflara göre başarı | `class_analysis` | `tables/sinif_analizi.csv` |
| 7 | Not dağılımı | `grade_distribution`, `distribution_shape` | `tables/harf_notu_dagilimi.csv` |
| 8 | Korelasyon | `correlation_matrix` | `tables/korelasyon_matrisi.csv` |

---

## 📈 Grafikler

| Histogram – Not dağılımı | Bar Chart – Bölüm ortalamaları |
| --- | --- |
| ![](reports/figures/01_histogram_not_dagilimi.png) | ![](reports/figures/02_bar_bolum_ortalamalari.png) |

| Pie Chart – Başarı grupları | Box Plot – Bölümlere göre notlar |
| --- | --- |
| ![](reports/figures/04_pie_basari_gruplari.png) | ![](reports/figures/05_boxplot_bolum_notlari.png) |

| Correlation Heatmap | Devamsızlık – Başarı |
| --- | --- |
| ![](reports/figures/06_heatmap_korelasyon.png) | ![](reports/figures/07_scatter_devamsizlik_basari.png) |

| Bar Chart – Sınıf ortalamaları | Devamsızlık gruplarına göre geçme oranı |
| --- | --- |
| ![](reports/figures/03_bar_sinif_ortalamalari.png) | ![](reports/figures/08_bar_devamsizlik_gruplari.png) |

---

## 🛠 Kullanılan Teknikler

- **Veri üretimi:** NumPy ile gizli değişkenli (latent variable) simülasyon, Poisson dağılımı, tekrar üretilebilirlik (`seed`)
- **Veri kalitesi:** Şema kontrolü, aralık kontrolü, tekrar eden kayıt tespiti, özel hata sınıfı
- **Feature engineering:** Harf notu, katsayı, kural tabanlı durum, `pd.cut` ile gruplama, sıralı kategorik değişkenler
- **İstatistik:** Betimsel istatistikler, Pearson & Spearman korelasyonu, en küçük kareler regresyon eğimi, IQR ile aykırı değer tespiti, çarpıklık/basıklık
- **Görselleştirme:** Histogram + KDE, yatay/dikey bar, donut pie, box plot, korelasyon heatmap, scatter + regresyon çizgisi, KPI kartlı dashboard; renk körlüğüne uygun palet
- **Yazılım pratikleri:** Modüler yapı, tek merkezden konfigürasyon, type hint'ler, docstring'ler, CLI argümanları, pytest ile 25 test

---

## 💡 Geliştirme Fikirleri

- [ ] Streamlit ile etkileşimli web dashboard
- [ ] Scikit-learn ile "risk altındaki öğrenci" sınıflandırma modeli
- [ ] Bölümler arası farkın ANOVA / Kruskal-Wallis ile istatistiksel testi
- [ ] Birden fazla dönem verisiyle zaman serisi analizi
- [ ] GitHub Actions ile otomatik test (CI)

---

## 👤 Yazar

FerhatAkyuz — Junior Data Analyst

[LinkedIn](https://linkedin.com/in/Ferhat Akyüz) · [GitHub](https://github.com/FerhatAkyuz) · [E-posta](ferhatakyuz151@icloud.com)

---

## 📄 Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.
