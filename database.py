import sqlite3
from datetime import datetime

DATABASE = 'shop.db'


def get_db():
    """Получить подключение к базе данных"""
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db


def init_db():
    """Инициализировать базу данных"""
    db = get_db()
    
    # Таблица товаров
    db.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            image_url TEXT,
            category TEXT DEFAULT 'other',
            stock INTEGER DEFAULT 0,
            active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Таблица заказов
    db.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            username TEXT,
            total_price REAL NOT NULL,
            items TEXT NOT NULL,
            status TEXT DEFAULT 'pending',
            phone TEXT,
            address TEXT,
            comment TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Добавляем примеры товаров, если база пустая
    count = db.execute('SELECT COUNT(*) as count FROM products').fetchone()['count']
    if count == 0:
        sample_products = [
            ('ELFBAR 600', 'Одноразовая электронная сигарета, 600 затяжек, различные вкусы', 350.0, 
             'https://via.placeholder.com/300x300?text=ELFBAR+600', 'disposable', 50),
            ('HQD CUVIE', 'Компактная одноразка с насыщенным вкусом, 300 затяжек', 250.0,
             'https://via.placeholder.com/300x300?text=HQD+CUVIE', 'disposable', 30),
            ('ELFBAR 1500', 'Увеличенная емкость, 1500 затяжек, премиум качество', 500.0,
             'https://via.placeholder.com/300x300?text=ELFBAR+1500', 'disposable', 40),
            ('JUUL Starter Kit', 'Классическая под-система с зарядным устройством', 1200.0,
             'https://via.placeholder.com/300x300?text=JUUL', 'pods', 20),
            ('RELX Infinity', 'Стильная под-система премиум класса', 1500.0,
             'https://via.placeholder.com/300x300?text=RELX', 'pods', 15),
            ('Солевой никотин 30мл', 'Жидкость для под-систем, крепость 20мг', 400.0,
             'https://via.placeholder.com/300x300?text=Salt+Nic', 'liquids', 100),
            ('Freebase жидкость 60мл', 'Классическая жидкость для вейпов, 3мг', 350.0,
             'https://via.placeholder.com/300x300?text=Freebase', 'liquids', 80),
            ('Сменные картриджи JUUL', 'Упаковка из 4 картриджей, вкус Virginia Tobacco', 600.0,
             'https://via.placeholder.com/300x300?text=JUUL+Pods', 'accessories', 50),
            ('USB-C кабель для зарядки', 'Быстрая зарядка для под-систем', 150.0,
             'https://via.placeholder.com/300x300?text=USB-C', 'accessories', 100),
            ('Чехол для вейпа', 'Силиконовый защитный чехол', 200.0,
             'https://via.placeholder.com/300x300?text=Case', 'accessories', 60),
        ]
        
        db.executemany(
            'INSERT INTO products (name, description, price, image_url, category, stock) VALUES (?, ?, ?, ?, ?, ?)',
            sample_products
        )
    
    db.commit()
    db.close()
    print('Database initialized successfully!')


if __name__ == '__main__':
    init_db()

