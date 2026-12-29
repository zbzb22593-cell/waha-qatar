import { getProduct } from './products.js';
import { formatQAR } from './business.js';
import { toast, escapeHtml } from './ui.js';

export const CART_KEY = 'myah_alwaha_cart_v1';
let drawer, overlay;

function readCart() {
  try {
    const raw = JSON.parse(localStorage.getItem(CART_KEY) || '[]');
    if (!Array.isArray(raw)) return [];
    return raw
      .filter((item) => item && getProduct(item.id) && Number(item.qty) > 0)
      .map((item) => ({ id: item.id, qty: Math.min(99, Math.max(1, parseInt(item.qty, 10) || 1)) }));
  } catch {
    return [];
  }
}

function writeCart(cart) {
  localStorage.setItem(CART_KEY, JSON.stringify(cart));
  document.dispatchEvent(new CustomEvent('cart:updated', { detail: { cart } }));
  updateBadge();
  renderCart();
}

export function getCart() { return readCart(); }

export function detailedCart() {
  return readCart().map((item) => {
    const product = getProduct(item.id);
    return { ...item, product, lineTotal: product.price * item.qty };
  });
}

export function cartCount() { return readCart().reduce((sum, item) => sum + item.qty, 0); }
export function cartSubtotal() { return detailedCart().reduce((sum, item) => sum + item.lineTotal, 0); }

export function addToCart(id, qty = 1) {
  const product = getProduct(id);
  if (!product) return;
  const cart = readCart();
  const found = cart.find((item) => item.id === id);
  if (found) found.qty = Math.min(99, found.qty + qty);
  else cart.push({ id, qty: Math.min(99, Math.max(1, qty)) });
  writeCart(cart);
  openCart();
  toast(`تمت إضافة ${product.name} إلى السلة`, 'ok');
}

export function setQty(id, qty) {
  const cart = readCart();
  const found = cart.find((item) => item.id === id);
  if (!found) return;
  found.qty = Math.max(0, Math.min(99, qty));
  writeCart(cart.filter((item) => item.qty > 0));
}

export function removeFromCart(id) {
  writeCart(readCart().filter((item) => item.id !== id));
}

export function clearCart() { writeCart([]); }

export function updateBadge() {
  const count = cartCount();
  document.querySelectorAll('[data-cart-count]').forEach((el) => {
    el.textContent = String(count);
    el.setAttribute('aria-label', `${count} عنصر في السلة`);
  });
}

function injectDrawer() {
  if (document.getElementById('cartDrawer')) {
    drawer = document.getElementById('cartDrawer');
    overlay = document.getElementById('cartOverlay');
    return;
  }
  overlay = document.createElement('div');
  overlay.className = 'cart-overlay';
  overlay.id = 'cartOverlay';
  overlay.setAttribute('aria-hidden', 'true');
  drawer = document.createElement('aside');
  drawer.className = 'cart-drawer';
  drawer.id = 'cartDrawer';
  drawer.setAttribute('aria-hidden', 'true');
  drawer.setAttribute('aria-label', 'سلة المشتريات');
  drawer.innerHTML = `
    <div class="cart-head">
      <h2>سلة المشتريات</h2>
      <button class="cart-close" id="cartClose" type="button">✕ خروج</button>
    </div>
    <div class="cart-items" id="cartItems"></div>
    <div class="cart-foot" id="cartFoot">
      <div class="cart-total">
        <div>الإجمالي<small>الأسعار بالريال القطري · التوصيل مجاني داخل الدوحة</small></div>
        <span id="cartTotal">0.00 ر.ق</span>
      </div>
      <div class="cart-actions">
        <button class="btn btn-primary btn-block" id="cartContinue" type="button">متابعة الطلب</button>
        <button class="btn btn-outline btn-block" id="cartBrowse" type="button">اختيار منتجات أخرى</button>
      </div>
    </div>`;
  document.body.append(overlay, drawer);
  overlay.addEventListener('click', closeCart);
  drawer.addEventListener('click', (event) => {
    if (event.target.closest('#cartClose')) return closeCart();
    if (event.target.closest('#cartContinue')) {
      if (!readCart().length) return toast('أضف منتجًا واحدًا على الأقل أولًا', 'err');
      window.location.href = '/pages/checkout.html';
      return;
    }
    if (event.target.closest('#cartBrowse') || event.target.closest('[data-cart-browse]')) {
      closeCart();
      scrollToProducts();
      return;
    }
    const inc = event.target.closest('[data-inc]');
    if (inc) {
      const item = readCart().find((entry) => entry.id === inc.dataset.inc);
      if (item) setQty(item.id, item.qty + 1);
      return;
    }
    const dec = event.target.closest('[data-dec]');
    if (dec) {
      const item = readCart().find((entry) => entry.id === dec.dataset.dec);
      if (item) setQty(item.id, item.qty - 1);
      return;
    }
    const remove = event.target.closest('[data-remove]');
    if (remove) removeFromCart(remove.dataset.remove);
  });
}

