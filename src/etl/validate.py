"""Модуль валидации (Validate) данных"""
import logging
import pandas as pd

logger = logging.getLogger(__name__)
TARGET_COL = 'ec1_ec2_ec3_ec4_ec5_ec6'
TARGET_PATTERN = r"^[01](?:_[01]){5}$"
MAX_MISSING_RATIO = 0.9


def validate_data(df: pd.DataFrame) -> None:
    """Проверяет корректность данных после обработки"""
    # 1. Датасет не пустой
    if df.empty:
        raise ValueError("Датасет пуст!")
        
    # 2. CIDs уникальны (обязательная проверка)
    if 'cids' not in df.columns:
        logger.warning("Столбец cids не найден - проверка уникальности пропущена")
    elif not df['cids'].is_unique:
        raise ValueError("Столбец cids содержит дубликаты!")
        
    # 3. Нет почти пустых столбцов (доля пропусков > MAX_MISSING_RATIO)
    for col in df.columns:
        missing_ratio = df[col].isna().mean()
        if missing_ratio > MAX_MISSING_RATIO:
            logger.warning(f"Столбец {col}: доля пропусков {missing_ratio:.0%}")
            
    # 4. Целевая переменная
    if TARGET_COL not in df.columns:
        raise ValueError(f"Целевая переменная {TARGET_COL} отсутствует в датасете!")
    
    if df[TARGET_COL].isna().any():
        raise ValueError(f"В целевой переменной {TARGET_COL} есть пропуски!")
    
    valid_format = df[TARGET_COL].astype(str).str.fullmatch(TARGET_PATTERN, na=False)
    if not valid_format.all():
        raise ValueError("Некорректный формат целевой переменной! Ожидается 1_1_1_0_0_0")
    
    logger.info("Валидация пройдена успешно")
