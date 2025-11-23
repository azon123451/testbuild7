from flask import Flask, render_template, request, jsonify, session, send_from_directory
from flask_cors import CORS
from database import init_db, get_db
from werkzeug.utils import secure_filename
import hashlib
import hmac
import json
from urllib.parse import parse_qs
import os
import uuid

app = Flask(__name__)
app.secret_key = os.urandom(24)
CORS(app)

# Конфигурация для загрузки файлов
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Создаем папку для загрузок если её нет
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Токен бота для валидации данных из Telegram
BOT_TOKEN = '8346882502:AAG2NZrnV6poZOx9lK3hbEUfUn75vAS1Xgo'

# ID администраторов (добавьте свой Telegram ID)
ADMIN_IDS = [123456789]  # Замените на ваш Telegram ID


def validate_telegram_data(init_data: str) -> dict:
    """Валидация данных от Telegram Mini App"""
    try:
        parsed_data = parse_qs(init_data)
        hash_value = parsed_data.get('hash', [''])[0]
        
        # Создаем строку для проверки
        data_check_arr = []
        for key, value in parsed_data.items():
            if key != 'hash':
                data_check_arr.append(f"{key}={value[0]}")
        
        data_check_arr.sort()
        data_check_string = '\n'.join(data_check_arr)
        
        # Проверяем хеш
        secret_key = hmac.new(b"WebAppData", BOT_TOKEN.encode(), hashlib.sha256).digest()
        calculated_hash = hmac.new(secret_key, data_check_string.encode(), hashlib.sha256).hexdigest()
        
        if calculated_hash == hash_value:
            user_data = json.loads(parsed_data.get('user', ['{}'])[0])
            return user_data
        return None
    except Exception as e:
        print(f"Validation error: {e}")
        return None


@app.route('/')
def index():
    """Главная страница магазина"""
    return render_template('shop.html')


@app.route('/admin')
def admin_panel():
    """Админ панель"""
    return render_template('admin.html')


@app.route('/api/products', methods=['GET'])
def get_products():
    """Получить список всех товаров"""
    db = get_db()
    products = db.execute('SELECT * FROM products WHERE active = 1').fetchall()
    return jsonify([dict(row) for row in products])


@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    """Получить информацию о товаре"""
    db = get_db()
    product = db.execute('SELECT * FROM products WHERE id = ?', (product_id,)).fetchone()
    if product:
        return jsonify(dict(product))
    return jsonify({'error': 'Product not found'}), 404


@app.route('/api/products', methods=['POST'])
def add_product():
    """Добавить новый товар (только для админов)"""
    data = request.json
    
    # В продакшене здесь должна быть проверка прав администратора
    db = get_db()
    cursor = db.execute(
        'INSERT INTO products (name, description, price, image_url, category, stock) VALUES (?, ?, ?, ?, ?, ?)',
        (data['name'], data['description'], data['price'], data.get('image_url', ''), 
         data.get('category', 'other'), data.get('stock', 0))
    )
    db.commit()
    
    return jsonify({'id': cursor.lastrowid, 'message': 'Product added successfully'}), 201


@app.route('/api/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    """Обновить товар (только для админов)"""
    data = request.json
    db = get_db()
    
    db.execute(
        'UPDATE products SET name = ?, description = ?, price = ?, image_url = ?, category = ?, stock = ?, active = ? WHERE id = ?',
        (data['name'], data['description'], data['price'], data.get('image_url', ''), 
         data.get('category', 'other'), data.get('stock', 0), data.get('active', 1), product_id)
    )
    db.commit()
    
    return jsonify({'message': 'Product updated successfully'})


@app.route('/api/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    """Удалить товар (только для админов)"""
    db = get_db()
    db.execute('UPDATE products SET active = 0 WHERE id = ?', (product_id,))
    db.commit()
    
    return jsonify({'message': 'Product deleted successfully'})


@app.route('/api/orders', methods=['POST'])
def create_order():
    """Создать заказ"""
    data = request.json
    db = get_db()
    
    # Создаем заказ
    cursor = db.execute(
        'INSERT INTO orders (user_id, username, total_price, items, status, phone, address, comment) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
        (data.get('user_id'), data.get('username'), data['total_price'], 
         json.dumps(data['items']), 'pending', data.get('phone', ''), 
         data.get('address', ''), data.get('comment', ''))
    )
    db.commit()
    
    order_id = cursor.lastrowid
    
    return jsonify({'order_id': order_id, 'message': 'Order created successfully'}), 201


@app.route('/api/orders', methods=['GET'])
def get_orders():
    """Получить все заказы (для админов)"""
    db = get_db()
    orders = db.execute('SELECT * FROM orders ORDER BY created_at DESC').fetchall()
    
    result = []
    for order in orders:
        order_dict = dict(order)
        order_dict['items'] = json.loads(order_dict['items'])
        result.append(order_dict)
    
    return jsonify(result)


@app.route('/api/orders/<int:order_id>', methods=['PUT'])
def update_order_status(order_id):
    """Обновить статус заказа (для админов)"""
    data = request.json
    db = get_db()
    
    db.execute('UPDATE orders SET status = ? WHERE id = ?', (data['status'], order_id))
    db.commit()
    
    return jsonify({'message': 'Order status updated'})


@app.route('/api/categories', methods=['GET'])
def get_categories():
    """Получить список категорий"""
    return jsonify([
        {'id': 'disposable', 'name': 'Одноразки'},
        {'id': 'pods', 'name': 'Под-системы'},
        {'id': 'liquids', 'name': 'Жидкости'},
        {'id': 'accessories', 'name': 'Аксессуары'},
        {'id': 'other', 'name': 'Другое'}
    ])


@app.route('/api/upload', methods=['POST'])
def upload_file():
    """Загрузка изображения товара"""
    if 'file' not in request.files:
        return jsonify({'error': 'Файл не найден'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'Файл не выбран'}), 400
    
    if file and allowed_file(file.filename):
        # Генерируем уникальное имя файла
        ext = file.filename.rsplit('.', 1)[1].lower()
        filename = f"{uuid.uuid4().hex}.{ext}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        # Сохраняем файл
        file.save(filepath)
        
        # Возвращаем URL
        file_url = f"/static/uploads/{filename}"
        return jsonify({
            'success': True,
            'url': file_url,
            'filename': filename
        }), 200
    
    return jsonify({'error': 'Недопустимый формат файла. Используйте JPG, PNG, GIF или WebP'}), 400


@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Отдача загруженных файлов"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)

