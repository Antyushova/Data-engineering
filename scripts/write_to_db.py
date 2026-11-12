"""Записывает первые 100 строк датасета в удалённую PostgreSQL

Параметры подключения берутся из .env (см. .env.example)
Перед запуском создайте parquet: python data_loader.py
"""

import os
import sys
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.sql import quoted_name

ROOT = Path(__file__).resolve().parents[1]
PARQUET_PATH = ROOT / "mixed_desc.parquet"
N_ROWS = 100
REQUIRED_VARS = ["DB_USER", "DB_PASSWORD", "DB_URL", "DB_PORT", "DB_ROOT_BASE", "DB_TABLE"]


def get_config() -> dict[str, str]:
    """Читает настройки из .env и проверяет, что все заданы"""
    load_dotenv(ROOT / ".env")
    config = {name: os.getenv(name) for name in REQUIRED_VARS}
    missing = [name for name, value in config.items() if not value]
    if missing:
        raise RuntimeError(f"В .env не заданы переменные: {', '.join(missing)}")
    return config


def prepare_data() -> pd.DataFrame:
    """Берёт первые N_ROWS строк и приводит имена столбцов к нижнему регистру"""
    if not PARQUET_PATH.exists():
        raise FileNotFoundError(
            f"Нет файла {PARQUET_PATH}. Сначала запустите: python data_loader.py"
        )
    df = pd.read_parquet(PARQUET_PATH).head(N_ROWS).copy()
    df.columns = df.columns.str.lower()
    if df.columns.duplicated().any():
        raise ValueError("После приведения к нижнему регистру появились дубли имён столбцов")
    return df


def make_engine(config: dict[str, str]):
    """Создаёт подключение; URL.create сам экранирует спецсимволы в пароле"""
    try:
        port = int(config["DB_PORT"])
    except ValueError:
        raise ValueError(f"DB_PORT должен быть числом, получено: {config['DB_PORT']!r}")

    url = URL.create(
        "postgresql+psycopg2",
        username=config["DB_USER"],
        password=config["DB_PASSWORD"],
        host=config["DB_URL"],
        port=port,
        database=config["DB_ROOT_BASE"],
    )
    return create_engine(url, pool_recycle=3600)


def main() -> None:
    config = get_config()
    table = config["DB_TABLE"]
    df = prepare_data()
    engine = make_engine(config)

    # if_exists="replace" пересоздает таблицу при каждом запуске
    # Это гарантирует, что в таблице будут ровно те 100 строк, а не накопленные дубликаты
    df.to_sql(table, con=engine, if_exists="replace", index=False)

    # Проверяем, что данные реально доехали до базы
    safe_table = quoted_name(table, quote=True)
    with engine.connect() as conn:
        count = conn.execute(text(f'SELECT count(*) FROM "{safe_table}"')).scalar()
    print(f"Записано строк в {config['DB_ROOT_BASE']}.{table}: {count}")
    if count != N_ROWS:
        sys.exit(f"Ожидали {N_ROWS} строк, в таблице {count}")


if __name__ == "__main__":
    main()
