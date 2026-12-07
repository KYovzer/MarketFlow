import csv
from pathlib import Path

file = Path("data/working/olist_order_reviews_dataset.csv")

with file.open("r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)

    rows = list(reader)

print("Колонки:", len(header), header)
print("Количество строк:", len(rows))
print("Пустых строк:", sum(not row or all(x.strip() == "" for x in row) for row in rows))
print("Строк с количеством полей не 7:", sum(len(row) != 7 for row in rows))
print("Последняя строка:", rows[-1])