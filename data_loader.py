"""
Скрипт для первичной загрузки и сохранения датасета
Скачивает исходный CSV с Google Drive, приводит типы и сохраняет в parquet
Выводит первые 10 строк для проверки
"""
import gdown
import pandas as pd
from pathlib import Path
from etl.extract import cast_types

FILE_ID = "1DOeTDP_pXucQPUl2GR0uTaNKJzYvOjC6"
CSV_FILE = Path("mixed_desc.csv")
PARQUET_FILE = Path("mixed_desc.parquet")


def download_csv() -> Path:
    """Скачивает CSV с Google Drive, если его нет локально"""
    if not CSV_FILE.exists():
        print("Скачиваем датасет...")
        downloaded = gdown.download(id=FILE_ID, output=str(CSV_FILE), quiet=False)
        if downloaded is None:
            CSV_FILE.unlink(missing_ok=True)
            raise RuntimeError("Не удалось скачать файл")
    else:
        print("Датасет уже скачан локально.")
    return CSV_FILE


def show_head(df: pd.DataFrame, n: int = 10) -> None:
    """Печатает первые n строк и первые 10 столбцов DataFrame"""
    print(f"\nПервые {n} строк датасета (первые 10 столбцов):")
    print(df.iloc[:n, :10].to_string())


def main() -> None:
    """Главный процесс загрузки и сохранения в parquet"""
    csv_path = download_csv()
    print("Приводим типы данных...")
    
    df = pd.read_csv(csv_path)
    df = cast_types(df)
    
    show_head(df, 10)
    
    print(f"\nСохранение в {PARQUET_FILE}...")
    df.to_parquet(PARQUET_FILE, index=False)
    print(f"Готово! Размер датасета: {df.shape}")


if __name__ == "__main__":
    main()
