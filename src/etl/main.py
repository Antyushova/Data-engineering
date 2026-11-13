"""Главный модуль ETL-пайплайна"""
import argparse
import logging
from pathlib import Path

from etl.extract import extract_data
from etl.transform import transform_data
from etl.validate import validate_data
from etl.load import load_to_db

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

DEFAULT_FILE = Path("mixed_desc.parquet")
DEFAULT_TABLE = "antyushovaaa"
DEFAULT_ROWS = 100

def main() -> None:
    parser = argparse.ArgumentParser(description="ETL-пайплайн для датасета ферментов")
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE, help="Путь к CSV или parquet")
    parser.add_argument("--table", type=str, default=DEFAULT_TABLE, help="Имя таблицы в БД")
    parser.add_argument("--rows", type=int, default=DEFAULT_ROWS, help="Количество строк для записи")
    parser.add_argument("--dry-run", action="store_true", help="Прогнать Extract+Transform+Validate без записи в БД")
    args = parser.parse_args()

    if args.rows <= 0:
        raise ValueError(f"--rows должен быть больше 0, получено: {args.rows}")

    logging.info("1. Extract...")
    df = extract_data(args.file)
    
    logging.info("2. Transform...")
    df = transform_data(df)
    
    logging.info("3. Validate...")
    validate_data(df)
    
    if args.dry_run:
        logging.info(f"Режим --dry-run: данные готовы. Итоговый размер: {df.shape}")
        return

    logging.info("4. Load...")
    if not 1 <= args.rows <= len(df):
        raise ValueError(f"--rows должен быть от 1 до {len(df)}, получено: {args.rows}")
        
    df_to_load = df.head(args.rows)
    written = load_to_db(df_to_load, args.table)
    
    if written != args.rows:
        raise RuntimeError(f"Ожидали {args.rows} строк, записано {written}")

if __name__ == "__main__":
    main()
