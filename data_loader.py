"""
Скрипт для первичной загрузки и сохранения датасета
"""
import gdown
import pandas as pd
from pathlib import Path
from etl.extract import cast_types

FILE_ID = "1DOeTDP_pXucQPUl2GR0uTaNKJzYvOjC6"
CSV_FILE = Path("mixed_desc.csv")
PARQUET_FILE = Path("mixed_desc.parquet")

def download_csv() -> Path:
    if not CSV_FILE.exists():
        print("Скачиваем датасет...")
        downloaded = gdown.download(id=FILE_ID, output=str(CSV_FILE), quiet=False)
        if downloaded is None:
            CSV_FILE.unlink(missing_ok=True)
            raise RuntimeError("Не удалось скачать файл.")
    else:
        print("Датасет уже скачан локально.")
    return CSV_FILE

def show_head(df: pd.DataFrame, n: int = 10) -> None:
    print(f"\nПервые {n} строк датасета (первые 10 столбцов):")
    print(df.iloc[:n, :10].to_string())

def main() -> None:
    csv_path = download_csv()
    print("Приводим типы данных...")
    df = pd.read_csv(csv_path)
    df = cast_types(df) # <--- Импортируем из etl.extract
    show_head(df, 10)
    print(f"\nСохранение в {PARQUET_FILE}...")
    df.to_parquet(PARQUET_FILE, index=False)
    print(f"Готово! Размер датасета: {df.shape}")

if __name__ == "__main__":
    main()
