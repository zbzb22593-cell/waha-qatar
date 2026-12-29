import { auth, db } from './firebase-init.js';
import { onAuthStateChanged } from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js';
import { push, ref, serverTimestamp, set } from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-database.js';
import { BUSINESS, PAYMENT_METHODS, formatQAR, normalizeQatarPhone } from './business.js';
import { detailedCart, cartSubtotal, clearCart } from './cart.js';
import { estimateDelivery, geocodeAddress, formatDuration } from './delivery.js';
import { toast, setBusy, escapeHtml } from './ui.js';

const form = document.getElementById('checkoutForm');
const summaryItems = document.getElementById('summaryItems');
const summarySubtotal = document.getElementById('summarySubtotal');
const summaryDelivery = document.getElementById('summaryDelivery');
const summaryTotal = document.getElementById('summaryTotal');
const paymentMethods = document.getElementById('paymentMethods');
const checkoutEmail = document.getElementById('checkoutEmail');
const mapHint = document.getElementById('geocodeHint');
const useLocationBtn = document.getElementById('useLocationBtn');
const estimateBox = document.getElementById('estimateBox');
const checkoutError = document.getElementById('checkoutError');
const submitBtn = document.getElementById('submitOrderBtn');
const addressInput = document.getElementById('addressInput');
const nameInput = document.getElementById('nameInput');
const phoneInput = document.getElementById('phoneInput');
const notesInput = document.getElementById('notesInput');
const consentInput = document.getElementById('consentInput');

let currentUser = null;
let initialized = false;
let map = null;
let customerMarker = null;
let pinIcon = null;
let customerLatLng = null;
let geocodedAddress = '';
let estimate = null;
let geocodeTimer = null;

function showError(message, field) {
  if (!checkoutError) return;
  checkoutError.textContent = message;
  checkoutError.classList.add('show');
  if (field) {
    field.classList.add('invalid');
    field.focus({ preventScroll: true });
  }
  checkoutError.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

function clearErrors() {
  checkoutError?.classList.remove('show');
  form?.querySelectorAll('.invalid').forEach((el) => el.classList.remove('invalid'));
}

function renderSummary() {
  if (!summaryItems) return;
  const items = detailedCart();
  if (!items.length) {
    summaryItems.innerHTML = '<p class="muted">السلة فارغة. <a href="/#products">اختر منتجاتك أولًا</a>.</p>';
    summarySubtotal.textContent = formatQAR(0);
    summaryDelivery.textContent = '—';
    summaryTotal.textContent = formatQAR(0);
    if (submitBtn) submitBtn.disabled = true;
    return;
  }
  summaryItems.innerHTML = items.map(({ product, qty, lineTotal }) => `
    <div class="summary-item"><span>${escapeHtml(product.name)} × ${qty}</span><strong>${formatQAR(lineTotal)}</strong></div>`).join('');
  const subtotal = cartSubtotal();
  summarySubtotal.textContent = formatQAR(subtotal);
  summaryDelivery.textContent = BUSINESS.deliveryFree ? 'مجاني داخل الدوحة' : '—';
  summaryTotal.textContent = formatQAR(subtotal);
}

function renderPayments() {
  if (!paymentMethods) return;
  paymentMethods.innerHTML = PAYMENT_METHODS.map((method, index) => `
    <label class="radio-card">
      <input type="radio" name="payment" value="${method.id}" ${index === 0 ? 'checked' : ''} required>
      <span><strong>${method.label}</strong><small>${method.note}</small></span>
    </label>`).join('');
}

function setCustomer(lat, lng, manual) {
  customerLatLng = { lat, lng };
  if (map) {
    if (!customerMarker) {
      customerMarker = L.marker([lat, lng], { draggable: true, icon: pinIcon }).addTo(map);
      customerMarker.on('dragend', () => {
        const point = customerMarker.getLatLng();
        setCustomer(point.lat, point.lng, true);
      });
    } else {
      customerMarker.setLatLng([lat, lng]);
    }
    if (manual) {
      geocodedAddress = '';
      if (mapHint) mapHint.textContent = 'تم تحديد الموقع يدويًا. يمكنك تحريك الدبوس لضبطه.';
    }
  }
  updateEstimate();
}

function initMap() {
  const mapEl = document.getElementById('map');
  if (!mapEl) return;
  if (typeof L === 'undefined') {
    mapEl.outerHTML = '<div class="form-note">تعذر تحميل الخريطة. اكتب عنوانك وسنحاول تحديد الموقع تلقائيًا، أو تواصل معنا هاتفيًا.</div>';
    return;
  }
  map = L.map('map', { scrollWheelZoom: false }).setView([25.2854, 51.5310], 11);
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>'
  }).addTo(map);
  pinIcon = L.divIcon({ className: 'map-pin', html: '<span></span>', iconSize: [24, 24], iconAnchor: [12, 12] });
  const companyIcon = L.divIcon({ className: 'map-pin company', html: '<span></span>', iconSize: [24, 24], iconAnchor: [12, 12] });
  L.marker([BUSINESS.company.lat, BUSINESS.company.lng], { icon: companyIcon })
    .addTo(map)
    .bindTooltip('مستودع مياه الواحة');
  map.on('click', (event) => setCustomer(event.latlng.lat, event.latlng.lng, true));
}