function scrollToProducts() {
  const products = document.getElementById('products');
  if (products) products.scrollIntoView({ behavior: 'smooth', block: 'start' });
  else window.location.href = '/#products';
}

export function renderCart() {
  if (!drawer) return;
  const items = detailedCart();
  const itemsEl = drawer.querySelector('#cartItems');
  const footEl = drawer.querySelector('#cartFoot');
  const totalEl = drawer.querySelector('#cartTotal');
  if (!items.length) {
    itemsEl.innerHTML = `
      <div class="cart-empty">
        <svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M6 6h15l-1.5 9h-12z"/><path d="M6 6 5 3H2"/><circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/></svg>
        <p>سلتك فارغة حاليًا.</p>
        <button class="btn btn-primary" type="button" data-cart-browse>تسوق الآن</button>
      </div>`;
    footEl.classList.add('hidden');
    return;
  }
  footEl.classList.remove('hidden');
  itemsEl.innerHTML = items.map(({ product, qty, lineTotal }) => `
    <div class="cart-item">
      <div class="cart-item-img"><img src="${product.image}" alt="${escapeHtml(product.name)}" loading="lazy"></div>
      <div>
        <div class="cart-item-name">${escapeHtml(product.name)}</div>
        <div class="cart-item-size">${escapeHtml(product.size)}</div>
        <div class="qty" aria-label="الكمية">
          <button type="button" data-dec="${product.id}" aria-label="تقليل الكمية">−</button>
          <span>${qty}</span>
          <button type="button" data-inc="${product.id}" aria-label="زيادة الكمية">+</button>
        </div>
      </div>
      <div class="cart-item-side">
        <div class="cart-item-price">${formatQAR(lineTotal)}</div>
        <button class="remove-btn" type="button" data-remove="${product.id}">إزالة</button>
      </div>
    </div>`).join('');
  totalEl.textContent = formatQAR(cartSubtotal());
}

export function openCart() {
  injectDrawer();
  renderCart();
  overlay.classList.add('open');
  overlay.setAttribute('aria-hidden', 'false');
  drawer.classList.add('open');
  drawer.setAttribute('aria-hidden', 'false');
  document.body.classList.add('drawer-open');
  drawer.querySelector('#cartClose')?.focus();
}

export function closeCart() {
  if (!drawer) return;
  overlay.classList.remove('open');
  overlay.setAttribute('aria-hidden', 'true');
  drawer.classList.remove('open');
  drawer.setAttribute('aria-hidden', 'true');
  document.body.classList.remove('drawer-open');
}

document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape') closeCart();
});

document.addEventListener('DOMContentLoaded', () => {
  injectDrawer();
  renderCart();
  updateBadge();
});

document.addEventListener('click', (event) => {
  if (event.target.closest('[data-cart-open]')) {
    event.preventDefault();
    openCart();
  }
});

window.MyahCart = { addToCart, openCart, closeCart, getCart, clearCart, setQty, removeFromCart, cartCount, cartSubtotal };
