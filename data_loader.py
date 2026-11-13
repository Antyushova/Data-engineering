"""
Скрипт для первичной загрузки и сохранения датасета
Скачивает исходный CSV с Google Drive, приводит типы и сохраняет в parquet
Выводит первые 10 строк для проверки
"""
import gdown
import pandas as pd
from pathlib import Path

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
            raise RuntimeError("Не удалось скачать файл. Проверьте доступ к Google Drive")
    else:
        print("Датасет уже скачан локально")
    return CSV_FILE


def load_and_cast(csv_path: Path) -> pd.DataFrame:
    """Читает CSV и приводит типы (все признаки - float, кроме CIDs и целевой)"""
    df = pd.read_csv(csv_path)
    
    target_col = 'EC1_EC2_EC3_EC4_EC5_EC6'
    exclude_cols = {'CIDs', target_col}
    
    for col in df.columns:
        if col not in exclude_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            
    return df


def show_head(df: pd.DataFrame, n: int = 10) -> None:
    """Печатает первые n строк и первые 10 столбцов DataFrame"""
    print(f"\nПервые {n} строк датасета (первые 10 столбцов):")
    print(df.iloc[:n, :10].to_string())


def main() -> None:
    """Главный процесс загрузки и сохранения в parquet"""
    csv_path = download_csv()
    
    print("Приводим типы данных...")
    df = load_and_cast(csv_path)
    
    # Показываем первые 10 строк (и 10 столбцов)
    show_head(df, 10)
    
    print(f"\nСохранение в {PARQUET_FILE}...")
    df.to_parquet(PARQUET_FILE, index=False)
    
    print(f"Готово! Размер датасета: {df.shape}")


if __name__ == "__main__":
    main()
