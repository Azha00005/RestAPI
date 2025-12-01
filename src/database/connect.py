import os
from dotenv import load_dotenv # <--- Добавить импорт
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


load_dotenv()

# 1. Определение URL базы данных
# Указываем, что будем использовать SQLite и файл базы данных называется 'sql_app.db'
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")

# 3. Проверяем, что они нашлись
if not all([DB_USER, DB_PASS, DB_HOST, DB_NAME]):
    raise ValueError("Не все переменные окружения для БД установлены!")

# 4. Собираем URL
# 4. Собираем URL (УБЕРИТЕ ?sslmode=require ИЗ ЭТОЙ СТРОКИ, если добавляли)
SQLALCHEMY_DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"

print("--- DEBUG URL ---")
print(f"'{SQLALCHEMY_DATABASE_URL}'")

# 2. Создание движка (Engine) SQLAlchemy
# Движок отвечает за установление соединения с базой данных
engine = create_engine(
    SQLALCHEMY_DATABASE_URL
)

# 3. Создание класса сессии (SessionLocal)
# Используем sessionmaker для создания класса, который будет создавать объекты сессии.
SessionLocal = sessionmaker(
    autocommit=False,  # Отключаем автоматический коммит (нужно вызывать session.commit() вручную)
    autoflush=False,   # Отключаем автоматический сброс изменений в БД перед запросом
    bind=engine        # Связываем этот класс сессии с нашим движком (engine)
)

# Цей виклик створює всі таблиці
Base = declarative_base()


#Функція get_db виконує роль генератора сесій (session generator) і використовується у FastAPI як залежність.
#Основна мета цієї функції — створити нову сесію бази даних для кожного HTTP-запиту, гарантувати її коректне використання і закриття після завершення запиту, незалежно від того, чи була помилка, чи ні.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()