"""Модуль преобразования (Transform) данных"""

import numpy as np
import pandas as pd

# Константы
SENTINEL_VALUE = -666
IPC_COLUMN = 'ipc'


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Очищает данные: замена сентинела -666, логарифмирование Ipc, нижний регистр столбцов
    
    Args:
        df: Исходный DataFrame
        
    Returns:
        Очищенный DataFrame
    """
    df = df.copy()
    
    # 1. Приводим имена столбцов к нижнему регистру
    df.columns = df.columns.str.lower()
    if df.columns.duplicated().any():
        raise ValueError("После приведения к нижнему регистру появились дубли имён столбцов")
    
    # 2. Заменяем сентинел на NaN
    df = df.replace(SENTINEL_VALUE, np.nan)
    
    # 3. Логарифмируем Ipc (если есть и значения >= 0)
    if IPC_COLUMN in df.columns and df[IPC_COLUMN].min() >= 0:
        df[IPC_COLUMN] = np.log1p(df[IPC_COLUMN])
        
    print(f"Данные преобразованы. Пропусков после очистки: {df.isna().sum().sum()}")
    return df
