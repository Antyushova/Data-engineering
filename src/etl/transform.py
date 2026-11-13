"""Модуль преобразования (Transform) данных"""
import numpy as np
import pandas as pd

# Константы
SENTINEL_VALUE = -666
IPC_COLUMN = 'ipc'


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Очищает данные: замена сентинела -666, логарифмирование Ipc, 
    удаление констант и дублирующихся признаков
    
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
    
    # 2. Заменяем сентинел на NaN только в числовых столбцах
    numeric_cols = df.select_dtypes(include="number").columns
    df[numeric_cols] = df[numeric_cols].mask(df[numeric_cols] == SENTINEL_VALUE, np.nan)
    
    # 3. Логарифмируем Ipc (с проверкой на отрицательные значения)
    if IPC_COLUMN in df.columns:
        if (df[IPC_COLUMN].dropna() < 0).any():
            raise ValueError("Ipc содержит отрицательные значения; log1p неприменим")
        df[IPC_COLUMN] = np.log1p(df[IPC_COLUMN])
    
    # 4. Удаляем константные столбцы (где только одно уникальное значение)
    nunique = df.nunique()
    const_cols = nunique[nunique <= 1].index.tolist()
    if const_cols:
        df = df.drop(columns=const_cols)
        print(f"Удалено константных столбцов: {len(const_cols)}")
    
    # 5. Удаляем дублирующиеся признаки (|r| > 0.95)
    # Берем только числовые признаки для корреляции
    num_df = df.select_dtypes(include=[np.number])
    corr_matrix = num_df.corr().abs()
    upper = corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
    to_drop = [column for column in upper.columns if any(upper[column] > 0.95)]
    if to_drop:
        df = df.drop(columns=to_drop)
        print(f"Удалено дублирующихся признаков (|r| > 0.95): {len(to_drop)}")
        print(f"Примеры удаленных: {to_drop[:5]}")  # Показываем первые 5
        
    print(f"Данные преобразованы. Итоговый размер: {df.shape}")
    return df
