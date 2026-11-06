import pandas as pd
import gdown

def load_and_show_data():
    """
    Функция скачивает датасет с Google Drive (если его нет локально)
    и выводит первые 10 строк в консоль.
    """
    # ID файла из ссылки Google Drive
    file_id = "1DOeTDP_pXucQPUl2GR0uTaNKJzYvOjC6"
    output_file = "mixed_desc.csv"
    
    # Скачиваем файл, если его еще нет
    print("Проверка наличия файла...")
    gdown.download(id=file_id, output=output_file, quiet=False)
    
    # Читаем датасет
    print(f"Чтение файла {output_file}...")
    df = pd.read_csv(output_file)
    
    # Выводим первые 10 строк
    print("\nПервые 10 строк датасета:")
    print(df.head(10))

if __name__ == '__main__':
    load_and_show_data()
