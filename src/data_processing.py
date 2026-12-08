"""
Veri yükleme, doğrulama ve zenginleştirme (feature engineering).

Adımlar:
  1. Ham CSV'yi yükle
  2. Şema ve değer aralığı kontrollerini yap (veri kalitesi)
  3. Genel notu kurala göre yeniden hesapla (ham veriye körü körüne güvenme)
  4. Türetilmiş sütunları ekle: harf notu, katsayı, durum, başarı grubu,
     devamsızlık grubu
  5. İşlenmiş veriyi data/processed altına kaydet
"""
from __future__ import annotations

import pandas as pd

from src import config
from src.grading import (calculate_overall_grade, determine_status,
                         letter_to_gpa, to_letter_grade)

REQUIRED_COLUMNS = [
    "ogrenci_id", "ad_soyad", "bolum", "sinif",
    "vize", "final", "devamsizlik", "genel_not",
]


class DataValidationError(ValueError):
    """Veri seti beklenen şemaya veya kurallara uymadığında fırlatılır."""


def load_raw_data(path=config.RAW_DATA_PATH) -> pd.DataFrame:
    """Ham veri setini doğru veri tipleriyle yükler."""
    return pd.read_csv(path, dtype={"ogrenci_id": str}, encoding="utf-8")


def validate(df: pd.DataFrame) -> list[str]:
    """
    Veri kalitesi kontrollerini yapar.
    Kritik hatalarda DataValidationError fırlatır, küçük sorunları uyarı
    listesi olarak döndürür.
    """
    missing_cols = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing_cols:
        raise DataValidationError(f"Eksik sütunlar: {sorted(missing_cols)}")

    if df["ogrenci_id"].duplicated().any():
        raise DataValidationError("Tekrarlayan öğrenci numaraları var.")

    for col in ["vize", "final"]:
        if not df[col].between(0, 100).all():
            raise DataValidationError(f"'{col}' 0-100 aralığı dışında değer içeriyor.")

    if not df["sinif"].isin([1, 2, 3, 4]).all():
        raise DataValidationError("'sinif' sadece 1-4 olabilir.")

    if (df["devamsizlik"] < 0).any():
        raise DataValidationError("Devamsızlık negatif olamaz.")

    warnings = []
    null_counts = df[REQUIRED_COLUMNS].isna().sum()
    for col, cnt in null_counts[null_counts > 0].items():
        warnings.append(f"'{col}' sütununda {cnt} eksik değer var.")

    unknown = set(df["bolum"]) - set(config.DEPARTMENTS)
    if unknown:
        warnings.append(f"Tanımsız bölüm(ler): {sorted(unknown)}")

    return warnings


def enrich(df: pd.DataFrame) -> pd.DataFrame:
    """Analiz için türetilmiş sütunları ekler."""
    out = df.copy()

    # Ad soyad gibi metin alanlarında boşluk temizliği
    out["ad_soyad"] = out["ad_soyad"].str.strip()
    out["bolum"] = out["bolum"].str.strip()

    # Genel not kuraldan yeniden hesaplanır
    out["genel_not"] = calculate_overall_grade(out["vize"], out["final"])

    out["harf_notu"] = out["genel_not"].apply(to_letter_grade)
    out["katsayi"] = out["harf_notu"].apply(letter_to_gpa)
    out["durum"] = [
        determine_status(g, f, a)
        for g, f, a in zip(out["genel_not"], out["final"], out["devamsizlik"])
    ]
    out["gecti"] = out["durum"].eq("Geçti")
    out["finale_girmedi"] = out["final"].eq(0)

    out["basari_grubu"] = pd.Categorical(
        out["harf_notu"].map(config.GRADE_GROUPS),
        categories=config.GRADE_GROUP_ORDER,
        ordered=True,
    )
    out["devamsizlik_grubu"] = pd.cut(
        out["devamsizlik"],
        bins=config.ABSENCE_BINS,
        labels=config.ABSENCE_LABELS,
    )
    return out


def run_pipeline(save: bool = True) -> pd.DataFrame:
    """Yükle -> doğrula -> zenginleştir -> kaydet."""
    raw = load_raw_data()
    warnings = validate(raw)
    for w in warnings:
        print(f"[UYARI] {w}")

    processed = enrich(raw)

    if save:
        config.PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        processed.to_csv(config.PROCESSED_DATA_PATH, index=False, encoding="utf-8")
        print(f"[OK] İşlenmiş veri kaydedildi -> "
              f"{config.PROCESSED_DATA_PATH.relative_to(config.ROOT_DIR)}")
    return processed


if __name__ == "__main__":
    run_pipeline()
