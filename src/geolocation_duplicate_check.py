
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_ROOT / "data" / "raw" / "olist_geolocation_dataset.csv"
OUTPUT_DIR = PROJECT_ROOT / "docs" / "data_quality"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    df = pd.read_csv(DATA_PATH)

    zip_col = "geolocation_zip_code_prefix"
    lat_col = "geolocation_lat"
    lng_col = "geolocation_lng"

    total_rows = len(df)

    # Полные дубликаты: совпадают все столбцы
    exact_duplicate_count = df.duplicated().sum()

    # Уникальные ZIP-префиксы
    unique_zip_count = df[zip_col].nunique()

    # Уникальные пары координат
    unique_coordinate_count = df[
        [lat_col, lng_col]
    ].drop_duplicates().shape[0]

    # Уникальные комбинации ZIP + координаты
    zip_coordinates = df[
        [zip_col, lat_col, lng_col]
    ].drop_duplicates()

    # Количество различных координат для каждого ZIP-префикса
    zip_stats = (
        zip_coordinates
        .groupby(zip_col)
        .size()
        .reset_index(name="unique_coordinate_count")
    )

    zip_multiple_coordinates = (
        zip_stats["unique_coordinate_count"] > 1
    ).sum()

    summary = pd.DataFrame(
        [
            {
                "metric": "total_rows",
                "value": total_rows,
            },
            {
                "metric": "exact_duplicate_rows",
                "value": exact_duplicate_count,
            },
            {
                "metric": "exact_duplicate_percentage",
                "value": round(
                    exact_duplicate_count / total_rows * 100,
                    2,
                ),
            },
            {
                "metric": "unique_zip_prefixes",
                "value": unique_zip_count,
            },
            {
                "metric": "unique_coordinate_pairs",
                "value": unique_coordinate_count,
            },
            {
                "metric": "zip_prefixes_with_multiple_coordinates",
                "value": zip_multiple_coordinates,
            },
        ]
    )

    # Примеры полных дубликатов
    exact_duplicates = df[
        df.duplicated(keep=False)
    ].head(100)

    # ZIP-префиксы с наибольшим числом координат
    top_zip_prefixes = zip_stats.sort_values(
        "unique_coordinate_count",
        ascending=False,
    ).head(20)

    summary.to_csv(
        OUTPUT_DIR / "geolocation_duplicate_summary.csv",
        index=False,
    )

    zip_stats.to_csv(
        OUTPUT_DIR / "geolocation_zip_prefix_stats.csv",
        index=False,
    )

    exact_duplicates.to_csv(
        OUTPUT_DIR / "geolocation_exact_duplicate_samples.csv",
        index=False,
    )

    top_zip_prefixes.to_csv(
        OUTPUT_DIR / "geolocation_top_zip_prefixes.csv",
        index=False,
    )

    print("\n========== GEOLOCATION DUPLICATE CHECK ==========")
    print(summary.to_string(index=False))

    print("\nTop ZIP prefixes with multiple coordinates:")
    print(top_zip_prefixes.to_string(index=False))

    print("\nReports saved to docs/data_quality/")


if __name__ == "__main__":
    main()
