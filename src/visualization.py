"""
Grafik üretimi (Matplotlib + Seaborn).

Üretilen grafikler (reports/figures/):
  01_histogram_not_dagilimi.png       -> Histogram
  02_bar_bolum_ortalamalari.png       -> Bar chart (bölümler)
  03_bar_sinif_ortalamalari.png       -> Bar chart (sınıflar)
  04_pie_basari_gruplari.png          -> Pie chart
  05_boxplot_bolum_notlari.png        -> Box plot
  06_heatmap_korelasyon.png           -> Correlation heatmap
  07_scatter_devamsizlik_basari.png   -> Devamsızlık - başarı ilişkisi
  08_bar_devamsizlik_gruplari.png     -> Devamsızlık gruplarına göre başarı
  00_dashboard.png                    -> Tek sayfalık özet dashboard

Tasarım ilkeleri:
  * Renk körlüğüne uygun, doğrulanmış palet (config.py)
  * Tek seri grafiklerde tek renk (renk = kimlik, sıralama değil)
  * Sade eksenler, açık grid, doğrudan değer etiketleri
"""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")  # Ekransız ortamlarda (CI, sunucu) çalışabilmesi için

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.colors import LinearSegmentedColormap

from src import analysis, config

# Bölüm adlarını grafiklerde kısaltmak için
SHORT_DEPT = {
    "Bilgisayar Mühendisliği": "Bilgisayar Müh.",
    "Elektrik-Elektronik Mühendisliği": "Elektrik-Elk. Müh.",
    "Endüstri Mühendisliği": "Endüstri Müh.",
    "İşletme": "İşletme",
    "Psikoloji": "Psikoloji",
    "İktisat": "İktisat",
}

# Mavi (negatif) - nötr gri - turuncu (pozitif) ıraksak renk skalası
DIVERGING_CMAP = LinearSegmentedColormap.from_list(
    "blue_gray_orange", ["#1c5cab", "#8fb8ea", "#f2f2f2", "#f6a77d", "#c4501a"]
)


def set_style() -> None:
    """Tüm grafikler için ortak görünüm."""
    sns.set_theme(style="whitegrid", font="DejaVu Sans")
    plt.rcParams.update({
        "figure.dpi": 100,
        "savefig.dpi": config.FIGURE_DPI,
        "savefig.bbox": "tight",
        "axes.edgecolor": "#cccccc",
        "axes.labelcolor": config.TEXT_PRIMARY,
        "axes.titleweight": "bold",
        "axes.titlesize": 13,
        "axes.titlepad": 12,
        "axes.labelsize": 10.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "grid.color": config.GRID_COLOR,
        "grid.linewidth": 0.8,
        "xtick.color": config.TEXT_SECONDARY,
        "ytick.color": config.TEXT_SECONDARY,
        "text.color": config.TEXT_PRIMARY,
    })


def _save(fig: plt.Figure, name: str) -> str:
    config.FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    path = config.FIGURES_DIR / name
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return str(path)


def _subtitle(ax: plt.Axes, text: str) -> None:
    ax.text(0, 1.02, text, transform=ax.transAxes, fontsize=9.5,
            color=config.TEXT_SECONDARY, va="bottom")


# ---------------------------------------------------------------------------
# Tekil grafik fonksiyonları (her biri bir Axes'e çizer -> dashboard'da da
# yeniden kullanılabilir)
# ---------------------------------------------------------------------------
def draw_histogram(ax: plt.Axes, df: pd.DataFrame) -> None:
    scores = df["genel_not"]
    sns.histplot(scores, bins=range(0, 105, 5), ax=ax, color=config.COLOR_PRIMARY,
                 edgecolor="white", linewidth=1.5, alpha=0.9, kde=True,
                 line_kws={"linewidth": 2})
    ax.lines[0].set_color("#1c5cab")
    mean, median = scores.mean(), scores.median()
    ax.axvline(mean, color=config.COLOR_ACCENT, linewidth=2, linestyle="-",
               label=f"Ortalama: {mean:.1f}")
    ax.axvline(median, color=config.TEXT_PRIMARY, linewidth=1.5, linestyle="--",
               label=f"Medyan: {median:.1f}")
    ax.axvline(config.PASSING_GRADE, color=config.TEXT_SECONDARY, linewidth=1,
               linestyle=":", label=f"Geçme sınırı: {config.PASSING_GRADE}")
    ax.set_xlim(0, 100)
    ax.set_xlabel("Genel not")
    ax.set_ylabel("Öğrenci sayısı")
    ax.legend(frameon=False, loc="upper left", fontsize=9)


