// Telegram Web App API
let tg = window.Telegram.WebApp;
tg.expand();
tg.enableClosingConfirmation();

// Состояние приложения
let products = [];
let cart = JSON.parse(localStorage.getItem('cart')) || [];
let currentCategory = 'all';

// API URL
const API_URL = window.location.origin;

// Загрузка товаров
async function loadProducts() {
    try {
        const response = await fetch(`${API_URL}/api/products`);
        products = await response.json();
        displayProducts();
    } catch (error) {
        console.error('Ошибка загрузки товаров:', error);
        tg.showAlert('Ошибка загрузки товаров');
    }
}

// Отображение товаров
function displayProducts() {
    const productsContainer = document.getElementById('products');
    const filteredProducts = currentCategory === 'all' 
        ? products 
        : products.filter(p => p.category === currentCategory);
    
    if (filteredProducts.length === 0) {
        productsContainer.innerHTML = '<div style="text-align: center; padding: 40px; color: #999;">Товары не найдены</div>';
        return;
    }
    
    productsContainer.innerHTML = filteredProducts.map(product => `
        <div class="product-card" data-id="${product.id}">
            <img src="${product.image_url}" alt="${product.name}" class="product-image" 
                 onerror="this.src='https://via.placeholder.com/300x300?text=No+Image'">
            <div class="product-name">${product.name}</div>
            <div class="product-description">${product.description || ''}</div>
            <div class="product-footer">
                <div class="product-price">${product.price} ₽</div>
                <button class="add-to-cart-btn" onclick="addToCart(${product.id})">
                    В корзину
                </button>
            </div>
        </div>
    `).join('');
}

// Фильтрация по категориям
document.querySelectorAll('.category-btn').forEach(btn => {
    btn.addEventListener('click', function() {
        document.querySelectorAll('.category-btn').forEach(b => b.classList.remove('active'));
        this.classList.add('active');
        currentCategory = this.dataset.category;
        displayProducts();
    });
});

// Добавление в корзину
function addToCart(productId) {
    const product = products.find(p => p.id === productId);
    if (!product) return;
    
    const cartItem = cart.find(item => item.id === productId);
    
    if (cartItem) {
        cartItem.quantity++;
    } else {
        cart.push({
            id: product.id,
            name: product.name,
            price: product.price,
            image_url: product.image_url,
            quantity: 1
        });
    }
    
    saveCart();
    updateCartDisplay();
    
    // Вибрация при добавлении
    if (tg.HapticFeedback) {
        tg.HapticFeedback.impactOccurred('medium');
    }
}

// Сохранение корзины
function saveCart() {
    localStorage.setItem('cart', JSON.stringify(cart));
}

// Обновление отображения корзины
function updateCartDisplay() {
    const cartCount = document.getElementById('cartCount');
    const cartItems = document.getElementById('cartItems');
    const cartTotal = document.getElementById('cartTotal');
    
    const totalItems = cart.reduce((sum, item) => sum + item.quantity, 0);
    cartCount.textContent = totalItems;
    
    if (cart.length === 0) {
        cartItems.innerHTML = `
            <div class="empty-cart">
                <div class="empty-cart-icon">🛒</div>
                <p>Корзина пуста</p>
            </div>
        `;
        cartTotal.textContent = '0 ₽';
        return;
    }
    
    cartItems.innerHTML = cart.map(item => `
        <div class="cart-item">
            <img src="${item.image_url}" alt="${item.name}" class="cart-item-image"
                 onerror="this.src='https://via.placeholder.com/60x60?text=No+Image'">
            <div class="cart-item-info">
                <div class="cart-item-name">${item.name}</div>
                <div class="cart-item-price">${item.price} ₽</div>
                <div class="cart-item-controls">
                    <button class="quantity-btn" onclick="decreaseQuantity(${item.id})">−</button>
                    <span class="quantity">${item.quantity}</span>
                    <button class="quantity-btn" onclick="increaseQuantity(${item.id})">+</button>
                </div>
            </div>
        </div>
    `).join('');
    
    const total = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);
    cartTotal.textContent = `${total.toFixed(2)} ₽`;
}

// Увеличение количества
function increaseQuantity(productId) {
    const item = cart.find(i => i.id === productId);
    if (item) {
        item.quantity++;
        saveCart();
        updateCartDisplay();
    }
}

// Уменьшение количества
function decreaseQuantity(productId) {
    const item = cart.find(i => i.id === productId);
    if (item) {
        if (item.quantity > 1) {
            item.quantity--;
        } else {
            cart = cart.filter(i => i.id !== productId);
        }
        saveCart();
        updateCartDisplay();
    }
}

// Переключение корзины
function toggleCart() {
    const cartElement = document.getElementById('cart');
    const overlay = document.getElementById('cartOverlay');
    
    cartElement.classList.toggle('active');
    overlay.classList.toggle('active');
}

// Очистка корзины
function clearCart() {
    if (cart.length === 0) return;
    
    tg.showConfirm('Вы уверены, что хотите очистить корзину?', (confirmed) => {
        if (confirmed) {
            cart = [];
            saveCart();
            updateCartDisplay();
        }
    });
}

// Оформление заказа
async function checkout() {
    if (cart.length === 0) {
        tg.showAlert('Корзина пуста');
        return;
    }
    
    const phone = document.getElementById('phone').value.trim();
    const address = document.getElementById('address').value.trim();
    const comment = document.getElementById('comment').value.trim();
    
    if (!phone) {
        tg.showAlert('Пожалуйста, укажите телефон');
        return;
    }
    
    if (!address) {
        tg.showAlert('Пожалуйста, укажите адрес доставки');
        return;
    }
    
    const total = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);
    
    const orderData = {
        user_id: tg.initDataUnsafe?.user?.id || 0,
        username: tg.initDataUnsafe?.user?.username || 'guest',
        total_price: total,
        items: cart,
        phone: phone,
        address: address,
        comment: comment
    };
    
    try {
        const response = await fetch(`${API_URL}/api/orders`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(orderData)
        });
        
        const result = await response.json();
        
        if (response.ok) {
            tg.showAlert(`Заказ №${result.order_id} успешно оформлен! Скоро с вами свяжется менеджер.`, () => {
                cart = [];
                saveCart();
                updateCartDisplay();
                toggleCart();
                
                // Очищаем форму
                document.getElementById('phone').value = '';
                document.getElementById('address').value = '';
                document.getElementById('comment').value = '';
            });
            
            // Отправляем данные обратно в бота
            tg.sendData(JSON.stringify({
                action: 'new_order',
                order_id: result.order_id,
                total: total
            }));
        } else {
            tg.showAlert('Ошибка при оформлении заказа');
        }
    } catch (error) {
        console.error('Ошибка:', error);
        tg.showAlert('Ошибка при оформлении заказа');
    }
}

// Инициализация
document.addEventListener('DOMContentLoaded', () => {
    loadProducts();
    updateCartDisplay();
    
    // Настройка кнопки Telegram
    tg.MainButton.setText('Оформить заказ');
    tg.MainButton.onClick(checkout);
});

