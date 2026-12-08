"""
Analiz sonuçlarını dışa aktarır.

* reports/tables/*.csv       -> Her analiz tablosu ayrı CSV olarak
* reports/analysis_report.md -> Bulguların okunabilir Markdown raporu

Rapor tamamen koddan üretilir; veri değişirse `python main.py` ile rapor da
otomatik güncellenir.
"""
from __future__ import annotations

from datetime import date

import pandas as pd

from src import analysis, config


def _md_table(df: pd.DataFrame, index: bool = True) -> str:
    """DataFrame'i ek bağımlılık (tabulate) gerektirmeden Markdown tabloya çevirir."""
    data = df.reset_index() if index else df.copy()
    header = "| " + " | ".join(str(c) for c in data.columns) + " |"
    sep = "| " + " | ".join("---" for _ in data.columns) + " |"
    rows = []
    for _, row in data.iterrows():
        cells = []
        for v in row:
            if isinstance(v, float):
                cells.append(f"{v:.2f}".rstrip("0").rstrip("."))
            else:
                cells.append(str(v))
        rows.append("| " + " | ".join(cells) + " |")
    return "\n".join([header, sep, *rows])


def _skew_text(skew: float) -> str:
    if abs(skew) < 0.2:
        return "yaklaşık simetrik"
    side = "sola" if skew < 0 else "sağa"
    strength = "hafif" if abs(skew) < 0.7 else "belirgin"
    return f"{strength} {side} çarpık"