def draw_department_bar(ax: plt.Axes, df: pd.DataFrame) -> None:
    dept = analysis.department_analysis(df).sort_values("ortalama_not")
    labels = [SHORT_DEPT.get(d, d) for d in dept.index]
    bars = ax.barh(labels, dept["ortalama_not"], color=config.COLOR_PRIMARY,
                   height=0.6, edgecolor="white", linewidth=2)
    overall = df["genel_not"].mean()
    ax.axvline(overall, color=config.COLOR_ACCENT, linewidth=1.8)
    ax.text(overall, len(dept) - 0.45, f" genel ort. {overall:.1f}",
            color=config.TEXT_SECONDARY, fontsize=8.5, va="bottom")
    label_x = max(dept["ortalama_not"].max(), overall) + 1.5
    for bar, val, rate in zip(bars, dept["ortalama_not"], dept["gecme_orani_%"]):
        y = bar.get_y() + bar.get_height() / 2
        # Değer çubuğun içinde, geçme oranı ortalama çizgisinin sağında
        ax.text(bar.get_width() - 1.2, y, f"{val:.1f}", va="center", ha="right",
                fontsize=9.5, fontweight="bold", color="white")
        ax.text(label_x, y, f"geçme %{rate:.0f}", va="center", fontsize=9,
                color=config.TEXT_SECONDARY)
    ax.set_xlim(0, max(dept["ortalama_not"]) * 1.3)
    ax.set_xlabel("Ortalama genel not")
    ax.set_ylim(-0.6, len(dept) - 0.1)
    ax.set_ylabel("")
    ax.grid(axis="y", visible=False)


def draw_class_bar(ax: plt.Axes, df: pd.DataFrame) -> None:
    cls = analysis.class_analysis(df)
    labels = [f"{i}. Sınıf" for i in cls.index]
    bars = ax.bar(labels, cls["ortalama_not"], color=config.COLOR_PRIMARY,
                  width=0.6, edgecolor="white", linewidth=2)
    for bar, val, n in zip(bars, cls["ortalama_not"], cls["ogrenci_sayisi"]):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
                f"{val:.1f}", ha="center", fontsize=10, fontweight="bold")
        ax.text(bar.get_x() + bar.get_width() / 2, 3, f"n={n}", ha="center",
                fontsize=9, color="white")
    ax.set_ylim(0, 100)
    ax.set_ylabel("Ortalama genel not")
    ax.set_xlabel("")
    ax.grid(axis="x", visible=False)


def draw_pie(ax: plt.Axes, df: pd.DataFrame) -> None:
    dist = analysis.grade_group_distribution(df)
    colors = config.CATEGORICAL_PALETTE[:len(dist)]
    wedges, _, autotexts = ax.pie(
        dist["ogrenci_sayisi"], labels=None, colors=colors, startangle=90,
        counterclock=False, autopct="%1.1f%%", pctdistance=0.78,
        wedgeprops={"width": 0.45, "edgecolor": "white", "linewidth": 2},
        textprops={"fontsize": 9.5, "color": config.TEXT_PRIMARY},
    )
    for t in autotexts:
        t.set_fontweight("bold")
    ax.legend(wedges, [f"{g} - {n} öğr." for g, n in
                       zip(dist.index, dist["ogrenci_sayisi"])],
              loc="center left", bbox_to_anchor=(1.0, 0.5), frameon=False,
              fontsize=9.5)
    ax.text(0, 0, f"{len(df)}\nöğrenci", ha="center", va="center",
            fontsize=12, fontweight="bold")
    ax.set_aspect("equal")


def draw_boxplot(ax: plt.Axes, df: pd.DataFrame) -> None:
    order = analysis.department_analysis(df).index.tolist()
    sns.boxplot(data=df, x="genel_not", y="bolum", order=order, ax=ax,
                color="#b9d4f4", width=0.55, linewidth=1.2,
                flierprops={"marker": "o", "markersize": 4,
                            "markerfacecolor": config.COLOR_ACCENT,
                            "markeredgecolor": "white"},
                medianprops={"color": "#1c5cab", "linewidth": 2},
                showmeans=True,
                meanprops={"marker": "D", "markerfacecolor": config.COLOR_ACCENT,
                           "markeredgecolor": "white", "markersize": 7})
    ax.set_yticks(range(len(order)), [SHORT_DEPT.get(d, d) for d in order])
    ax.axvline(config.PASSING_GRADE, color=config.TEXT_SECONDARY, linestyle=":",
               linewidth=1)
    ax.set_xlabel("Genel not")
    ax.set_ylabel("")
    ax.set_xlim(-2, 102)


