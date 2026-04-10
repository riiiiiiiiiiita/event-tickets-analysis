# src/config.py
from dotenv import load_dotenv
from pathlib import Path
import os

# Находим корень проекта (папка с .env)
def find_project_root():
    current = Path(__file__).parent.parent  # src/ -> корень
    return current

PROJECT_ROOT = find_project_root()

# Загружаем .env из корня
load_dotenv(PROJECT_ROOT / '.env')

def get_db_config():
    return {
        'user': os.getenv('DB_USER'),
        'pwd': os.getenv('DB_PWD'),
        'host': os.getenv('DB_HOST'),
        'port': int(os.getenv('DB_PORT')),
        'db': os.getenv('DB_NAME')
    }