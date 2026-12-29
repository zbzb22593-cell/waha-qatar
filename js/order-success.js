import { auth, db } from './firebase-init.js';
import { onAuthStateChanged } from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js';
import { onValue, ref, update, serverTimestamp } from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-database.js';
import { formatQAR } from './business.js';
import { formatDuration } from './delivery.js';
import { toast, setBusy } from './ui.js';

const orderId = new URLSearchParams(window.location.search).get('id');
const loadingEl = document.getElementById('orderLoading');
const contentEl = document.getElementById('orderContent');
const errorEl = document.getElementById('orderError');
const scheduleBtn = document.getElementById('scheduleBtn');
const scheduleBox = document.getElementById('scheduleBox');
const scheduleForm = document.getElementById('scheduleForm');
const scheduleDate = document.getElementById('scheduleDate');
const scheduleError = document.getElementById('scheduleError');
const scheduleSuccess = document.getElementById('scheduleSuccess');

const statusLabels = { new: 'تم استلام الطلب — بانتظار المندوب', pending: 'تم استلام الطلب — بانتظار المندوب', preparing: 'قيد التجهيز — سيتصل بك المندوب قريبًا', delivered: 'تم التسليم', rejected: 'لم يتم التسليم', cancelled: 'تم إلغاء الطلب' };
const timeLabels = { morning: 'صباحًا (8:00 – 12:00)', evening: 'مساءً (4:00 – 8:00)', anytime: 'أي وقت لا يهم' };

let currentUser = null;
let order = null;

function formatDate(value) {
  if (!value) return '—';
  const date = new Date(`${value}T00:00:00`);
  return new Intl.DateTimeFormat('ar-QA', { weekday: 'long', day: 'numeric', month: 'long' }).format(date);
}

function showError(message) {
  loadingEl?.classList.add('hidden');
  contentEl?.classList.add('hidden');
  if (errorEl) {
    errorEl.classList.remove('hidden');
    errorEl.textContent = message;
  }
}

function populateDates() {
  if (!scheduleDate) return;
  scheduleDate.innerHTML = '';
  const formatter = new Intl.DateTimeFormat('ar-QA', { weekday: 'long', day: 'numeric', month: 'long' });
  for (let i = 1; i <= 14; i += 1) {
    const date = new Date();
    date.setDate(date.getDate() + i);
    const value = `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`;
    const option = document.createElement('option');
    option.value = value;
    option.textContent = formatter.format(date);
    scheduleDate.appendChild(option);
  }
}

function renderScheduleDisplay() {
  const el = document.getElementById('orderSchedule');
  if (!el) return;
  if (order?.requestedDate) {
    el.textContent = `${formatDate(order.requestedDate)} — ${order.requestedTimeLabel || timeLabels[order.requestedTime] || ''}`;
  } else {
    el.textContent = order?.needsScheduling ? 'لم يتم اختيار موعد بعد' : 'أقرب وقت متاح بعد تأكيد الطلب';
  }
}

