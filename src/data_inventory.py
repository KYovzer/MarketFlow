
from pathlib import Path
import pandas as pd

# Путь к исходным данным
DATA_PATH = Path("data/raw")

# Находим все CSV-файлы
csv_files = list(DATA_PATH.glob("*.csv"))

inventory = []

for file in csv_files:
    print(f"\nProcessing: {file.name}")

    # Читаем CSV
    df = pd.read_csv(file)

    # Собираем информацию
    inventory.append({
        "table_name": file.stem,
        "rows": len(df),
        "columns_count": len(df.columns),
        "columns": ", ".join(df.columns),
        "data_types": ", ".join(
            f"{col}: {dtype}"
            for col, dtype in df.dtypes.items()
        ),
        "missing_values": int(df.isnull().sum().sum())
    })

# Создаём итоговую таблицу
result = pd.DataFrame(inventory)

# Создаём папку для отчётов
output_path = Path("docs/data_inventory.csv")

result.to_csv(output_path, index=False)

print("\n========== DATA INVENTORY ==========")
print(result[["table_name", "rows", "columns_count", "missing_values"]])

print(f"\nReport saved to: {output_path}")
