import { auth, db } from './firebase-init.js';
import { onAuthStateChanged, sendEmailVerification, signOut } from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js';
import { onValue, ref, serverTimestamp, update } from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-database.js';
import { formatQAR } from './business.js';
import { escapeHtml, toast } from './ui.js';

const loadingEl = document.getElementById('accountLoading');
const guestEl = document.getElementById('accountGuest');
const contentEl = document.getElementById('accountContent');
const emailEl = document.getElementById('accountEmail');
const nameEl = document.getElementById('accountName');
const verifyEl = document.getElementById('accountVerify');
const resendBtn = document.getElementById('resendVerify');
const ordersList = document.getElementById('ordersList');
const ordersEmpty = document.getElementById('ordersEmpty');
const signOutBtn = document.getElementById('accountSignOut');

const statusLabels = {
  new: 'تم الاستلام',
  pending: 'تم الاستلام',
  preparing: 'قيد التجهيز',
  delivered: 'تم التسليم',
  rejected: 'لم يتم الاستلام',
  cancelled: 'تم إلغاء العملية'
};

function statusNote(order) {
  const status = order.status || 'pending';
  if (status === 'pending' || status === 'new') return 'بانتظار قبول المندوب للطلب.';
  if (status === 'preparing') return 'طلبك قيد التجهيز — سيتصل بك المندوب قريبًا.';
  if (status === 'delivered') return 'تم تسليم الطلب بنجاح.';
  if (status === 'cancelled') return 'تم إلغاء العملية.';
  if (status === 'rejected') {
    const party = order.rejection?.party === 'customer' ? 'العميل رفض الاستلام' : 'المندوب تعذر عليه التوصيل';
    return `لم يتم الاستلام — ${party}${order.rejection?.reason ? `: ${order.rejection.reason}` : ''}`;
  }
  return '';
}

function formatDate(value) {
  if (!value) return '—';
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return '—';
  return date.toLocaleString('ar-QA', { dateStyle: 'medium', timeStyle: 'short' });
}

function renderOrders(data) {
  const orders = Object.entries(data || {})
    .map(([id, value]) => ({ id, ...value }))
    .sort((a, b) => Number(b.createdAt || 0) - Number(a.createdAt || 0));
  if (!orders.length) {
    ordersList.innerHTML = '';
    ordersEmpty.classList.remove('hidden');
    return;
  }
  ordersEmpty.classList.add('hidden');
  ordersList.innerHTML = orders.map((order) => {
    const status = order.status || 'pending';
    const items = (order.items || []).map((item) => `<span>${escapeHtml(item.name)} × ${item.qty}</span>`).join('');
    const canCancel = status === 'pending' || status === 'new';
    return `
      <article class="order-card" data-order="${escapeHtml(order.id)}">
        <div class="order-card-head">
          <div><strong>طلب #${escapeHtml(order.id)}</strong><small>${formatDate(order.createdAt)}</small></div>
          <span class="order-badge ${escapeHtml(status)}">${statusLabels[status] || status}</span>
        </div>
        <div class="order-card-meta">
          <span>${formatQAR(order.total || 0)}</span>
          <span>${escapeHtml(order.paymentLabel || order.payment || '')}</span>
        </div>
        <div class="order-card-items">${items || '<span>لا توجد منتجات</span>'}</div>
        <p class="order-card-address">${escapeHtml(order.address || '')}</p>
        <p class="order-card-status">${escapeHtml(statusNote(order))}</p>
        <div class="order-card-actions">
          <a class="btn btn-outline btn-sm" href="/pages/order-success.html?id=${encodeURIComponent(order.id)}">تفاصيل الطلب</a>
          ${canCancel ? `<button class="btn btn-outline btn-sm cancel-order" type="button" data-cancel="${escapeHtml(order.id)}">إلغاء الطلب</button>` : ''}
        </div>
      </article>`;
  }).join('');
}

function loadOrders(uid) {
  onValue(ref(db, `orders/${uid}`), (snapshot) => {
    loadingEl?.classList.add('hidden');
    renderOrders(snapshot.val());
  }, (error) => {
    console.error(error);
    loadingEl?.classList.add('hidden');
    ordersEmpty.classList.remove('hidden');
    ordersEmpty.textContent = 'تعذر تحميل الطلبات. تحقق من اتصالك بالإنترنت ثم أعد المحاولة.';
  });
}

ordersList?.addEventListener('click', async (event) => {
  const button = event.target.closest('[data-cancel]');
  if (!button || !auth.currentUser) return;
  const orderId = button.dataset.cancel;
  if (!confirm('هل تريد إلغاء الطلب؟')) return;
  button.disabled = true;
  try {
    await update(ref(db, `orders/${auth.currentUser.uid}/${orderId}`), {
      status: 'cancelled',
      cancelledAt: serverTimestamp(),
      cancelReason: 'ألغى العميل الطلب',
      statusUpdatedAt: serverTimestamp(),
      [`statusHistory/${Date.now()}`]: { status: 'cancelled', at: serverTimestamp(), by: auth.currentUser.email }
    });
    toast('تم إلغاء الطلب.', 'ok');
  } catch (error) {
    console.error(error);
    toast('تعذر إلغاء الطلب. حاول مرة أخرى.', 'err');
  } finally {
    button.disabled = false;
  }
});

resendBtn?.addEventListener('click', async () => {
  if (!auth.currentUser) return;
  try {
    await sendEmailVerification(auth.currentUser);
    toast('أرسلنا رابط التأكيد إلى بريدك.', 'ok');
  } catch (error) {
    toast('تعذر إرسال رابط التأكيد.', 'err');
  }
});

signOutBtn?.addEventListener('click', async () => {
  await signOut(auth);
  window.location.href = '/index.html';
});

onAuthStateChanged(auth, (user) => {
  loadingEl?.classList.add('hidden');
  if (!user) {
    guestEl?.classList.remove('hidden');
    contentEl?.classList.add('hidden');
    return;
  }
  guestEl?.classList.add('hidden');
  contentEl?.classList.remove('hidden');
  if (emailEl) emailEl.textContent = user.email || '';
  if (nameEl) nameEl.textContent = user.displayName || (user.email || '').split('@')[0] || 'حسابي';
  const needsVerify = user.providerData?.some((p) => p.providerId === 'password') && !user.emailVerified;
  verifyEl?.classList.toggle('hidden', !needsVerify);
  loadOrders(user.uid);
});
