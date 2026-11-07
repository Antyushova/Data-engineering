import requests
import pandas as pd
from pathlib import Path

# Базовая директория проекта (корень репозитория)
BASE_DIR = Path(__file__).resolve().parent.parent

def fetch_weather_data(lat=55.75, lon=37.62, start_date="2023-01-01", end_date="2023-12-31"):
    """Скачивает данные о погоде"""
    url = "https://archive-api.open-meteo.com/v1/archive"
    
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,rain,snowfall,weather_code,pressure_msl,cloud_cover,wind_speed_10m,wind_direction_10m,apparent_temperature,dewpoint_2m",
        "timezone": "auto"
    }
    
    print("Запрос к API...")
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    
    data = response.json()
    df = pd.DataFrame(data['hourly'])
    
    # Приводим время к datetime
    df['time'] = pd.to_datetime(df['time'])
    
    # Добавляем производные признаки
    df['hour'] = df['time'].dt.hour
    df['month'] = df['time'].dt.month
    df['day_of_week'] = df['time'].dt.day_of_week
    df['is_raining'] = (df['rain'] > 0).astype(int)
    df['is_snowing'] = (df['snowfall'] > 0).astype(int)
    df['temp_fahrenheit'] = df['temperature_2m'] * 9/5 + 32
    
    print(f"Получено {len(df)} строк и {len(df.columns)} столбцов.")
    print(df.head(10))
    
    # Проверка пропусков
    print("\nПроверка пропусков:")
    print(df.isna().sum()[df.isna().sum() > 0])
    
    return df

if __name__ == '__main__':
    df = fetch_weather_data()
    
    # Путь к папке data в корне проекта
    output_path = BASE_DIR / "data" / "weather_moscow_2023.csv"
    # parents=True создаст все промежуточные папки
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    df.to_csv(output_path, index=False)
    print(f"Данные сохранены в {output_path}")
