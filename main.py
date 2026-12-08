"""
Student Performance Dashboard - uçtan uca pipeline.

Kullanım:
    python main.py                 # Veriyi üret + işle + analiz + grafik + rapor
    python main.py --skip-generate # Mevcut data/raw/students.csv ile çalış
    python main.py --n 1000        # 1000 öğrencilik yeni veri üret
"""
from __future__ import annotations

import argparse

from src import analysis, config
from src.data_processing import run_pipeline
from src.generate_dataset import generate_students
from src.report import write_report
from src.visualization import create_all_figures


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Öğrenci performans analizi")
    parser.add_argument("--skip-generate", action="store_true",
                        help="Veri üretimini atla, mevcut ham veriyi kullan")
    parser.add_argument("--n", type=int, default=config.N_STUDENTS,
                        help="Üretilecek öğrenci sayısı (varsayılan: 600)")
    parser.add_argument("--seed", type=int, default=config.RANDOM_SEED,
                        help="Rastgelelik tohumu (varsayılan: 42)")
    return parser.parse_args()


def print_console_summary(df) -> None:
    kpi = analysis.summary_statistics(df)
    _, abs_stats = analysis.absence_analysis(df)
    print("\n" + "=" * 60)
    print(" ÖĞRENCİ PERFORMANS ÖZETİ")
    print("=" * 60)
    print(f" Öğrenci sayısı      : {kpi['ogrenci_sayisi']}")
    print(f" Ortalama genel not  : {kpi['ortalama_not']}")
    print(f" Medyan genel not    : {kpi['medyan_not']}")
    print(f" Geçme oranı         : %{kpi['gecme_orani']}")
    print(f" Devamsızlık-not r   : {abs_stats['pearson_r']}")
    print("-" * 60)
    print(" Bölüm ortalamaları:")
    for dept, row in analysis.department_analysis(df).iterrows():
        print(f"   {dept:<34} {row['ortalama_not']:>6.2f}")
    print("-" * 60)
    print(" En başarılı 3 öğrenci:")
    for i, row in analysis.top_students(df, 3).iterrows():
        print(f"   {i}. {row['ad_soyad']:<20} {row['bolum']:<34} {row['genel_not']}")
    print("=" * 60 + "\n")


def main() -> None:
    args = parse_args()

    print("[1/4] Veri seti hazırlanıyor...")
    if not args.skip_generate:
        df_raw = generate_students(n=args.n, seed=args.seed)
        config.RAW_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        df_raw.to_csv(config.RAW_DATA_PATH, index=False, encoding="utf-8")
        print(f"      {len(df_raw)} öğrenci üretildi.")

    print("[2/4] Veri doğrulanıyor ve işleniyor...")
    df = run_pipeline()

    print("[3/4] Grafikler oluşturuluyor...")
    paths = create_all_figures(df)
    print(f"      {len(paths)} grafik -> reports/figures/")

    print("[4/4] Rapor ve tablolar yazılıyor...")
    write_report(df)
    print("      reports/analysis_report.md + reports/tables/*.csv")

    print_console_summary(df)


if __name__ == "__main__":
    main()
