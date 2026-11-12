"""Модуль валидации (Validate) данных"""

import pandas as pd

# Константы
TARGET_COL = 'ec1_ec2_ec3_ec4_ec5_ec6'
TARGET_PATTERN = r'[01](?:_[01]){5}'


def validate_data(df: pd.DataFrame) -> None:
    """
    Проверяет корректность данных после обработки
    
    Args:
        df: DataFrame для проверки
        
    Raises:
        ValueError: Если данные не прошли проверку
    """
    if TARGET_COL not in df.columns:
        raise ValueError(f"Целевая переменная {TARGET_COL} отсутствует в датасете!")
    
    # Проверка на пропуски в целевой переменной
    if df[TARGET_COL].isna().any():
        raise ValueError(f"В целевой переменной {TARGET_COL} есть пропуски!")
    
    # Проверка формата (например, 1_1_1_0_0_0)
    valid_format = df[TARGET_COL].astype(str).str.fullmatch(TARGET_PATTERN, na=False)
    if not valid_format.all():
        raise ValueError("Некорректный формат целевой переменной! Ожидается 1_1_1_0_0_0")
    
    print("Валидация пройдена успешно")