function renderOrder() {
  loadingEl?.classList.add('hidden');
  contentEl?.classList.remove('hidden');
  const status = order.status || 'pending';
  document.getElementById('orderId').textContent = orderId || '—';
  document.getElementById('orderStatus').textContent = statusLabels[status] || status;
  const noteEl = document.getElementById('orderStatusNote');
  const rejectionEl = document.getElementById('orderRejection');
  const notes = {
    new: 'بانتظار قبول المندوب للطلب.',
    pending: 'بانتظار قبول المندوب للطلب.',
    preparing: 'طلبك قيد التجهيز وسيتصل بك المندوب قريبًا.',
    delivered: 'تم تسليم طلبك بنجاح.',
    cancelled: 'تم إلغاء الطلب.',
    rejected: 'تعذر تسليم الطلب.'
  };
  if (noteEl) {
    noteEl.textContent = notes[status] || '';
    noteEl.className = `status-note ${status}`;
  }
  if (rejectionEl) {
    if (status === 'rejected' && order.rejection) {
      const party = order.rejection.party === 'customer' ? 'العميل رفض الاستلام' : 'المندوب تعذر عليه التوصيل';
      rejectionEl.textContent = `السبب: ${party} — ${order.rejection.reason || 'بدون تفاصيل'}`;
      rejectionEl.classList.remove('hidden');
    } else {
      rejectionEl.classList.add('hidden');
      rejectionEl.textContent = '';
    }
  }
  document.getElementById('orderDate').textContent = order.createdAt ? new Date(order.createdAt).toLocaleString('ar-QA') : 'الآن';
  document.getElementById('orderName').textContent = order.name || '—';
  document.getElementById('orderPhone').textContent = order.phone || '—';
  document.getElementById('orderAddress').textContent = order.address || '—';
  document.getElementById('orderPayment').textContent = order.paymentLabel || order.payment || '—';
  document.getElementById('orderNotes').textContent = order.notes || 'لا توجد ملاحظات';
  document.getElementById('orderDistance').textContent = order.distanceKm != null ? `${Number(order.distanceKm).toFixed(1)} كم` : '—';
  document.getElementById('orderDuration').textContent = order.durationText || (order.durationMin != null ? formatDuration(order.durationMin) : '—');
  document.getElementById('orderTotal').textContent = formatQAR(order.total || 0);

  const itemsEl = document.getElementById('orderItems');
  itemsEl.innerHTML = (order.items || []).map((item) => `
    <div><span>${item.name} × ${item.qty}</span><strong>${formatQAR(item.lineTotal ?? item.price * item.qty)}</strong></div>`).join('');

  renderScheduleDisplay();
  populateDates();

  const canSchedule = status === 'pending' || status === 'new';
  if (order.needsScheduling && canSchedule) {
    scheduleBtn?.classList.remove('hidden');
    scheduleBox?.classList.add('hidden');
    if (order.requestedDate) {
      scheduleBox?.classList.remove('hidden');
      scheduleBtn?.classList.add('hidden');
      if (scheduleDate) scheduleDate.value = order.requestedDate;
      const timeInput = scheduleForm?.querySelector(`input[name="scheduleTime"][value="${order.requestedTime}"]`);
      if (timeInput) timeInput.checked = true;
    }
  } else {
    scheduleBtn?.classList.add('hidden');
    scheduleBox?.classList.add('hidden');
  }
}

function loadOrder() {
  if (!orderId) return showError('رقم الطلب غير موجود في الرابط. ارجع إلى الصفحة الرئيسية أو تواصل معنا.');
  onValue(ref(db, `orders/${currentUser.uid}/${orderId}`), (snapshot) => {
    if (!snapshot.exists()) return showError('لم نجد هذا الطلب. تأكد من الرابط أو تواصل معنا.');
    order = snapshot.val();
    renderOrder();
  }, (error) => {
    console.error(error);
    showError('تعذر تحميل تفاصيل الطلب. حاول مرة أخرى أو تواصل معنا.');
  });
}

scheduleBtn?.addEventListener('click', () => {
  scheduleBox?.classList.remove('hidden');
  scheduleBtn?.classList.add('hidden');
});

scheduleForm?.addEventListener('submit', async (event) => {
  event.preventDefault();
  scheduleError?.classList.remove('show');
  scheduleSuccess?.classList.add('hidden');
  const date = scheduleDate.value;
  const time = scheduleForm.querySelector('input[name="scheduleTime"]:checked')?.value;
  if (!date || !time) {
    if (scheduleError) { scheduleError.textContent = 'يرجى اختيار التاريخ والوقت.'; scheduleError.classList.add('show'); }
    return;
  }
  const button = scheduleForm.querySelector('button[type="submit"]');
  setBusy(button, true, 'جارٍ الحفظ...');
  try {
    await update(ref(db, `orders/${currentUser.uid}/${orderId}`), {
      requestedDate: date,
      requestedTime: time,
      requestedTimeLabel: timeLabels[time],
      scheduleUpdatedAt: serverTimestamp()
    });
    order.requestedDate = date;
    order.requestedTime = time;
    order.requestedTimeLabel = timeLabels[time];
    renderScheduleDisplay();
    if (scheduleSuccess) { scheduleSuccess.textContent = 'تم حفظ موعد الاستلام بنجاح.'; scheduleSuccess.classList.remove('hidden'); }
    toast('تم حفظ موعد الاستلام.', 'ok');
  } catch (error) {
    console.error(error);
    if (scheduleError) { scheduleError.textContent = 'تعذر حفظ الموعد. حاول مرة أخرى أو تواصل معنا.'; scheduleError.classList.add('show'); }
  } finally {
    setBusy(button, false);
  }
});

onAuthStateChanged(auth, (user) => {
  if (!user) {
    window.location.replace(`/pages/auth.html?redirect=order&id=${encodeURIComponent(orderId || '')}`);
    return;
  }
  if (user.providerData?.some((p) => p.providerId === 'password') && !user.emailVerified) {
    window.location.replace(`/pages/auth.html?redirect=order&id=${encodeURIComponent(orderId || '')}&verify=1`);
    return;
  }
  currentUser = user;
  loadOrder();
});
