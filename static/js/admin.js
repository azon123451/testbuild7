// API URL
const API_URL = window.location.origin;

let products = [];
let orders = [];
let currentOrderFilter = 'all';

// Переключение вкладок
function switchTab(tabName) {
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(content => content.style.display = 'none');
    
    event.target.classList.add('active');
    document.getElementById(tabName + 'Tab').style.display = 'block';
    
    if (tabName === 'orders') {
        loadOrders();
    } else {
        loadProducts();
    }
}

// Загрузка товаров
async function loadProducts() {
    try {
        const response = await fetch(`${API_URL}/api/products`);
        const allProducts = await response.json();
        products = allProducts;
        displayProducts();
    } catch (error) {
        console.error('Ошибка загрузки товаров:', error);
        alert('Ошибка загрузки товаров');
    }
}

// Отображение товаров в таблице
function displayProducts() {
    const tbody = document.getElementById('productsTableBody');
    
    if (products.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" style="text-align: center; padding: 40px; color: #999;">Товары не найдены</td></tr>';
        return;
    }
    
    tbody.innerHTML = products.map(product => `
        <tr>
            <td>${product.id}</td>
            <td>
                <img src="${product.image_url}" class="product-image-small" 
                     onerror="this.src='https://via.placeholder.com/50x50?text=No+Image'">
            </td>
            <td>${product.name}</td>
            <td>${product.price} ₽</td>
            <td>${getCategoryName(product.category)}</td>
            <td>${product.stock}</td>
            <td class="action-btns">
                <button class="btn-edit" onclick="editProduct(${product.id})">Изменить</button>
                <button class="btn-delete" onclick="deleteProduct(${product.id})">Удалить</button>
            </td>
        </tr>
    `).join('');
}

// Получить название категории
function getCategoryName(category) {
    const categories = {
        'disposable': 'Одноразки',
        'pods': 'Под-системы',
        'liquids': 'Жидкости',
        'accessories': 'Аксессуары',
        'other': 'Другое'
    };
    return categories[category] || category;
}

// Показать форму добавления товара
function showAddProductForm() {
    document.getElementById('modalTitle').textContent = 'Добавить товар';
    document.getElementById('productForm').reset();
    document.getElementById('productId').value = '';
    document.getElementById('productModal').style.display = 'flex';
}

// Редактирование товара
function editProduct(productId) {
    const product = products.find(p => p.id === productId);
    if (!product) return;
    
    document.getElementById('modalTitle').textContent = 'Редактировать товар';
    document.getElementById('productId').value = product.id;
    document.getElementById('productName').value = product.name;
    document.getElementById('productDescription').value = product.description || '';
    document.getElementById('productPrice').value = product.price;
    document.getElementById('productImage').value = product.image_url || '';
    document.getElementById('productCategory').value = product.category;
    document.getElementById('productStock').value = product.stock;
    document.getElementById('productModal').style.display = 'flex';
}

// Закрыть модальное окно
function closeProductModal() {
    document.getElementById('productModal').style.display = 'none';
}

// Обработка формы товара
document.getElementById('productForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const productId = document.getElementById('productId').value;
    const productData = {
        name: document.getElementById('productName').value,
        description: document.getElementById('productDescription').value,
        price: parseFloat(document.getElementById('productPrice').value),
        image_url: document.getElementById('productImage').value,
        category: document.getElementById('productCategory').value,
        stock: parseInt(document.getElementById('productStock').value),
        active: 1
    };
    
    try {
        let response;
        if (productId) {
            // Обновление существующего товара
            response = await fetch(`${API_URL}/api/products/${productId}`, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(productData)
            });
        } else {
            // Добавление нового товара
            response = await fetch(`${API_URL}/api/products`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(productData)
            });
        }
        
        if (response.ok) {
            alert(productId ? 'Товар обновлен!' : 'Товар добавлен!');
            closeProductModal();
            loadProducts();
        } else {
            alert('Ошибка при сохранении товара');
        }
    } catch (error) {
        console.error('Ошибка:', error);
        alert('Ошибка при сохранении товара');
    }
});

// Удаление товара
async function deleteProduct(productId) {
    if (!confirm('Вы уверены, что хотите удалить этот товар?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/api/products/${productId}`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            alert('Товар удален!');
            loadProducts();
        } else {
            alert('Ошибка при удалении товара');
        }
    } catch (error) {
        console.error('Ошибка:', error);
        alert('Ошибка при удалении товара');
    }
}

// Загрузка заказов
async function loadOrders() {
    try {
        const response = await fetch(`${API_URL}/api/orders`);
        orders = await response.json();
        displayOrders();
    } catch (error) {
        console.error('Ошибка загрузки заказов:', error);
        alert('Ошибка загрузки заказов');
    }
}

// Фильтрация заказов
function filterOrders(status) {
    currentOrderFilter = status;
    
    document.querySelectorAll('.filter-btn').forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');
    
    displayOrders();
}

