"""Модуль загрузки (Extract) данных."""
from pathlib import Path
import pandas as pd

# Константы
TARGET_COL = 'EC1_EC2_EC3_EC4_EC5_EC6'


def cast_types(df: pd.DataFrame) -> pd.DataFrame:
    """Приводит типы: все признаки к float, кроме CIDs и целевой переменной."""
    df = df.copy()
    exclude_cols = {'CIDs', TARGET_COL}
    for col in df.columns:
        if col not in exclude_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    return df


def extract_data(file_path: Path) -> pd.DataFrame:
    """
    Загружает датасет из CSV или parquet и приводит типы.
    
    Args:
        file_path: Путь к файлу (.csv или .parquet).
        
    Returns:
        DataFrame с исходными данными.
        
    Raises:
        FileNotFoundError: Если файл не найден.
        ValueError: Если расширение файла не поддерживается.
    """
    if not file_path.exists():
        raise FileNotFoundError(
            f"Файл {file_path} не найден. Сначала запустите data_loader.py"
        )
    
    if file_path.suffix == '.csv':
        df = pd.read_csv(file_path)
        df = cast_types(df) # Приводим типы для сырого CSV
    elif file_path.suffix == '.parquet':
        df = pd.read_parquet(file_path)
    else:
        raise ValueError("Поддерживаются только .csv и .parquet")
    
    print(f"Загружено {df.shape[0]} строк, {df.shape[1]} столбцов.")
    return df
