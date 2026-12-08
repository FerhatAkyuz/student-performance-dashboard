"""
Gerçekçi, sentetik öğrenci veri seti üretir.

Veri gerçek kişilere ait değildir. Ancak gerçek bir üniversite veri setinin
özelliklerini taşıyacak şekilde tasarlanmıştır:

* Her öğrencinin gizli bir "akademik yetenek" değeri vardır; vize ve final
  bu değerden beslenir, bu yüzden iki sınav birbiriyle ilişkilidir.
* Devamsızlık, yetenekle ters orantılıdır ve notları ayrıca düşürür.
* Bölümlerin zorluk seviyeleri farklıdır (config.DEPARTMENTS).
* Üst sınıflarda ortalama hafifçe yükselir (öğrenciler sisteme alışır).
* Öğrencilerin küçük bir kısmı finale girmemiştir (final = 0).

Çalıştırma:
    python -m src.generate_dataset
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from src import config
from src.grading import calculate_overall_grade

FIRST_NAMES = [
    "Ahmet", "Mehmet", "Mustafa", "Ali", "Hüseyin", "Hasan", "İbrahim", "Emre",
    "Burak", "Can", "Cem", "Deniz", "Efe", "Eren", "Furkan", "Kerem", "Mert",
    "Onur", "Oğuz", "Serkan", "Tolga", "Umut", "Yusuf", "Baran", "Arda",
    "Berk", "Kaan", "Emir", "Ömer", "Selim", "Ayşe", "Fatma", "Zeynep", "Elif",
    "Merve", "Büşra", "Esra", "Seda", "Gizem", "Ece", "İrem", "Defne", "Derya",
    "Ebru", "Hande", "Melis", "Nazlı", "Pelin", "Selin", "Sena", "Şeyma",
    "Tuğba", "Yağmur", "Zehra", "Buse", "Ceren", "Duygu", "Eylül", "Gamze",
    "Simge",
]

LAST_NAMES = [
    "Yılmaz", "Kaya", "Demir", "Şahin", "Çelik", "Yıldız", "Yıldırım", "Öztürk",
    "Aydın", "Özdemir", "Arslan", "Doğan", "Kılıç", "Aslan", "Çetin", "Kara",
    "Koç", "Kurt", "Özkan", "Şimşek", "Polat", "Erdoğan", "Güneş", "Aksoy",
    "Bulut", "Keskin", "Ünal", "Turan", "Güler", "Tekin", "Korkmaz", "Avcı",
    "Taş", "Bozkurt", "Erdem", "Akın", "Uçar", "Sarı", "Kaplan", "Bayram",
]


def _student_ids(departments: np.ndarray, classes: np.ndarray) -> list[str]:
    """
    Gerçekçi öğrenci numaraları üretir: <giriş yılı><bölüm kodu><sıra no>.
    Örnek: 2024 girişli Bilgisayar Müh. öğrencisi -> 202401007
    """
    ids, counters = [], {}
    for dept, cls in zip(departments, classes):
        entry_year = config.ACADEMIC_YEAR_START - (cls - 1)
        dept_code = config.DEPARTMENTS[dept][0]
        key = (entry_year, dept_code)
        counters[key] = counters.get(key, 0) + 1
        ids.append(f"{entry_year}{dept_code}{counters[key]:03d}")
    return ids


def generate_students(n: int = config.N_STUDENTS,
                      seed: int = config.RANDOM_SEED) -> pd.DataFrame:
    """n öğrencilik veri setini üretir ve DataFrame olarak döndürür."""
    rng = np.random.default_rng(seed)

    # --- Demografik alanlar -------------------------------------------------
    dept_names = list(config.DEPARTMENTS)
    dept_weights = np.array([0.22, 0.16, 0.15, 0.18, 0.14, 0.15])
    departments = rng.choice(dept_names, size=n, p=dept_weights)
    # Üst sınıflarda öğrenci sayısı bir miktar azalır (ayrılma / uzatma)
    classes = rng.choice([1, 2, 3, 4], size=n, p=[0.30, 0.26, 0.23, 0.21])

    full_names = [f"{rng.choice(FIRST_NAMES)} {rng.choice(LAST_NAMES)}"
                  for _ in range(n)]

    # --- Gizli değişkenler ----------------------------------------------------
    ability = rng.normal(0, 1, size=n)                       # akademik yetenek
    dept_effect = np.array([config.DEPARTMENTS[d][1] for d in departments])
    class_effect = (classes - 1) * 1.5                        # üst sınıf bonusu

    # --- Devamsızlık: yetenekle ters orantılı, sağa çarpık dağılım ------------
    absence_rate = np.exp(1.45 - 0.45 * ability + rng.normal(0, 0.35, n))
    absence = rng.poisson(absence_rate).clip(0, 25)

    # --- Sınav notları --------------------------------------------------------
    base = 64 + 13 * ability + dept_effect + class_effect - 0.9 * absence
    vize = base + rng.normal(0, 9, n)
    final = base + 2 + rng.normal(0, 10, n)   # final hafif daha kapsamlı

    vize = np.clip(np.round(vize), 0, 100).astype(int)
    final = np.clip(np.round(final), 0, 100).astype(int)

    # Öğrencilerin ~%2'si finale girmedi -> final notu 0
    absent_from_final = rng.random(n) < 0.02
    final[absent_from_final] = 0

    df = pd.DataFrame({
        "ogrenci_id": _student_ids(departments, classes),
        "ad_soyad": full_names,
        "bolum": departments,
        "sinif": classes,
        "vize": vize,
        "final": final,
        "devamsizlik": absence,
    })
    # Genel not otomatik hesaplanır (vize %40 + final %60)
    df["genel_not"] = calculate_overall_grade(df["vize"], df["final"])

    return df.sort_values("ogrenci_id").reset_index(drop=True)


def main() -> None:
    df = generate_students()
    config.RAW_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(config.RAW_DATA_PATH, index=False, encoding="utf-8")
    print(f"[OK] {len(df)} öğrencilik veri seti oluşturuldu -> "
          f"{config.RAW_DATA_PATH.relative_to(config.ROOT_DIR)}")


if __name__ == "__main__":
    main()
