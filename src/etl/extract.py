"""Модуль загрузки (Extract) данных"""
from pathlib import Path
import pandas as pd


def extract_data(file_path: Path) -> pd.DataFrame:
    """
    Загружает датасет из parquet-файла
    
    Args:
        file_path: Путь к parquet-файлу
        
    Returns:
        DataFrame с исходными данными
        
    Raises:
        FileNotFoundError: Если файл не найден
    """
    if not file_path.exists():
        raise FileNotFoundError(
            f"Файл {file_path} не найден. Сначала запустите data_loader.py"
        )
    
    df = pd.read_parquet(file_path)
    print(f"Загружено {df.shape[0]} строк, {df.shape[1]} столбцов")
    return df
