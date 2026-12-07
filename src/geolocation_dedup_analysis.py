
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

    # Удаляем только полные дубликаты из временной копии DataFrame
    deduplicated = df.drop_duplicates()

    # Уникальные комбинации ZIP + координаты
    unique_zip_coordinates = deduplicated[
        [zip_col, lat_col, lng_col]
    ].drop_duplicates()

    summary = pd.DataFrame(
        [
            {
                "metric": "raw_rows",
                "value": len(df),
            },
            {
                "metric": "rows_after_exact_deduplication",
                "value": len(deduplicated),
            },
            {
                "metric": "removed_exact_duplicates",
                "value": len(df) - len(deduplicated),
            },
            {
                "metric": "unique_zip_coordinate_records",
                "value": len(unique_zip_coordinates),
            },
            {
                "metric": "rows_redundant_after_zip_coordinate_deduplication",
                "value": len(deduplicated) - len(unique_zip_coordinates),
            },
        ]
    )

    summary.to_csv(
        OUTPUT_DIR / "geolocation_dedup_analysis.csv",
        index=False,
    )

    print("\n========== GEOLOCATION DEDUP ANALYSIS ==========")
    print(summary.to_string(index=False))

    print("\nReport saved to docs/data_quality/")


if __name__ == "__main__":
    main()
