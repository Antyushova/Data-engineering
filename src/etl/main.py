"""Главный модуль ETL-пайплайна"""

import argparse
from pathlib import Path

from etl.extract import extract_data
from etl.transform import transform_data
from etl.validate import validate_data
from etl.load import load_to_db

DEFAULT_FILE = Path("mixed_desc.parquet")
DEFAULT_TABLE = "antyushovaaa"
DEFAULT_ROWS = 100


def main() -> None:
    """Точка входа: запускает ETL-пайплайн"""
    parser = argparse.ArgumentParser(description="ETL-пайплайн для датасета ферментов")
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE, help="Путь к parquet-файлу")
    parser.add_argument("--table", type=str, default=DEFAULT_TABLE, help="Имя таблицы в БД")
    parser.add_argument("--rows", type=int, default=DEFAULT_ROWS, help="Количество строк для записи")
    args = parser.parse_args()

    print("1. Extract...")
    df = extract_data(args.file)
    
    print("2. Transform...")
    df = transform_data(df)
    
    print("3. Validate...")
    validate_data(df)
    
    print("4. Load...")
    df_to_load = df.head(args.rows)
    written = load_to_db(df_to_load, args.table)
    
    if written != args.rows:
        raise RuntimeError(f"Ожидали {args.rows} строк, записано {written}")


if __name__ == "__main__":
    main()
