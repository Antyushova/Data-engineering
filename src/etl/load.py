"""Модуль загрузки (Load) данных в базу"""

import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, inspect
from sqlalchemy.engine import URL

REQUIRED_VARS = ["DB_USER", "DB_PASSWORD", "DB_URL", "DB_PORT", "DB_ROOT_BASE"]


def get_db_config() -> dict[str, str]:
    """
    Читает настройки подключения из .env и проверяет, что все заданы
    
    Returns:
        Словарь с параметрами подключения
        
    Raises:
        RuntimeError: Если какая-то переменная не задана
    """
    load_dotenv()
    
    config = {name: os.getenv(name) for name in REQUIRED_VARS}
    missing = [name for name, value in config.items() if not value]
    
    if missing:
        raise RuntimeError(f"В .env не заданы переменные: {', '.join(missing)}")
        
    return config


def make_engine():
    """Создаёт подключение к PostgreSQL из переменных окружения"""
    config = get_db_config()
    
    try:
        port = int(config["DB_PORT"])
    except ValueError as e:
        raise ValueError(f"DB_PORT должен быть числом, получено: {config['DB_PORT']!r}") from e

    url = URL.create(
        "postgresql+psycopg2",
        username=config["DB_USER"],
        password=config["DB_PASSWORD"],
        host=config["DB_URL"],
        port=port,
        database=config["DB_ROOT_BASE"],
    )
    return create_engine(url)


def load_to_db(df: pd.DataFrame, table_name: str) -> int:
    """
    Записывает DataFrame в PostgreSQL и возвращает количество строк
    
    Args:
        df: DataFrame для записи
        table_name: Имя таблицы в базе
        
    Returns:
        Количество записанных строк
    """
    engine = make_engine()
    
    written_rows = df.to_sql(table_name, con=engine, if_exists="replace", index=False)
    
    if not inspect(engine).has_table(table_name):
        raise RuntimeError(f"Таблица {table_name} не была создана!")
        
    print(f"Записано строк в {table_name}: {written_rows}")
    return written_rows
