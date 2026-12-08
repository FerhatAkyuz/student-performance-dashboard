"""
Proje genelinde kullanılan sabitler ve ayarlar.

Tüm dosya yolları, not hesaplama kuralları ve grafik ayarları tek bir yerde
tutulur. Böylece bir kural değiştiğinde (ör. vize ağırlığı) sadece bu dosya
güncellenir.
"""
from pathlib import Path

# ---------------------------------------------------------------------------
# Dosya yolları
# ---------------------------------------------------------------------------
ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_PATH = DATA_DIR / "raw" / "students.csv"
PROCESSED_DATA_PATH = DATA_DIR / "processed" / "students_processed.csv"
REPORTS_DIR = ROOT_DIR / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"
TABLES_DIR = REPORTS_DIR / "tables"
REPORT_PATH = REPORTS_DIR / "analysis_report.md"

# ---------------------------------------------------------------------------
# Veri üretim ayarları
# ---------------------------------------------------------------------------
RANDOM_SEED = 42          # Aynı veri setinin tekrar üretilebilmesi için
N_STUDENTS = 600          # Gereksinim: en az 500 öğrenci
ACADEMIC_YEAR_START = 2026  # 2026-2027 akademik yılı (1. sınıflar 2026 girişli)

# Bölüm adı -> (öğrenci kimliğindeki kod, zorluk etkisi)
# Zorluk etkisi: bölüm ortalamasını puan olarak aşağı/yukarı kaydırır.
DEPARTMENTS = {
    "Bilgisayar Mühendisliği": ("01", -2.0),
    "Elektrik-Elektronik Mühendisliği": ("02", -4.0),
    "Endüstri Mühendisliği": ("03", 0.0),
    "İşletme": ("04", 3.0),
    "Psikoloji": ("05", 2.0),
    "İktisat": ("06", 1.0),
}

# ---------------------------------------------------------------------------
# Not hesaplama kuralları
# ---------------------------------------------------------------------------
VIZE_WEIGHT = 0.40
FINAL_WEIGHT = 0.60
PASSING_GRADE = 50          # Genel not geçme sınırı
MIN_FINAL_SCORE = 45        # Final barajı
MAX_ABSENCE = 12            # Dönemlik devamsızlık sınırı (ders saati / gün)

# 4'lük sistem harf notu aralıkları (alt sınır dahil)
LETTER_GRADES = [
    (90, "AA", 4.0),
    (85, "BA", 3.5),
    (80, "BB", 3.0),
    (75, "CB", 2.5),
    (70, "CC", 2.0),
    (60, "DC", 1.5),
    (50, "DD", 1.0),
    (0, "FF", 0.0),
]

# Harf notlarının raporlamada kullanılan başarı grupları
GRADE_GROUPS = {
    "AA": "Pekiyi (AA-BA)",
    "BA": "Pekiyi (AA-BA)",
    "BB": "İyi (BB-CB)",
    "CB": "İyi (BB-CB)",
    "CC": "Orta (CC-DC)",
    "DC": "Orta (CC-DC)",
    "DD": "Geçer (DD)",
    "FF": "Başarısız (FF)",
}
GRADE_GROUP_ORDER = [
    "Pekiyi (AA-BA)",
    "İyi (BB-CB)",
    "Orta (CC-DC)",
    "Geçer (DD)",
    "Başarısız (FF)",
]

# Devamsızlık grupları (analizde kullanılır)
ABSENCE_BINS = [-1, 2, 5, 8, 12, 100]
ABSENCE_LABELS = ["0-2", "3-5", "6-8", "9-12", "13+ (sınır aşımı)"]

# ---------------------------------------------------------------------------
# Grafik ayarları (renk körlüğüne uygun, doğrulanmış palet)
# ---------------------------------------------------------------------------
COLOR_PRIMARY = "#257de0"     # Tek seri grafikler (bar, histogram)
COLOR_ACCENT = "#f47230"      # Vurgu çizgileri (ortalama vb.)
CATEGORICAL_PALETTE = [
    "#257de0", "#f47230", "#00b894", "#f2a600",
    "#ee7fac", "#008a17", "#6a4ce2", "#ec4647",
]
TEXT_PRIMARY = "#191919"
TEXT_SECONDARY = "#666666"
GRID_COLOR = "#e6e6e6"
FIGURE_DPI = 150
