from db_config import sqlite_engine, session
from models import Base, Product, Category

# 🔧 Создаём таблицы
Base.metadata.create_all(sqlite_engine)

# 🧱 Добавляем пример данных
cat1 = Category(name="Ноутбуки", description="Портативные компьютеры")
prod1 = Product(name="Asus ZenBook", price=1200.50, in_stock=True, category=cat1)
prod2 = Product(name="MacBook Air", price=1500.99, in_stock=False, category=cat1)

session.add_all([cat1, prod1, prod2])
session.commit()

# 📋 Проверяем результат
for p in session.query(Product).all():
    print(f"{p.name} — категория: {p.category.name}, цена: {p.price}")