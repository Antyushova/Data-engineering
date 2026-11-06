import pandas as pd
import gdown
from pathlib import Path

def load_and_show_data():
    """
    Функция скачивает датасет с Google Drive (если его нет локально)
    и выводит первые 10 строк в консоль
    """
    # ID файла из ссылки Google Drive
    file_id = "1DOeTDP_pXucQPUl2GR0uTaNKJzYvOjC6"
    output_file = "mixed_desc.csv"
    
    # Настройка отображения всех столбцов (чтобы не было "...")
    pd.set_option("display.max_columns", None)
    
    # Скачиваем файл, только если его еще нет
    if not Path(output_file).exists():
        print("Файл не найден. Скачиваем...")
        # gdown.download возвращает путь при успехе и None при ошибке
        downloaded = gdown.download(id=file_id, output=output_file, quiet=False)
        if downloaded is None:
            # Страховка от битого файла
            Path(output_file).unlink(missing_ok=True)
            print("Ошибка: Не удалось скачать файл. Возможно, превышен лимит Google Drive или нет интернета.")
            return
    else:
        print("Файл уже скачан, используем его.")
    
    # Читаем датасет с обработкой ошибок
    try:
        print(f"Чтение файла {output_file}...")
        df = pd.read_csv(output_file)
    except FileNotFoundError:
        print("Ошибка: Файл не найден после скачивания. Возможно, ссылка недействительна.")
        return
    except Exception as e:
        print(f"Ошибка при чтении CSV: {e}")
        return
    
    # Выводим первые 10 строк
    print("\nПервые 10 строк датасета:")
    print(df.head(10))

if __name__ == '__main__':
    load_and_show_data()
