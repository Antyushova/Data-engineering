import pandas as pd
import gdown
from pathlib import Path

# Константы верхнего уровня
FILE_ID = "1DOeTDP_pXucQPUl2GR0uTaNKJzYvOjC6"
OUTPUT_FILE = "mixed_desc.csv"

def load_and_show_data():
    """
    Функция скачивает датасет с Google Drive (если его нет локально)
    и выводит первые 10 строк в консоль.
    """
    # Настройка отображения всех столбцов
    pd.set_option("display.max_columns", None)
    
    # Скачиваем файл, только если его еще нет
    if not Path(OUTPUT_FILE).exists():
        print("Файл не найден. Скачиваем...")
        downloaded = gdown.download(id=FILE_ID, output=OUTPUT_FILE, quiet=False)
        if downloaded is None:
            # Страховка от битого файла
            Path(OUTPUT_FILE).unlink(missing_ok=True)
            print("Ошибка: Не удалось скачать файл. Возможно, превышен лимит Google Drive или нет интернета.")
            return
    else:
        print("Файл уже скачан, используем его.")
    
    # Читаем датасет с обработкой ошибок
    try:
        print(f"Чтение файла {OUTPUT_FILE}...")
        df = pd.read_csv(OUTPUT_FILE)
    except FileNotFoundError:
        print("Ошибка: Файл не найден после скачивания. Возможно, ссылка недействительна.")
        return
    except Exception as e:
        print(f"Ошибка при чтении CSV: {e}")
        return
    
    # Выводим информацию о датасете
    print(f"\nРазмер датасета: {df.shape}")
    print("\nИнформация о типах данных:")
    df.info()
    
    # Выводим первые 10 строк
    print("\nПервые 10 строк датасета:")
    print(df.head(10))

if __name__ == '__main__':
    load_and_show_data()
