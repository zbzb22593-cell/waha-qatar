import { auth, db } from './firebase-init.js';
import {
  GoogleAuthProvider, isSignInWithEmailLink, onAuthStateChanged, signInWithEmailLink,
  signInWithPopup, signInWithRedirect, signOut
} from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js';
import { get, onValue, ref, serverTimestamp, set, update } from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-database.js';
import { formatQAR, isEmail } from './business.js';
import { escapeHtml, toast } from './ui.js';

const params = new URLSearchParams(window.location.search);
const inviteId = params.get('invite');
const invitedEmail = (params.get('email') || '').trim().toLowerCase();

const loginSection = document.getElementById('agentLogin');
const deniedSection = document.getElementById('agentDenied');
const dashboard = document.getElementById('agentDashboard');
const statusEl = document.getElementById('agentStatus');
const inviteInfo = document.getElementById('inviteInfo');
const userEmailEl = document.getElementById('agentUserEmail');
const signOutBtn = document.getElementById('agentSignOut');
const deniedSignOut = document.getElementById('agentDeniedSignOut');
const googleBtn = document.getElementById('agentGoogleBtn');
const emailLinkBox = document.getElementById('agentEmailLinkBox');
const linkForm = document.getElementById('agentLinkForm');
const linkEmail = document.getElementById('agentLinkEmail');
const linkError = document.getElementById('agentLinkError');
const ordersEl = document.getElementById('agentOrders');
const filterEl = document.getElementById('agentFilter');

let currentUser = null;
let ordersData = {};
let currentFilter = 'pending';
let agentActive = false;
let subscribed = false;

const statusLabels = {
  new: 'تم الاستلام', pending: 'تم الاستلام', preparing: 'قيد التجهيز',
  delivered: 'تم التسليم', rejected: 'لم يتم الاستلام', cancelled: 'تم إلغاء العملية'
};

function status(message, type = '') {
  if (!statusEl) return;
  statusEl.textContent = message;
  statusEl.className = `auth-status ${type}`.trim();
  statusEl.hidden = !message;
}

function errorMessage(error) {
  const code = error?.code || '';
  const map = {
    'auth/invalid-email': 'صيغة البريد غير صحيحة.',
    'auth/invalid-action-code': 'رابط الدعوة غير صالح أو مستخدم. اطلب من المدير دعوة جديدة.',
    'auth/expired-action-code': 'انتهت صلاحية رابط الدعوة. اطلب دعوة جديدة.',
    'auth/unauthorized-continue-uri': 'رابط الدعوة غير مصرّح به في Firebase. أضف نطاق الموقع إلى Authorized domains.',
    'auth/unauthorized-domain': 'هذا النطاق غير مصرّح به في Firebase.',
    'auth/popup-blocked': 'المتصفح منع نافذة Google. اسمح بالنوافذ المنبثقة.',
    'auth/operation-not-allowed': 'طريقة الدخول غير مفعّلة في Firebase. فعّل Google ورابط البريد.',
    'auth/network-request-failed': 'تعذر الاتصال بالشبكة.',
    'PERMISSION_DENIED': 'لا توجد صلاحية. تأكد من نشر قواعد Firebase ومن أن الدعوة مطابقة لبريدك.'
  };
  return map[code] || 'تعذر إكمال العملية. حاول مرة أخرى.';
}

function formatDate(value) {
  if (!value) return '—';
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? '—' : date.toLocaleString('ar-QA', { dateStyle: 'medium', timeStyle: 'short' });
}

function setInviteInfo() {
  if (!inviteInfo) return;
  inviteInfo.classList.remove('hidden');
  inviteInfo.innerHTML = invitedEmail
    ? `دعوة مندوب موجهة إلى: <strong>${escapeHtml(invitedEmail)}</strong>`
    : 'لا توجد دعوة مرتبطة بهذا الرابط. إذا كنت مندوبًا معتمدًا سجّل بحساب Google، أو اطلب من المدير إرسال دعوة.';
}

function showLogin() {
  loginSection?.classList.remove('hidden');
  deniedSection?.classList.add('hidden');
  dashboard?.classList.add('hidden');
  signOutBtn?.classList.add('hidden');
  userEmailEl.textContent = '';
  setInviteInfo();
}