async function updateEstimate() {
  if (!estimateBox) return;
  if (!customerLatLng) {
    estimate = null;
    estimateBox.className = 'estimate';
    estimateBox.innerHTML = '<h3>تقدير التوصيل</h3><p class="estimate-note">أدخل عنوانك أو حدد موقعك على الخريطة لحساب المسافة والوقت.</p>';
    return;
  }
  estimateBox.className = 'estimate';
  estimateBox.innerHTML = '<h3>تقدير التوصيل</h3><p class="estimate-note">جارٍ حساب المسافة والوقت...</p>';
  try {
    const result = await estimateDelivery(customerLatLng);
    estimate = result;
    estimateBox.innerHTML = `
      <h3>تقدير التوصيل من مستودعنا</h3>
      <div class="estimate-row"><span>المسافة</span><strong>${result.distanceKm.toFixed(1)} كم</strong></div>
      <div class="estimate-row"><span>الوقت المتوقع</span><strong>${formatDuration(result.durationMin)}</strong></div>
      <div class="estimate-row"><span>طريقة الحساب</span><strong>${result.source === 'osrm' ? 'مسار الطريق' : 'تقدير مباشر'}</strong></div>
      <p class="estimate-note">${result.needsScheduling
        ? 'المسافة تتطلب أكثر من يوم؛ ستتمكن من اختيار تاريخ ووقت الاستلام بعد تأكيد الطلب.'
        : 'الوقت تقديري وقد يتأثر بحركة المرور. سيتم تأكيد الموعد معك.'}${result.source === 'fallback' ? ' (تقدير تقريبي)' : ''}</p>`;
    if (result.needsScheduling) estimateBox.classList.add('warn');
  } catch (error) {
    estimate = null;
    estimateBox.className = 'estimate err';
    estimateBox.innerHTML = '<h3>تعذر حساب المسافة</h3><p class="estimate-note">تأكد أن العنوان داخل قطر وأن الدبوس على الموقع الصحيح، ثم حاول مرة أخرى.</p>';
  }
}

function init() {
  if (checkoutEmail) checkoutEmail.textContent = currentUser?.email || '';
  renderSummary();
  renderPayments();
  initMap();

  addressInput?.addEventListener('input', () => {
    clearTimeout(geocodeTimer);
    const value = addressInput.value.trim();
    addressInput.classList.remove('invalid');
    if (value.length < 8) return;
    if (mapHint) mapHint.textContent = 'جارٍ تحديد الموقع من العنوان...';
    geocodeTimer = setTimeout(async () => {
      const result = await geocodeAddress(value);
      if (!result) {
        if (mapHint) mapHint.textContent = 'لم نتمكن من تحديد العنوان تلقائيًا. حدد موقعك على الخريطة.';
        return;
      }
      setCustomer(result.lat, result.lon, false);
      geocodedAddress = result.displayName || '';
      if (map) map.setView([result.lat, result.lon], 14);
      if (mapHint) mapHint.textContent = 'تم تحديد الموقع تقريبيًا. حرّك الدبوس إذا لزم.';
    }, 900);
  });

  useLocationBtn?.addEventListener('click', () => {
    if (!navigator.geolocation) return toast('المتصفح لا يدعم تحديد الموقع.', 'err');
    if (mapHint) mapHint.textContent = 'جارٍ تحديد موقعك...';
    navigator.geolocation.getCurrentPosition(
      (position) => {
        setCustomer(position.coords.latitude, position.coords.longitude, true);
        if (map) map.setView([position.coords.latitude, position.coords.longitude], 15);
        if (mapHint) mapHint.textContent = 'تم استخدام موقعك الحالي. يمكنك تحريك الدبوس.';
      },
      () => {
        if (mapHint) mapHint.textContent = 'تعذر الحصول على موقعك. حدد الموقع على الخريطة.';
        toast('تعذر الحصول على موقعك.', 'err');
      },
      { enableHighAccuracy: true, timeout: 10000 }
    );
  });

  form?.addEventListener('submit', handleSubmit);
}