def export_tables(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Tüm analiz tablolarını hesaplar, CSV olarak kaydeder ve döndürür."""
    abs_table, _ = analysis.absence_analysis(df)
    tables = {
        "top10_ogrenciler": analysis.top_students(df),
        "bottom10_ogrenciler": analysis.bottom_students(df),
        "bolum_analizi": analysis.department_analysis(df),
        "sinif_analizi": analysis.class_analysis(df),
        "devamsizlik_analizi": abs_table,
        "harf_notu_dagilimi": analysis.grade_distribution(df),
        "durum_dagilimi": analysis.status_distribution(df),
        "korelasyon_matrisi": analysis.correlation_matrix(df),
    }
    config.TABLES_DIR.mkdir(parents=True, exist_ok=True)
    for name, table in tables.items():
        table.to_csv(config.TABLES_DIR / f"{name}.csv", encoding="utf-8-sig")
    return tables


def build_markdown_report(df: pd.DataFrame, tables: dict[str, pd.DataFrame]) -> str:
    kpi = analysis.summary_statistics(df)
    shape = analysis.distribution_shape(df)
    _, abs_stats = analysis.absence_analysis(df)
    dept = tables["bolum_analizi"]
    cls = tables["sinif_analizi"]
    abs_table = tables["devamsizlik_analizi"]

    best_dept, worst_dept = dept.index[0], dept.index[-1]
    low_abs = abs_table.iloc[0]
    high_abs = abs_table.iloc[-1]

    lines = [
        "# Öğrenci Performans Analizi Raporu",
        "",
        f"_Otomatik üretildi: {date.today():%d.%m.%Y} · `python main.py`_",
        "",
        "![Dashboard](figures/00_dashboard.png)",
        "",
        "## 1. Genel Özet",
        "",
        "| Metrik | Değer |",
        "| --- | --- |",
        f"| Öğrenci sayısı | {kpi['ogrenci_sayisi']} |",
        f"| Ortalama genel not | {kpi['ortalama_not']} |",
        f"| Medyan genel not | {kpi['medyan_not']} |",
        f"| Standart sapma | {kpi['standart_sapma']} |",
        f"| Vize / Final ortalaması | {kpi['vize_ortalamasi']} / {kpi['final_ortalamasi']} |",
        f"| Geçme oranı | %{kpi['gecme_orani']} |",
        f"| Ortalama katsayı (4.0) | {kpi['ortalama_katsayi']} |",
        f"| Ortalama devamsızlık | {kpi['ortalama_devamsizlik']} gün |",
        f"| Finale girmeyen öğrenci | {kpi['finale_girmeyen']} |",
        "",
        "## 2. Temel Bulgular",
        "",
        f"1. **Devamsızlık başarıyı en güçlü etkileyen değişken.** Devamsızlık ile "
        f"genel not arasında Pearson r = **{abs_stats['pearson_r']}** "
        f"(Spearman ρ = {abs_stats['spearman_rho']}). Regresyona göre her ek "
        f"devamsızlık günü genel notu ortalama **{abs_stats['egim']} puan** "
        f"değiştiriyor.",
        f"2. **0-2 gün devamsızlığı olan öğrencilerin geçme oranı "
        f"%{low_abs['gecme_orani_%']:.0f}**, sınırı aşan öğrencilerde bu oran "
        f"%{high_abs['gecme_orani_%']:.0f}. {abs_stats['sinir_asan_ogrenci']} "
        f"öğrenci devamsızlık sınırını ({config.MAX_ABSENCE} gün) aştı.",
        f"3. **En başarılı bölüm {best_dept}** (ort. {dept.iloc[0]['ortalama_not']:.1f}), "
        f"**en düşük ortalama {worst_dept}** (ort. {dept.iloc[-1]['ortalama_not']:.1f}). "
        f"Aradaki fark {dept.iloc[0]['ortalama_not'] - dept.iloc[-1]['ortalama_not']:.1f} puan.",
        f"4. **Sınıf seviyesi arttıkça ortalama yükseliyor:** 1. sınıf "
        f"{cls.loc[1, 'ortalama_not']:.1f} → 4. sınıf {cls.loc[4, 'ortalama_not']:.1f}.",
        f"5. **Final, genel notu vizeden daha çok belirliyor** (r = "
        f"{tables['korelasyon_matrisi'].loc['final', 'genel_not']:.2f} vs "
        f"{tables['korelasyon_matrisi'].loc['vize', 'genel_not']:.2f}); bu, "
        f"%{config.FINAL_WEIGHT*100:.0f} final ağırlığıyla tutarlı.",
        f"6. **Dağılım şekli:** çarpıklık {shape['carpiklik']} "
        f"({_skew_text(shape['carpiklik'])}), "
        f"Q1 = {shape['q1']}, Q3 = {shape['q3']}, IQR = {shape['iqr']}. "
        f"IQR yöntemine göre {shape['aykiri_deger_sayisi']} aykırı değer var; "
        f"bunların {shape['aykiri_finale_girmeyen']} tanesi finale girmeyen öğrenciler.",
        "",
        "## 3. En Başarılı 10 Öğrenci",
        "",
        _md_table(tables["top10_ogrenciler"].rename_axis("sıra")),
        "",
        "## 4. En Başarısız 10 Öğrenci",
        "",
        _md_table(tables["bottom10_ogrenciler"].rename_axis("sıra")),
        "",
        "## 5. Bölümlere Göre Başarı",
        "",
        "![Bölümler](figures/02_bar_bolum_ortalamalari.png)",
        "",
        _md_table(dept),
        "",
        "![Box plot](figures/05_boxplot_bolum_notlari.png)",
        "",
        "## 6. Sınıflara Göre Başarı",
        "",
        "![Sınıflar](figures/03_bar_sinif_ortalamalari.png)",
        "",
        _md_table(cls),
        "",
        "## 7. Devamsızlık ve Başarı İlişkisi",
        "",
        "![Devamsızlık](figures/07_scatter_devamsizlik_basari.png)",
        "",
        _md_table(abs_table),
        "",
        "![Devamsızlık grupları](figures/08_bar_devamsizlik_gruplari.png)",
        "",
        "## 8. Not Dağılımı",
        "",
        "![Histogram](figures/01_histogram_not_dagilimi.png)",
        "",
        _md_table(tables["harf_notu_dagilimi"]),
        "",
        "![Başarı grupları](figures/04_pie_basari_gruplari.png)",
        "",
        "### Dönem sonu durum dağılımı",
        "",
        _md_table(tables["durum_dagilimi"]),
        "",
        "## 9. Korelasyon Analizi",
        "",
        "![Korelasyon](figures/06_heatmap_korelasyon.png)",
        "",
        _md_table(tables["korelasyon_matrisi"]),
        "",
        "## 10. Öneriler",
        "",
        "- **Erken uyarı sistemi:** Dönem ortasında devamsızlığı 6 günü geçen "
        "öğrenciler danışmanlarına otomatik bildirilmeli; bu grupta geçme oranı "
        "belirgin şekilde düşüyor.",
        f"- **{worst_dept} için destek:** En düşük ortalamaya sahip bölümde ek "
        "çalışma saatleri / akran mentorluğu programı denenebilir.",
        "- **1. sınıf uyum programı:** En düşük ortalama 1. sınıflarda; "
        "oryantasyon ve çalışma becerileri atölyeleri faydalı olabilir.",
        "- **Final barajı takibi:** Kalan öğrencilerin önemli bir kısmı final "
        "barajına takılıyor; vizesi düşük öğrencilere final öncesi tekrar "
        "dersleri önerilebilir.",
        "",
        "---",
        "_Not: Veri seti sentetiktir (gerçek öğrencilere ait değildir); "
        "`src/generate_dataset.py` ile tekrar üretilebilir._",
        "",
    ]
    return "\n".join(lines)


def write_report(df: pd.DataFrame) -> str:
    tables = export_tables(df)
    md = build_markdown_report(df, tables)
    config.REPORT_PATH.write_text(md, encoding="utf-8")
    return str(config.REPORT_PATH)