def draw_heatmap(ax: plt.Axes, df: pd.DataFrame, cbar: bool = True) -> None:
    corr = analysis.correlation_matrix(df)
    pretty = {"vize": "Vize", "final": "Final", "devamsizlik": "Devamsızlık",
              "sinif": "Sınıf", "genel_not": "Genel Not"}
    corr = corr.rename(index=pretty, columns=pretty)
    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap=DIVERGING_CMAP,
                vmin=-1, vmax=1, center=0, square=True, linewidths=2,
                linecolor="white", cbar=cbar, ax=ax,
                cbar_kws={"shrink": 0.75, "label": "Pearson r"},
                annot_kws={"fontsize": 10, "color": config.TEXT_PRIMARY})
    ax.tick_params(axis="x", rotation=35)
    plt.setp(ax.get_xticklabels(), ha="right", rotation_mode="anchor")
    ax.tick_params(axis="y", rotation=0)


def draw_absence_scatter(ax: plt.Axes, df: pd.DataFrame) -> None:
    _, stats = analysis.absence_analysis(df)
    jitter = np.random.default_rng(0).uniform(-0.25, 0.25, len(df))
    ax.scatter(df["devamsizlik"] + jitter, df["genel_not"], s=22, alpha=0.55,
               color=config.COLOR_PRIMARY, edgecolors="white", linewidths=0.5)
    xs = np.linspace(0, df["devamsizlik"].max(), 100)
    ax.plot(xs, stats["kesisim"] + stats["egim"] * xs, color=config.COLOR_ACCENT,
            linewidth=2.2, label=f"Regresyon: her gün ≈ {stats['egim']:+.2f} puan")
    ax.axvline(config.MAX_ABSENCE + 0.5, color=config.TEXT_SECONDARY,
               linestyle=":", linewidth=1.2,
               label=f"Devamsızlık sınırı ({config.MAX_ABSENCE})")
    ax.text(0.98, 0.95, f"Pearson r = {stats['pearson_r']:.2f}\n"
                        f"Spearman ρ = {stats['spearman_rho']:.2f}",
            transform=ax.transAxes, ha="right", va="top", fontsize=9.5,
            bbox={"boxstyle": "round,pad=0.4", "facecolor": "white",
                  "edgecolor": "#cccccc"})
    ax.set_xlabel("Devamsızlık (gün)")
    ax.set_ylabel("Genel not")
    ax.set_ylim(-2, 102)
    ax.legend(frameon=False, loc="lower left", fontsize=9)


def draw_absence_bar(ax: plt.Axes, df: pd.DataFrame) -> None:
    table, _ = analysis.absence_analysis(df)
    bars = ax.bar(table.index.astype(str), table["gecme_orani_%"],
                  color=config.COLOR_PRIMARY, width=0.6, edgecolor="white",
                  linewidth=2)
    for bar, rate, avg, n in zip(bars, table["gecme_orani_%"],
                                 table["ortalama_not"], table["ogrenci_sayisi"]):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5,
                f"%{rate:.0f}", ha="center", fontsize=10, fontweight="bold")
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 7,
                f"ort. {avg:.1f} · n={n}", ha="center", fontsize=8.5,
                color=config.TEXT_SECONDARY)
    ax.set_ylim(0, 115)
    ax.set_yticks(range(0, 101, 20))
    ax.set_xlabel("Devamsızlık grubu (gün)")
    ax.set_ylabel("Geçme oranı (%)")
    ax.grid(axis="x", visible=False)


# ---------------------------------------------------------------------------
# Dosyaya kaydeden fonksiyonlar
# ---------------------------------------------------------------------------
def _single(draw_fn, df, name, title, subtitle, figsize=(9, 5.5)) -> str:
    fig, ax = plt.subplots(figsize=figsize)
    draw_fn(ax, df)
    ax.set_title(title, loc="left", pad=26)
    _subtitle(ax, subtitle)
    return _save(fig, name)


