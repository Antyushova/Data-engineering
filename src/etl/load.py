"""Модуль загрузки (Load) данных в базу"""

import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, inspect
from sqlalchemy.engine import URL


def make_engine():
    """Создаёт подключение к PostgreSQL из переменных окружения"""
    load_dotenv()
    
    try:
        port = int(os.getenv("DB_PORT", ""))
    except ValueError as e:
        raise ValueError(f"DB_PORT должен быть числом, получено: {os.getenv('DB_PORT')!r}") from e

    url = URL.create(
        "postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_URL"),
        port=port,
        database=os.getenv("DB_ROOT_BASE"),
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
        
    print(f"Записано строк в {os.getenv('DB_ROOT_BASE')}.{table_name}: {written_rows}")
    return written_rows
