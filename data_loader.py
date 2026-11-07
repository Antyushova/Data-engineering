import pandas as pd
import gdown
from pathlib import Path

# Константы верхнего уровня
FILE_ID = "1DOeTDP_pXucQPUl2GR0uTaNKJzYvOjC6"
OUTPUT_FILE = "mixed_desc.csv"
PARQUET_FILE = "mixed_desc.parquet"


def load_data() -> pd.DataFrame:
    """Скачивает и читает датасет"""
    if not Path(OUTPUT_FILE).exists():
        print("Файл не найден. Скачиваем...")
        downloaded = gdown.download(id=FILE_ID, output=OUTPUT_FILE, quiet=False)
        if downloaded is None:
            Path(OUTPUT_FILE).unlink(missing_ok=True)
            raise RuntimeError("Не удалось скачать файл. Проверьте интернет или лимиты Google Drive.")
    else:
        print("Файл уже скачан, используем его")

    # Проверка на битый файл
    try:
        df = pd.read_csv(OUTPUT_FILE)
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}. Удаляем и скачиваем заново...")
        Path(OUTPUT_FILE).unlink(missing_ok=True)
        downloaded = gdown.download(id=FILE_ID, output=OUTPUT_FILE, quiet=False)
        if downloaded is None:
            raise RuntimeError("Не удалось скачать файл после сброса")
        df = pd.read_csv(OUTPUT_FILE)
    
    return df


def cast_types(df: pd.DataFrame) -> pd.DataFrame:
    """
    Приводит типы данных в датасете к правильным
    Возвращает новый DataFrame
    """
    df = df.copy()

    # Проверка наличия нужных столбцов
    if 'CIDs' not in df.columns:
        raise ValueError("в датасете нет столбца CIDs")
    if 'EC1_EC2_EC3_EC4_EC5_EC6' not in df.columns:
        raise ValueError("в датасете нет целевого столбца EC1_EC2_EC3_EC4_EC5_EC6")

    # 1. CIDs - идентификаторы, оставляем строками (astype('string') сохраняет NaN как NA)
    df['CIDs'] = df['CIDs'].astype('string')

    # 2. Целевой столбец - оставляем строкой
    df['EC1_EC2_EC3_EC4_EC5_EC6'] = df['EC1_EC2_EC3_EC4_EC5_EC6'].astype('string')

    # 3. Все остальные столбцы (признаки) - числа (float)
    exclude_cols = {'CIDs', 'EC1_EC2_EC3_EC4_EC5_EC6'}
    for col in df.columns:
        if col not in exclude_cols:
            original = df[col]
            converted = pd.to_numeric(original, errors='coerce')
            # Выводим значения и их количество
            bad_mask = converted.isna() & original.notna()
            if bad_mask.any():
                print(f"В столбце {col} не удалось преобразовать {bad_mask.sum()} значений. Примеры: {original[bad_mask].unique()[:5]}")
            df[col] = converted

    return df


def report_missing(df: pd.DataFrame) -> pd.Series:
    """
    Возвращает Series с количеством пропусков по столбцам
    """
    return df.isna().sum()


def save_to_parquet(df: pd.DataFrame, output_path: str = PARQUET_FILE) -> None:
    """Сохраняет DataFrame в формат .parquet."""
    df.to_parquet(output_path, index=False)
    print(f"Данные сохранены в {output_path}")


def run_pipeline() -> None:
    """
    Основной пайплайн: загружает данные, показывает их,
    приводит типы и сохраняет в parquet
    """
    pd.set_option("display.max_columns", None)

    # 1. Загрузка
    print("Загрузка данных...")
    df_raw = load_data()

    # 2. Показываем сырые данные
    print(f"\nРазмер датасета: {df_raw.shape}")
    print("\nИнформация о типах данных (до приведения):")
    df_raw.info()
    print("\nПервые 10 строк датасета (до приведения):")
    print(df_raw.head(10))

    # 3. Приведение типов
    print("\nПриведение типов...")
    df_clean = cast_types(df_raw)

    # 4. Отчет о пропусках
    print("\nПроверка пропусков после приведения типов:")
    missing = report_missing(df_clean)
    if missing.sum() > 0:
        print(missing[missing > 0])
    else:
        print("Пропусков нет - данные чистые.")

    # 5. Показываем результат приведения
    print("\nТипы данных после приведения (первые 10 столбцов):")
    print(df_clean.dtypes.head(10))
    print("\nПервые 10 строк датасета (после приведения):")
    print(df_clean.head(10))
    print("\nИтоговое распределение типов:")
    print(df_clean.dtypes.value_counts())

    # 6. Сохранение в parquet
    print("\nСохранение в parquet...")
    save_to_parquet(df_clean)


if __name__ == '__main__':
    run_pipeline()