// Отображение заказов
function displayOrders() {
    const ordersList = document.getElementById('ordersList');
    
    const filteredOrders = currentOrderFilter === 'all' 
        ? orders 
        : orders.filter(o => o.status === currentOrderFilter);
    
    if (filteredOrders.length === 0) {
        ordersList.innerHTML = '<div style="text-align: center; padding: 40px; color: #999;">Заказы не найдены</div>';
        return;
    }
    
    ordersList.innerHTML = filteredOrders.map(order => `
        <div class="order-card">
            <div class="order-header">
                <div>
                    <div class="order-id">Заказ №${order.id}</div>
                    <small style="color: #999;">${new Date(order.created_at).toLocaleString('ru-RU')}</small>
                </div>
                <span class="order-status ${order.status}">${getStatusName(order.status)}</span>
            </div>
            
            <div class="order-info">
                <p><strong>Клиент:</strong> ${order.username || 'Гость'} ${order.user_id ? `(ID: ${order.user_id})` : ''}</p>
                <p><strong>Телефон:</strong> ${order.phone || 'Не указан'}</p>
                <p><strong>Адрес:</strong> ${order.address || 'Не указан'}</p>
                ${order.comment ? `<p><strong>Комментарий:</strong> ${order.comment}</p>` : ''}
            </div>
            
            <div class="order-items">
                <strong>Товары:</strong>
                ${order.items.map(item => `
                    <div class="order-item">
                        <span>${item.name} x ${item.quantity}</span>
                        <span>${(item.price * item.quantity).toFixed(2)} ₽</span>
                    </div>
                `).join('')}
            </div>
            
            <div class="order-info">
                <p><strong>Итого:</strong> ${order.total_price.toFixed(2)} ₽</p>
            </div>
            
            <div class="order-actions">
                <select id="status-${order.id}">
                    <option value="pending" ${order.status === 'pending' ? 'selected' : ''}>В обработке</option>
                    <option value="confirmed" ${order.status === 'confirmed' ? 'selected' : ''}>Подтвержден</option>
                    <option value="completed" ${order.status === 'completed' ? 'selected' : ''}>Завершен</option>
                    <option value="cancelled" ${order.status === 'cancelled' ? 'selected' : ''}>Отменен</option>
                </select>
                <button onclick="updateOrderStatus(${order.id})">Обновить статус</button>
            </div>
        </div>
    `).join('');
}

// Получить название статуса
function getStatusName(status) {
    const statuses = {
        'pending': 'В обработке',
        'confirmed': 'Подтвержден',
        'completed': 'Завершен',
        'cancelled': 'Отменен'
    };
    return statuses[status] || status;
}

// Обновление статуса заказа
async function updateOrderStatus(orderId) {
    const newStatus = document.getElementById(`status-${orderId}`).value;
    
    try {
        const response = await fetch(`${API_URL}/api/orders/${orderId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ status: newStatus })
        });
        
        if (response.ok) {
            alert('Статус заказа обновлен!');
            loadOrders();
        } else {
            alert('Ошибка при обновлении статуса');
        }
    } catch (error) {
        console.error('Ошибка:', error);
        alert('Ошибка при обновлении статуса');
    }
}

// Инициализация
document.addEventListener('DOMContentLoaded', () => {
    loadProducts();
    initDragAndDrop();
});

// ====== DRAG & DROP ЗАГРУЗЧИК ИЗОБРАЖЕНИЙ ======
function initDragAndDrop() {
    const dropZone = document.getElementById('dropZone');
    const imageInput = document.getElementById('imageInput');
    const previewContainer = document.getElementById('previewContainer');
    
    if (!dropZone) return;
    
    // Клик на зону открывает диалог выбора файла
    dropZone.addEventListener('click', () => imageInput.click());
    
    // Drag over эффект
    dropZone.addEventListener('dragover', e => {
        e.preventDefault();
        dropZone.classList.add('dragging');
        dropZone.style.borderColor = '#ff00ff';
        dropZone.style.boxShadow = '0 0 30px rgba(255,0,255,0.6)';
    });
    
    // Drag leave возвращает стиль
    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('dragging');
        dropZone.style.borderColor = '#8a2be2';
        dropZone.style.boxShadow = 'none';
    });
    
    // Drop обработка
    dropZone.addEventListener('drop', e => {
        e.preventDefault();
        dropZone.classList.remove('dragging');
        dropZone.style.borderColor = '#8a2be2';
        dropZone.style.boxShadow = 'none';
        
        const file = e.dataTransfer.files[0];
        if (file && file.type.startsWith('image/')) {
            uploadAndPreview(file);
        } else {
            alert('Пожалуйста, загрузите изображение (JPG, PNG, WebP)');
        }
    });
    
    // Выбор файла через input
    imageInput.addEventListener('change', e => {
        if (e.target.files[0]) uploadAndPreview(e.target.files[0]);
    });
}

function uploadAndPreview(file) {
    const previewContainer = document.getElementById('previewContainer');
    
    // Показываем превью сразу (локально)
    const reader = new FileReader();
    reader.onload = e => {
        previewContainer.innerHTML = `
            <img src="${e.target.result}" 
                 style="max-width:100%; max-height:300px; border-radius:12px; border:2px solid #ff00ff; margin-top:10px;">
            <div style="margin-top:10px; color:#00ff88; font-size:0.9rem;">⏳ Загрузка...</div>
        `;
    };
    reader.readAsDataURL(file);
    
    // Загружаем на сервер
    const formData = new FormData();
    formData.append('file', file);
    
    fetch(`${API_URL}/api/upload`, {
        method: 'POST',
        body: formData
    })
    .then(r => r.json())
    .then(data => {
        if (data.url) {
            document.getElementById('productImage').value = data.url;
            previewContainer.innerHTML = `
                <img src="${data.url}" 
                     style="max-width:100%; max-height:300px; border-radius:12px; border:2px solid #8a2be2; margin-top:10px;">
                <div style="margin-top:10px; color:#00ff88; font-size:0.9rem;">✅ Успешно загружено!</div>
            `;
        } else {
            throw new Error('URL не получен');
        }
    })
    .catch(err => {
        console.error('Ошибка загрузки:', err);
        previewContainer.innerHTML += '<div style="color:#ff6666; margin-top:10px;">❌ Ошибка загрузки. Попробуйте ещё раз.</div>';
    });
}

