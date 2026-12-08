"""
Not hesaplama kuralları.

Genel not, harf notu ve geçme/kalma durumu bu modülde hesaplanır. Veri üretimi
ve veri işleme adımları aynı fonksiyonları kullanır; böylece kural tek bir
yerde tanımlı olur.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from src import config


def calculate_overall_grade(vize: pd.Series, final: pd.Series) -> pd.Series:
    """Genel notu vize %40 + final %60 ağırlığıyla hesaplar (1 ondalık)."""
    overall = vize * config.VIZE_WEIGHT + final * config.FINAL_WEIGHT
    return overall.round(1)


def to_letter_grade(score: float) -> str:
    """Tek bir genel notu 4'lük sistem harf notuna çevirir."""
    if pd.isna(score):
        return np.nan
    for lower_bound, letter, _ in config.LETTER_GRADES:
        if score >= lower_bound:
            return letter
    return "FF"


def letter_to_gpa(letter: str) -> float:
    """Harf notunu katsayıya (4.0 sistemi) çevirir."""
    mapping = {letter: gpa for _, letter, gpa in config.LETTER_GRADES}
    return mapping.get(letter, np.nan)


def determine_status(overall: float, final: float, absence: int) -> str:
    """
    Öğrencinin dönem sonu durumunu belirler.

    Öncelik sırası:
      1. Devamsızlık sınırı aşıldıysa  -> "Devamsızlıktan Kaldı"
      2. Final barajın altındaysa       -> "Kaldı (Final Barajı)"
      3. Genel not geçme notunun altında -> "Kaldı"
      4. Aksi halde                     -> "Geçti"
    """
    if absence > config.MAX_ABSENCE:
        return "Devamsızlıktan Kaldı"
    if final < config.MIN_FINAL_SCORE:
        return "Kaldı (Final Barajı)"
    if overall < config.PASSING_GRADE:
        return "Kaldı"
    return "Geçti"
