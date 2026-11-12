"""Модуль валидации (Validate) данных"""
import pandas as pd


def validate_data(df: pd.DataFrame) -> None:
    """
    Проверяет корректность данных после обработки
    
    Args:
        df: DataFrame для проверки
        
    Raises:
        ValueError: Если данные не прошли проверку
    """
    target_col = 'ec1_ec2_ec3_ec4_ec5_ec6'
    
    if target_col not in df.columns:
        raise ValueError(f"Целевая переменная {target_col} отсутствует в датасете!")
    
    # Проверка на пропуски в целевой переменной
    if df[target_col].isna().any():
        raise ValueError(f"В целевой переменной {target_col} есть пропуски!")
    
    # Проверка формата (например, 1_1_1_0_0_0)
    valid_format = df[target_col].astype(str).str.fullmatch(r'[01](?:_[01]){5}', na=False)
    if not valid_format.all():
        raise ValueError("Некорректный формат целевой переменной! Ожидается 1_1_1_0_0_0.")
    
    print("Валидация пройдена успешно.")
