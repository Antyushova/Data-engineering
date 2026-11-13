"""Модуль загрузки (Extract) данных"""
import logging
from pathlib import Path
import pandas as pd

logger = logging.getLogger(__name__)
TARGET_COL = 'EC1_EC2_EC3_EC4_EC5_EC6'


def cast_types(df: pd.DataFrame) -> pd.DataFrame:
    """Приводит типы: все признаки к float, кроме CIDs и целевой переменной"""
    df = df.copy()
    exclude_cols = {'CIDs', TARGET_COL}
    for col in df.columns:
        if col not in exclude_cols:
            before = df[col].notna()
            df[col] = pd.to_numeric(df[col], errors="coerce")
            lost = int((before & df[col].isna()).sum())
            if lost > 0:
                logger.warning(f"Столбец {col}: не удалось преобразовать {lost} значений")
    return df


def extract_data(file_path: Path) -> pd.DataFrame:
    """
    Загружает датасет из CSV или parquet и приводит типы.
    """
    if not file_path.exists():
        raise FileNotFoundError(
            f"Файл {file_path} не найден. Сначала запустите data_loader.py"
        )
    
    if str(file_path).endswith('.csv'):
        df = pd.read_csv(file_path)
        df = cast_types(df)
    elif str(file_path).endswith('.parquet'):
        df = pd.read_parquet(file_path)
    else:
        raise ValueError("Поддерживаются только .csv и .parquet")
    
    logger.info(f"Загружено {df.shape[0]} строк, {df.shape[1]} столбцов")
    return df
