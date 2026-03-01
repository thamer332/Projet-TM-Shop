// Shopping Cart System for TM-Shop
let cart = JSON.parse(localStorage.getItem('tmshop_cart')) || [];

function updateCartDisplay() {
    const cartCount = document.getElementById('cartCount');
    if (!cartCount) return;
    
    const totalItems = cart.reduce((sum, item) => sum + item.quantity, 0);
    cartCount.textContent = totalItems;
    
    if (totalItems > 0) {
        cartCount.style.display = 'flex';
    } else {
        cartCount.style.display = 'none';
    }
}

function addToCart(name, price, image) {
    const existingItem = cart.find(item => item.name === name);
    
    if (existingItem) {
        existingItem.quantity++;
    } else {
        cart.push({
            name: name,
            price: price,
            image: image,
            quantity: 1
        });
    }
    
    localStorage.setItem('tmshop_cart', JSON.stringify(cart));
    updateCartDisplay();
    showNotification('✓ Produit ajouté au panier !');
}

function openCart() {
    const modal = document.getElementById('cartModal');
    if (!modal) return;
    modal.style.display = 'flex';
    displayCartItems();
}

function closeCart() {
    const modal = document.getElementById('cartModal');
    if (!modal) return;
    modal.style.display = 'none';
}

function displayCartItems() {
    const cartItemsContainer = document.getElementById('cartItems');
    const cartTotal = document.getElementById('cartTotal');
    
    if (!cartItemsContainer || !cartTotal) return;
    
    if (cart.length === 0) {
        cartItemsContainer.innerHTML = '<p class="empty-cart">Votre panier est vide</p>';
        cartTotal.textContent = '0 DT';
        return;
    }
    
    let total = 0;
    cartItemsContainer.innerHTML = '';
    
    cart.forEach((item, index) => {
        const itemTotal = item.price * item.quantity;
        total += itemTotal;
        
        const cartItem = document.createElement('div');
        cartItem.className = 'cart-item';
        cartItem.innerHTML = `
            <img src="${item.image}" alt="${item.name}">
            <div class="cart-item-details">
                <h4>${item.name}</h4>
                <p class="cart-item-price">${item.price} DT</p>
            </div>
            <div class="cart-item-quantity">
                <button onclick="updateQuantity(${index}, -1)">-</button>
                <span>${item.quantity}</span>
                <button onclick="updateQuantity(${index}, 1)">+</button>
            </div>
            <div class="cart-item-total">${itemTotal} DT</div>
            <button class="remove-item" onclick="removeFromCart(${index})">🗑️</button>
        `;
        cartItemsContainer.appendChild(cartItem);
    });
    
    cartTotal.textContent = total + ' DT';
}

function updateQuantity(index, change) {
    cart[index].quantity += change;
    
    if (cart[index].quantity <= 0) {
        cart.splice(index, 1);
    }
    
    localStorage.setItem('tmshop_cart', JSON.stringify(cart));
    updateCartDisplay();
    displayCartItems();
}

function removeFromCart(index) {
    cart.splice(index, 1);
    localStorage.setItem('tmshop_cart', JSON.stringify(cart));
    updateCartDisplay();
    displayCartItems();
    showNotification('Produit retiré du panier');
}

function clearCart() {
    if (confirm('Voulez-vous vraiment vider votre panier ?')) {
        cart = [];
        localStorage.setItem('tmshop_cart', JSON.stringify(cart));
        updateCartDisplay();
        displayCartItems();
        showNotification('Panier vidé');
    }
}

function checkout() {
    if (cart.length === 0) {
        alert('Votre panier est vide !');
        return;
    }
    
    localStorage.setItem('tmshop_checkout', JSON.stringify(cart));
    window.location.href = 'paaser un commande.html';
}

function showNotification(message) {
    const notification = document.createElement('div');
    notification.className = 'notification';
    notification.textContent = message;
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.classList.add('show');
    }, 10);
    
    setTimeout(() => {
        notification.classList.remove('show');
        setTimeout(() => notification.remove(), 300);
    }, 2000);
}

// Close cart when clicking outside
window.onclick = function(event) {
    const modal = document.getElementById('cartModal');
    if (modal && event.target === modal) {
        closeCart();
    }
}

// Initialize cart display when page loads
document.addEventListener('DOMContentLoaded', () => {
    updateCartDisplay();
    
    // Animation on scroll
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-in');
            }
        });
    }, observerOptions);

    document.querySelectorAll('.clothing-item, .category-card, .promo-item').forEach(el => {
        observer.observe(el);
    });
});
