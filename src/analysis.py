"""
İstatistiksel analizler.

Her fonksiyon işlenmiş DataFrame'i alır ve sonuç olarak bir DataFrame veya
sözlük döndürür. Fonksiyonlar dosya yazmaz; böylece notebook'ta, testlerde ve
main.py'de aynı şekilde kullanılabilir.
"""
from __future__ import annotations

import pandas as pd

from src import config

DISPLAY_COLUMNS = ["ogrenci_id", "ad_soyad", "bolum", "sinif",
                   "vize", "final", "devamsizlik", "genel_not", "harf_notu"]


def summary_statistics(df: pd.DataFrame) -> dict:
    """Genel KPI'lar: ortalama, medyan, standart sapma, geçme oranı vb."""
    return {
        "ogrenci_sayisi": int(len(df)),
        "ortalama_not": round(df["genel_not"].mean(), 2),
        "medyan_not": round(df["genel_not"].median(), 2),
        "standart_sapma": round(df["genel_not"].std(), 2),
        "en_yuksek_not": round(df["genel_not"].max(), 1),
        "en_dusuk_not": round(df["genel_not"].min(), 1),
        "vize_ortalamasi": round(df["vize"].mean(), 2),
        "final_ortalamasi": round(df["final"].mean(), 2),
        "ortalama_devamsizlik": round(df["devamsizlik"].mean(), 2),
        "gecme_orani": round(df["gecti"].mean() * 100, 1),
        "ortalama_katsayi": round(df["katsayi"].mean(), 2),
        "finale_girmeyen": int(df["finale_girmedi"].sum()),
    }


def top_students(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """En yüksek genel nota sahip n öğrenci (eşitlikte final notu belirler)."""
    return (df.sort_values(["genel_not", "final"], ascending=False)
              .head(n)[DISPLAY_COLUMNS]
              .reset_index(drop=True)
              .rename_axis("sira")
              .pipe(lambda x: x.set_axis(range(1, len(x) + 1))))


def bottom_students(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """En düşük genel nota sahip n öğrenci (eşitlikte final notu belirler)."""
    return (df.sort_values(["genel_not", "final"], ascending=True)
              .head(n)[DISPLAY_COLUMNS]
              .reset_index(drop=True)
              .pipe(lambda x: x.set_axis(range(1, len(x) + 1))))


def _group_summary(df: pd.DataFrame, by: str) -> pd.DataFrame:
    """Bir kırılıma göre başarı özet tablosu."""
    grouped = df.groupby(by, observed=True)
    result = pd.DataFrame({
        "ogrenci_sayisi": grouped.size(),
        "ortalama_not": grouped["genel_not"].mean(),
        "medyan_not": grouped["genel_not"].median(),
        "std": grouped["genel_not"].std(),
        "vize_ort": grouped["vize"].mean(),
        "final_ort": grouped["final"].mean(),
        "ort_devamsizlik": grouped["devamsizlik"].mean(),
        "gecme_orani_%": grouped["gecti"].mean() * 100,
        "ort_katsayi": grouped["katsayi"].mean(),
    })
    return result.round(2)


def department_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Bölümlere göre başarı (ortalamaya göre büyükten küçüğe)."""
    return _group_summary(df, "bolum").sort_values("ortalama_not", ascending=False)


def class_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Sınıf seviyelerine göre başarı."""
    return _group_summary(df, "sinif").sort_index()


def absence_analysis(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Devamsızlık ve başarı ilişkisi.

    Döndürür:
      * Devamsızlık gruplarına göre özet tablo
      * Korelasyon katsayıları ve basit doğrusal regresyon eğimi
    """
    table = _group_summary(df, "devamsizlik_grubu")

    pearson = df["devamsizlik"].corr(df["genel_not"], method="pearson")
    spearman = df["devamsizlik"].corr(df["genel_not"], method="spearman")

    # En küçük kareler ile eğim: her ek devamsızlık günü notu ne kadar değiştiriyor?
    x, y = df["devamsizlik"], df["genel_not"]
    slope = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
    intercept = y.mean() - slope * x.mean()

    stats = {
        "pearson_r": round(pearson, 3),
        "spearman_rho": round(spearman, 3),
        "egim": round(slope, 2),
        "kesisim": round(intercept, 2),
        "sinir_asan_ogrenci": int((df["devamsizlik"] > config.MAX_ABSENCE).sum()),
    }
    return table, stats


def grade_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """Harf notu dağılımı (adet ve yüzde)."""
    order = [letter for _, letter, _ in config.LETTER_GRADES]
    counts = df["harf_notu"].value_counts().reindex(order, fill_value=0)
    return pd.DataFrame({
        "ogrenci_sayisi": counts,
        "yuzde": (counts / counts.sum() * 100).round(1),
    }).rename_axis("harf_notu")


def grade_group_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """Başarı grupları dağılımı (pasta grafiği için)."""
    counts = df["basari_grubu"].value_counts().reindex(config.GRADE_GROUP_ORDER)
    return pd.DataFrame({
        "ogrenci_sayisi": counts,
        "yuzde": (counts / counts.sum() * 100).round(1),
    }).rename_axis("basari_grubu")


def status_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """Geçti / kaldı durumlarının dağılımı."""
    counts = df["durum"].value_counts()
    return pd.DataFrame({
        "ogrenci_sayisi": counts,
        "yuzde": (counts / counts.sum() * 100).round(1),
    }).rename_axis("durum")


def distribution_shape(df: pd.DataFrame) -> dict:
    """Not dağılımının şekli: çarpıklık, basıklık, çeyrekler, aykırı değerler."""
    s = df["genel_not"]
    q1, q3 = s.quantile([0.25, 0.75])
    iqr = q3 - q1
    outliers = s[(s < q1 - 1.5 * iqr) | (s > q3 + 1.5 * iqr)]
    return {
        "q1": round(q1, 1),
        "q3": round(q3, 1),
        "iqr": round(iqr, 1),
        "carpiklik": round(s.skew(), 3),
        "basiklik": round(s.kurt(), 3),
        "aykiri_deger_sayisi": int(len(outliers)),
        "aykiri_finale_girmeyen": int(df.loc[outliers.index, "final"].eq(0).sum()),
    }


def correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Sayısal değişkenler arası Pearson korelasyon matrisi."""
    cols = ["vize", "final", "devamsizlik", "sinif", "genel_not"]
    return df[cols].corr().round(3)