function showDenied() {
  loginSection?.classList.add('hidden');
  deniedSection?.classList.remove('hidden');
  dashboard?.classList.add('hidden');
  signOutBtn?.classList.remove('hidden');
}

function showDashboard() {
  loginSection?.classList.add('hidden');
  deniedSection?.classList.add('hidden');
  dashboard?.classList.remove('hidden');
  signOutBtn?.classList.remove('hidden');
  if (!subscribed) {
    subscribed = true;
    onValue(ref(db, 'orders'), (snapshot) => {
      ordersData = snapshot.val() || {};
      renderOrders();
    }, (error) => {
      console.error(error);
      ordersEl.innerHTML = '<p class="dash-empty">تعذر تحميل الطلبات. تأكد من صلاحيات Firebase.</p>';
    });
  }
}

async function acceptInvite(user) {
  if (!inviteId) return false;
  const inviteSnap = await get(ref(db, `agentInvites/${inviteId}`));
  const invite = inviteSnap.val();
  if (!invite || !invite.email) return false;
  if (invite.email.toLowerCase() !== (user.email || '').toLowerCase()) return false;
  if (invite.status !== 'pending') return false;
  await set(ref(db, `agents/${user.uid}`), {
    email: user.email,
    active: true,
    inviteId,
    acceptedAt: serverTimestamp(),
    invitedBy: invite.invitedBy || ''
  });
  await update(ref(db, `agentInvites/${inviteId}`), {
    status: 'accepted',
    acceptedAt: serverTimestamp(),
    agentUid: user.uid
  });
  return true;
}

async function handleUser(user) {
  currentUser = user;
  if (!user) { showLogin(); return; }
  userEmailEl.textContent = user.email || '';
  signOutBtn?.classList.remove('hidden');
  if (agentActive) { showDashboard(); return; }
  let agentRecord = null;
  try {
    const agentSnap = await get(ref(db, `agents/${user.uid}`));
    agentRecord = agentSnap.val();
    if (agentRecord?.active === true) {
      agentActive = true;
      showDashboard();
      return;
    }
  } catch (error) {
    // No agent record yet; the invite flow below may grant access.
  }
  if (agentRecord) { showDenied(); return; }
  try {
    if (await acceptInvite(user)) {
      agentActive = true;
      showDashboard();
      return;
    }
  } catch (error) {
    console.error(error);
    status(errorMessage(error), 'err');
  }
  showDenied();
}

async function completeEmailLink(email) {
  if (!isEmail(email)) throw new Error('EMAIL_INVALID');
  await signInWithEmailLink(auth, email.trim().toLowerCase(), window.location.href);
}

googleBtn?.addEventListener('click', async () => {
  status('');
  const provider = new GoogleAuthProvider();
  provider.setCustomParameters({ prompt: 'select_account' });
  try {
    await signInWithPopup(auth, provider);
  } catch (error) {
    if (['auth/popup-blocked', 'auth/operation-not-supported-in-this-environment'].includes(error?.code)) {
      try { await signInWithRedirect(auth, provider); return; } catch (redirectError) { return status(errorMessage(redirectError), 'err'); }
    }
    status(errorMessage(error), 'err');
  }
});

linkForm?.addEventListener('submit', async (event) => {
  event.preventDefault();
  linkError?.classList.remove('show');
  const email = linkEmail.value.trim().toLowerCase();
  if (!isEmail(email)) {
    if (linkError) { linkError.textContent = 'صيغة البريد غير صحيحة.'; linkError.classList.add('show'); }
    return;
  }
  try {
    await completeEmailLink(email);
  } catch (error) {
    if (error?.message === 'EMAIL_INVALID') {
      if (linkError) { linkError.textContent = 'صيغة البريد غير صحيحة.'; linkError.classList.add('show'); }
    } else {
      status(errorMessage(error), 'err');
    }
  }
});

signOutBtn?.addEventListener('click', async () => {
  await signOut(auth);
  agentActive = false;
  subscribed = false;
  showLogin();
});
deniedSignOut?.addEventListener('click', async () => {
  await signOut(auth);
  agentActive = false;
  subscribed = false;
  showLogin();
});

