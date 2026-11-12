"""Модуль преобразования (Transform) данных"""
import numpy as np
import pandas as pd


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
    
    # 2. Заменяем сентинел -666 на NaN
    df = df.replace(-666, np.nan)
    
    # 3. Логарифмируем Ipc (если есть и значения >= 0)
    if 'ipc' in df.columns and df['ipc'].min() >= 0:
        df['ipc'] = np.log1p(df['ipc'])
        
    print(f"Данные преобразованы. Пропусков после очистки: {df.isna().sum().sum()}")
    return df