def create_dashboard(df: pd.DataFrame) -> str:
    """Tek sayfalık özet dashboard: KPI kartları + 6 grafik."""
    kpi = analysis.summary_statistics(df)
    _, abs_stats = analysis.absence_analysis(df)

    fig = plt.figure(figsize=(18, 15))
    gs = fig.add_gridspec(4, 3, height_ratios=[0.28, 1, 1, 1],
                          hspace=0.5, wspace=0.5, top=0.925, bottom=0.05)

    fig.suptitle("Student Performance Dashboard", x=0.06, y=0.985, ha="left",
                 fontsize=22, fontweight="bold")
    fig.text(0.06, 0.957, f"{kpi['ogrenci_sayisi']} öğrenci · 6 bölüm · "
             f"genel not = vize %{config.VIZE_WEIGHT*100:.0f} + final "
             f"%{config.FINAL_WEIGHT*100:.0f}", fontsize=11,
             color=config.TEXT_SECONDARY)

    # --- KPI kartları ---------------------------------------------------------
    kpis = [
        ("Ortalama not", f"{kpi['ortalama_not']:.1f}"),
        ("Medyan not", f"{kpi['medyan_not']:.1f}"),
        ("Geçme oranı", f"%{kpi['gecme_orani']:.1f}"),
        ("Ort. katsayı (4.0)", f"{kpi['ortalama_katsayi']:.2f}"),
        ("Ort. devamsızlık", f"{kpi['ortalama_devamsizlik']:.1f} gün"),
        ("Devamsızlık–not r", f"{abs_stats['pearson_r']:.2f}"),
    ]
    kpi_ax = fig.add_subplot(gs[0, :])
    kpi_ax.axis("off")
    width = 1 / len(kpis)
    for i, (label, value) in enumerate(kpis):
        x0 = i * width + 0.006
        kpi_ax.add_patch(plt.Rectangle((x0, 0.02), width - 0.012, 0.96,
                                       transform=kpi_ax.transAxes,
                                       facecolor="#f5f8fc", edgecolor="#dde6f0",
                                       linewidth=1.2))
        kpi_ax.text(x0 + 0.015, 0.68, label, transform=kpi_ax.transAxes,
                    fontsize=11, color=config.TEXT_SECONDARY, va="center")
        kpi_ax.text(x0 + 0.015, 0.30, value, transform=kpi_ax.transAxes,
                    fontsize=22, fontweight="bold", va="center")

    panels = [
        (gs[1, 0], draw_histogram, "Not dağılımı"),
        (gs[1, 1], draw_department_bar, "Bölümlere göre ortalama"),
        (gs[1, 2], draw_pie, "Başarı grupları"),
        (gs[2, 0], draw_class_bar, "Sınıflara göre ortalama"),
        (gs[2, 1:], draw_boxplot, "Bölümlere göre not dağılımı (box plot)"),
        (gs[3, 0:2], draw_absence_scatter, "Devamsızlık ve başarı ilişkisi"),
        (gs[3, 2], draw_heatmap, "Korelasyon matrisi"),
    ]
    for spec, fn, title in panels:
        ax = fig.add_subplot(spec)
        if fn is draw_heatmap:
            fn(ax, df, cbar=False)
        else:
            fn(ax, df)
        ax.set_title(title, loc="left", fontsize=13)

    return _save(fig, "00_dashboard.png")


def create_all_figures(df: pd.DataFrame) -> list[str]:
    """Tüm grafikleri üretir ve dosya yollarını döndürür."""
    set_style()
    kpi = analysis.summary_statistics(df)
    _, abs_stats = analysis.absence_analysis(df)
    paths = [
        _single(draw_histogram, df, "01_histogram_not_dagilimi.png",
                "Genel Not Dağılımı",
                f"{len(df)} öğrenci · 5 puanlık aralıklar · KDE eğrisi ile"),
        _single(draw_department_bar, df, "02_bar_bolum_ortalamalari.png",
                "Bölümlere Göre Ortalama Genel Not",
                "Çubuk içinde ortalama, sağda bölümün geçme oranı"),
        _single(draw_class_bar, df, "03_bar_sinif_ortalamalari.png",
                "Sınıflara Göre Ortalama Genel Not",
                "Üst sınıflarda ortalama düzenli olarak artıyor", figsize=(8, 5.5)),
        _single(draw_pie, df, "04_pie_basari_gruplari.png",
                "Harf Notu Başarı Grupları",
                "Öğrencilerin harf notu gruplarına dağılımı", figsize=(9, 5.5)),
        _single(draw_boxplot, df, "05_boxplot_bolum_notlari.png",
                "Bölümlere Göre Not Dağılımı",
                "Kutu: çeyrekler arası aralık · çizgi: medyan · elmas: ortalama",
                figsize=(10, 5.5)),
        _single(draw_heatmap, df, "06_heatmap_korelasyon.png",
                "Korelasyon Matrisi",
                "Pearson korelasyon katsayıları", figsize=(7.5, 6.5)),
        _single(draw_absence_scatter, df, "07_scatter_devamsizlik_basari.png",
                "Devamsızlık ve Başarı İlişkisi",
                f"Güçlü negatif ilişki (r = {abs_stats['pearson_r']:.2f})",
                figsize=(10, 6)),
        _single(draw_absence_bar, df, "08_bar_devamsizlik_gruplari.png",
                "Devamsızlık Gruplarına Göre Geçme Oranı",
                f"Genel geçme oranı: %{kpi['gecme_orani']:.1f}",
                figsize=(9, 5.5)),
        create_dashboard(df),
    ]
    return paths