function orderActionButtons(order) {
  const st = order.status || 'pending';
  const mine = order.agent?.uid && order.agent.uid === currentUser?.uid;
  if (st === 'pending' || st === 'new') {
    return `<button class="dash-btn primary small" type="button" data-accept data-uid="${escapeHtml(order.uid)}" data-id="${escapeHtml(order.id)}">قبول الطلب</button>
      ${rejectBox(order)}`;
  }
  if (st === 'preparing' && mine) {
    return `<button class="dash-btn primary small" type="button" data-deliver data-uid="${escapeHtml(order.uid)}" data-id="${escapeHtml(order.id)}">تم التسليم</button>
      ${rejectBox(order)}`;
  }
  if (st === 'preparing') {
    return `<span class="dash-note">تم قبول الطلب من قبل ${escapeHtml(order.agent?.email || 'مندوب آخر')}.</span>`;
  }
  return '';
}

function rejectBox(order) {
  return `<details class="reject-box">
    <summary>رفض / تعذر التسليم</summary>
    <form data-reject-form data-uid="${escapeHtml(order.uid)}" data-id="${escapeHtml(order.id)}">
      <div class="field"><label>سبب الرفض</label><select class="select" name="party" required>
        <option value="customer">العميل رفض الاستلام</option>
        <option value="agent">المندوب تعذر عليه التوصيل</option>
      </select></div>
      <div class="field"><label>التفاصيل</label><textarea class="textarea" name="reason" required placeholder="اكتب سبب الرفض..."></textarea></div>
      <button class="dash-btn danger small" type="submit">تأكيد الرفض</button>
    </form>
  </details>`;
}

function renderOrders() {
  const rows = [];
  Object.entries(ordersData).forEach(([uid, userOrders]) => {
    Object.entries(userOrders || {}).forEach(([id, order]) => rows.push({ id, uid, ...order }));
  });
  rows.sort((a, b) => Number(b.createdAt || 0) - Number(a.createdAt || 0));
  const filtered = rows.filter((order) => {
    const st = order.status || 'pending';
    if (currentFilter === 'all') return true;
    if (currentFilter === 'pending') return st === 'pending' || st === 'new';
    return st === currentFilter;
  });
  if (!filtered.length) {
    ordersEl.innerHTML = '<p class="dash-empty">لا توجد طلبات في هذه الحالة.</p>';
    return;
  }
  ordersEl.innerHTML = filtered.map((order) => {
    const st = order.status || 'pending';
    const items = (order.items || []).map((item) => `<span>${escapeHtml(item.name)} × ${item.qty}</span>`).join('');
    const digits = String(order.phone || '').replace(/\D/g, '');
    const wa = digits ? `https://wa.me/${digits}` : '';
    const rejection = st === 'rejected' && order.rejection
      ? `<div class="dash-alert">سبب الرفض: ${escapeHtml(order.rejection.party === 'customer' ? 'العميل رفض الاستلام' : 'المندوب تعذر عليه التوصيل')} — ${escapeHtml(order.rejection.reason || 'بدون تفاصيل')}</div>`
      : '';
    return `<article class="dash-order">
      <div class="dash-order-head">
        <div><strong>طلب #${escapeHtml(order.id)}</strong><small>${formatDate(order.createdAt)}</small></div>
        <span class="dash-badge ${escapeHtml(st)}">${statusLabels[st] || st}</span>
      </div>
      <div class="dash-order-meta">
        <span>الإجمالي: ${formatQAR(order.total || 0)}</span>
        <span>الدفع: ${escapeHtml(order.paymentLabel || order.payment || '—')}</span>
        <span>${escapeHtml(order.distanceKm != null ? `${Number(order.distanceKm).toFixed(1)} كم` : '')}</span>
      </div>
      <div class="dash-order-customer">
        <p><strong>العميل:</strong> ${escapeHtml(order.name || '—')}</p>
        <p><strong>الهاتف:</strong> ${escapeHtml(order.phone || '—')} ${wa ? `<a class="dash-btn small" href="${wa}" target="_blank" rel="noopener">واتساب</a>` : ''}</p>
        <p><strong>العنوان:</strong> ${escapeHtml(order.address || '—')}</p>
      </div>
      <div class="dash-order-items">${items || '<span>لا توجد منتجات</span>'}</div>
      ${order.notes ? `<p class="dash-order-notes"><strong>ملاحظات:</strong> ${escapeHtml(order.notes)}</p>` : ''}
      ${rejection}
      <div class="dash-order-actions">${orderActionButtons(order)}</div>
    </article>`;
  }).join('');
}

