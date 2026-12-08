"""
Birim testleri: not hesaplama kuralları, veri üretimi ve analiz fonksiyonları.

Çalıştırma:
    pytest -v
"""
import pandas as pd
import pytest

from src import analysis, config
from src.data_processing import DataValidationError, enrich, validate
from src.generate_dataset import generate_students
from src.grading import (calculate_overall_grade, determine_status,
                         letter_to_gpa, to_letter_grade)


@pytest.fixture(scope="module")
def processed_df():
    return enrich(generate_students(n=500, seed=1))


# --- Not hesaplama -----------------------------------------------------------
def test_overall_grade_weights():
    result = calculate_overall_grade(pd.Series([50, 100, 0]), pd.Series([70, 100, 0]))
    assert result.tolist() == [62.0, 100.0, 0.0]


@pytest.mark.parametrize("score,letter", [
    (100, "AA"), (90, "AA"), (89.9, "BA"), (85, "BA"), (80, "BB"),
    (75, "CB"), (70, "CC"), (60, "DC"), (50, "DD"), (49.9, "FF"), (0, "FF"),
])
def test_letter_grade_boundaries(score, letter):
    assert to_letter_grade(score) == letter


def test_letter_to_gpa():
    assert letter_to_gpa("AA") == 4.0
    assert letter_to_gpa("FF") == 0.0


@pytest.mark.parametrize("overall,final,absence,expected", [
    (80, 80, 2, "Geçti"),
    (80, 80, config.MAX_ABSENCE + 1, "Devamsızlıktan Kaldı"),
    (60, 40, 2, "Kaldı (Final Barajı)"),
    (45, 50, 2, "Kaldı"),
])
def test_status_rules(overall, final, absence, expected):
    assert determine_status(overall, final, absence) == expected


# --- Veri üretimi ------------------------------------------------------------
def test_dataset_size_and_columns():
    df = generate_students(n=500, seed=7)
    assert len(df) == 500
    assert list(df.columns) == ["ogrenci_id", "ad_soyad", "bolum", "sinif",
                                "vize", "final", "devamsizlik", "genel_not"]


def test_dataset_is_reproducible():
    a = generate_students(n=100, seed=3)
    b = generate_students(n=100, seed=3)
    pd.testing.assert_frame_equal(a, b)


def test_dataset_values_in_range():
    df = generate_students(n=500, seed=11)
    assert df["vize"].between(0, 100).all()
    assert df["final"].between(0, 100).all()
    assert df["sinif"].isin([1, 2, 3, 4]).all()
    assert df["ogrenci_id"].is_unique
    assert set(df["bolum"]) <= set(config.DEPARTMENTS)


# --- Doğrulama ---------------------------------------------------------------
def test_validation_rejects_out_of_range():
    df = generate_students(n=50, seed=2)
    df.loc[0, "vize"] = 120
    with pytest.raises(DataValidationError):
        validate(df)


def test_validation_rejects_duplicate_ids():
    df = generate_students(n=50, seed=2)
    df.loc[1, "ogrenci_id"] = df.loc[0, "ogrenci_id"]
    with pytest.raises(DataValidationError):
        validate(df)


# --- Analiz ------------------------------------------------------------------
def test_top_and_bottom_students(processed_df):
    top = analysis.top_students(processed_df)
    bottom = analysis.bottom_students(processed_df)
    assert len(top) == 10 and len(bottom) == 10
    assert top["genel_not"].is_monotonic_decreasing
    assert bottom["genel_not"].is_monotonic_increasing
    assert top["genel_not"].min() >= bottom["genel_not"].max()


def test_absence_negatively_correlated(processed_df):
    _, stats = analysis.absence_analysis(processed_df)
    assert stats["pearson_r"] < -0.3


def test_grade_distribution_sums_to_total(processed_df):
    dist = analysis.grade_distribution(processed_df)
    assert dist["ogrenci_sayisi"].sum() == len(processed_df)
    assert dist["yuzde"].sum() == pytest.approx(100, abs=0.5)