async function handleSubmit(event) {
  event.preventDefault();
  clearErrors();
  if (!currentUser) return;
  if (!detailedCart().length) return showError('السلة فارغة. أضف منتجات أولًا.');

  const name = nameInput.value.trim();
  const phone = normalizeQatarPhone(phoneInput.value);
  const address = addressInput.value.trim();
  const notes = notesInput.value.trim();
  const payment = form.querySelector('input[name="payment"]:checked')?.value;

  if (name.length < 2) return showError('يرجى كتابة الاسم.', nameInput);
  if (!phone) return showError('يرجى كتابة رقم هاتف قطري صحيح (مثال: 33333333).', phoneInput);
  if (address.length < 10) return showError('يرجى كتابة عنوان منزلي أوضح (10 أحرف على الأقل).', addressInput);
  if (notes.length > 500) return showError('الملاحظات طويلة جدًا (الحد 500 حرف).', notesInput);
  if (!payment) return showError('يرجى اختيار طريقة الدفع.');
  if (!consentInput.checked) return showError('يرجى الموافقة على الشروط وسياسة الخصوصية.');

  if (!customerLatLng) {
    const result = await geocodeAddress(address);
    if (result) {
      setCustomer(result.lat, result.lon, false);
      geocodedAddress = result.displayName || '';
    }
  }
  if (!customerLatLng) return showError('حدد موقعك على الخريطة أو اكتب عنوانًا أوضح.', addressInput);
  if (!estimate) await updateEstimate();
  if (!estimate) return showError('تعذر حساب مسافة التوصيل. حدد موقعك على الخريطة.', addressInput);

  const paymentMeta = PAYMENT_METHODS.find((method) => method.id === payment);
  const subtotal = cartSubtotal();
  const order = {
    uid: currentUser.uid,
    userEmail: currentUser.email,
    name,
    phone,
    address,
    notes: notes || '',
    payment,
    paymentLabel: paymentMeta?.label || payment,
    items: detailedCart().map(({ product, qty }) => ({
      id: product.id, name: product.name, size: product.size,
      price: product.price, qty, lineTotal: product.price * qty
    })),
    subtotal,
    deliveryFee: 0,
    total: subtotal,
    distanceKm: Number(estimate.distanceKm.toFixed(2)),
    durationMin: Math.round(estimate.durationMin),
    durationText: formatDuration(estimate.durationMin),
    needsScheduling: Boolean(estimate.needsScheduling),
    requestedDate: null,
    requestedTime: null,
    requestedTimeLabel: null,
    customerCoords: customerLatLng,
    geocodedAddress: geocodedAddress || '',
    status: 'pending',
    statusUpdatedAt: serverTimestamp(),
    statusHistory: {
      [Date.now()]: { status: 'pending', at: serverTimestamp(), by: currentUser.email }
    },
    createdAt: serverTimestamp(),
    updatedAt: serverTimestamp()
  };

  setBusy(submitBtn, true, 'جارٍ تأكيد الطلب...');
  try {
    const orderRef = push(ref(db, `orders/${currentUser.uid}`));
    await set(orderRef, order);
    sessionStorage.setItem('myah_last_order_id', orderRef.key);
    clearCart();
    window.location.href = `/pages/order-success.html?id=${orderRef.key}`;
  } catch (error) {
    console.error(error);
    if (error?.code === 'PERMISSION_DENIED') {
      showError('تعذر حفظ الطلب. تأكد من نشر قواعد Firebase (orders).');
    } else {
      showError('تعذر حفظ الطلب الآن. حاول مرة أخرى أو تواصل معنا.');
    }
  } finally {
    setBusy(submitBtn, false);
  }
}

try {
  onAuthStateChanged(auth, async (user) => {
    if (!user) {
      window.location.replace('/pages/auth.html?redirect=checkout');
      return;
    }
    if (user.providerData?.some((p) => p.providerId === 'password') && !user.emailVerified) {
      window.location.replace('/pages/auth.html?redirect=checkout&verify=1');
      return;
    }
    currentUser = user;
    if (!initialized) {
      initialized = true;
      init();
    }
  });
} catch (error) {
  console.error(error);
  showError('تعذر تهيئة تسجيل الدخول. تحقق من إعدادات Firebase والنطاقات المصرّح بها.');
}