async function acceptOrder(uid, id) {
  if (!currentUser) return;
  await update(ref(db, `orders/${uid}/${id}`), {
    status: 'preparing',
    agent: { uid: currentUser.uid, email: currentUser.email || '', name: currentUser.displayName || '' },
    acceptedAt: serverTimestamp(),
    statusUpdatedAt: serverTimestamp(),
    [`statusHistory/${Date.now()}`]: { status: 'preparing', at: serverTimestamp(), by: currentUser.email || '' }
  });
  toast('تم قبول الطلب. سيظهر للعميل أنه قيد التجهيز.', 'ok');
}

async function deliverOrder(uid, id) {
  if (!currentUser) return;
  await update(ref(db, `orders/${uid}/${id}`), {
    status: 'delivered',
    deliveredAt: serverTimestamp(),
    statusUpdatedAt: serverTimestamp(),
    [`statusHistory/${Date.now()}`]: { status: 'delivered', at: serverTimestamp(), by: currentUser.email || '' }
  });
  toast('تم تسجيل تسليم الطلب.', 'ok');
}

async function rejectOrder(uid, id, party, reason) {
  if (!currentUser) return;
  await update(ref(db, `orders/${uid}/${id}`), {
    status: 'rejected',
    rejection: { party, reason, at: serverTimestamp(), by: currentUser.email || '' },
    rejectedAt: serverTimestamp(),
    statusUpdatedAt: serverTimestamp(),
    [`statusHistory/${Date.now()}`]: { status: 'rejected', at: serverTimestamp(), by: currentUser.email || '', reason }
  });
  toast('تم تسجيل رفض الطلب مع السبب.', 'ok');
}

ordersEl?.addEventListener('click', async (event) => {
  const acceptBtn = event.target.closest('[data-accept]');
  const deliverBtn = event.target.closest('[data-deliver]');
  try {
    if (acceptBtn) {
      await acceptOrder(acceptBtn.dataset.uid, acceptBtn.dataset.id);
    } else if (deliverBtn) {
      if (!confirm('تأكيد تسليم الطلب للعميل؟')) return;
      await deliverOrder(deliverBtn.dataset.uid, deliverBtn.dataset.id);
    }
  } catch (error) {
    console.error(error);
    toast(errorMessage(error), 'err');
  }
});

ordersEl?.addEventListener('submit', async (event) => {
  const form = event.target.closest('[data-reject-form]');
  if (!form) return;
  event.preventDefault();
  const reason = form.reason.value.trim();
  const party = form.party.value;
  if (!reason) return toast('يرجى كتابة سبب الرفض.', 'err');
  try {
    await rejectOrder(form.dataset.uid, form.dataset.id, party, reason);
    form.closest('details')?.removeAttribute('open');
  } catch (error) {
    console.error(error);
    toast(errorMessage(error), 'err');
  }
});

filterEl?.addEventListener('click', (event) => {
  const button = event.target.closest('[data-filter]');
  if (!button) return;
  currentFilter = button.dataset.filter;
  filterEl.querySelectorAll('button').forEach((b) => b.classList.toggle('active', b === button));
  renderOrders();
});

(async function init() {
  setInviteInfo();
  if (isSignInWithEmailLink(auth, window.location.href)) {
    if (invitedEmail) {
      try { await completeEmailLink(invitedEmail); }
      catch (error) { status(errorMessage(error), 'err'); }
    } else {
      emailLinkBox?.classList.remove('hidden');
      googleBtn?.classList.add('hidden');
      linkEmail?.focus();
    }
  }
  onAuthStateChanged(auth, handleUser);
})();
