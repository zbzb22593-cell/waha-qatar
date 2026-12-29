import { auth, db } from './firebase-init.js';
import {
  onAuthStateChanged, sendPasswordResetEmail, sendSignInLinkToEmail, signInWithEmailAndPassword,
  signOut, updatePassword
} from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js';
import { get, onValue, push, ref, serverTimestamp, set, update } from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-database.js';
import { formatQAR, isEmail } from './business.js';
import { escapeHtml, setBusy } from './ui.js';

const $ = (id) => document.getElementById(id);
const loginSection = $('adminLogin');
const setupSection = $('adminSetup');
const deniedSection = $('adminDenied');
const dashboard = $('adminDashboard');
const userEmailEl = $('adminUserEmail');
const signOutBtn = $('adminSignOut');
const loginStatus = $('adminLoginStatus');
const setupStatus = $('setupStatus');
const inviteStatus = $('inviteStatus');
const passwordStatus = $('passwordStatus');
const inviteLinkBox = $('inviteLinkBox');
const inviteLink = $('inviteLink');
const agentsTable = $('agentsTable');
const invitesTable = $('invitesTable');
const ordersTable = $('ordersTable');

let currentUser = null;
let agentsData = {};
let invitesData = {};
let ordersData = {};
let unsubscribers = [];

const statusLabels = {
  new: 'تم الاستلام', pending: 'تم الاستلام', preparing: 'قيد التجهيز',
  delivered: 'تم التسليم', rejected: 'لم يتم الاستلام', cancelled: 'تم إلغاء العملية'
};

function status(el, message, type = '') {
  if (!el) return;
  el.textContent = message;
  el.className = `auth-status ${type}`.trim();
  el.hidden = !message;
}

function errorMessage(error) {
  const code = error?.code || '';
  const map = {
    'auth/invalid-email': 'صيغة البريد غير صحيحة.',
    'auth/invalid-credential': 'البريد أو كلمة المرور غير صحيحة.',
    'auth/wrong-password': 'كلمة المرور غير صحيحة.',
    'auth/user-not-found': 'لا يوجد حساب بهذا البريد.',
    'auth/too-many-requests': 'محاولات كثيرة. انتظر ثم حاول مرة أخرى.',
    'auth/network-request-failed': 'تعذر الاتصال بالشبكة.',
    'auth/requires-recent-login': 'لأمان الحساب، سجّل الخروج ثم الدخول وأعد المحاولة.',
    'auth/operation-not-allowed': 'تسجيل البريد/كلمة المرور غير مفعّل في Firebase. فعّله من Authentication.',
    'auth/unauthorized-continue-uri': 'رابط الدعوة غير مصرّح به. أضف نطاق الموقع إلى Authorized domains.',
    'auth/unauthorized-domain': 'النطاق غير مصرّح به في Firebase.',
    'auth/email-already-in-use': 'البريد مستخدم مسبقًا.',
    'PERMISSION_DENIED': 'صلاحيات Firebase لا تسمح بهذه العملية. انشر قواعد قاعدة البيانات المحدثة.'
  };
  return map[code] || 'تعذر إكمال العملية. حاول مرة أخرى.';
}

function formatDate(value) {
  if (!value) return '—';
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? '—' : date.toLocaleString('ar-QA', { dateStyle: 'medium', timeStyle: 'short' });
}

function hideAll() {
  [loginSection, setupSection, deniedSection, dashboard].forEach((el) => el?.classList.add('hidden'));
}

function showLogin() {
  hideAll();
  loginSection?.classList.remove('hidden');
  signOutBtn?.classList.add('hidden');
  userEmailEl.textContent = '';
  status(loginStatus, '');
}

function showSetup() {
  hideAll();
  setupSection?.classList.remove('hidden');
  signOutBtn?.classList.remove('hidden');
}

function showDenied() {
  hideAll();
  deniedSection?.classList.remove('hidden');
  signOutBtn?.classList.remove('hidden');
}

function showDashboard() {
  hideAll();
  dashboard?.classList.remove('hidden');
  signOutBtn?.classList.remove('hidden');
  bindData();
}

async function checkAdmin(user) {
  try {
    const adminSnap = await get(ref(db, `admins/${user.uid}`));
    const adminsSnap = await get(ref(db, 'admins'));
    if (adminSnap.val() === true) return showDashboard();
    const admins = adminsSnap.val() || {};
    if (Object.keys(admins).length === 0) return showSetup();
    showDenied();
  } catch (error) {
    console.error(error);
    showLogin();
    status(loginStatus, 'تعذر التحقق من صلاحيات المدير. تأكد من نشر قواعد Firebase ثم أعد المحاولة.', 'err');
  }
}

function bindData() {
  unsubscribers.forEach((fn) => fn());
  unsubscribers = [];
  unsubscribers.push(onValue(ref(db, 'agents'), (snap) => {
    agentsData = snap.val() || {};
    renderAgents();
    updateStats();
  }, (error) => { console.error(error); agentsTable.innerHTML = '<p class="dash-empty">تعذر تحميل المناديب.</p>'; }));
  unsubscribers.push(onValue(ref(db, 'agentInvites'), (snap) => {
    invitesData = snap.val() || {};
    renderInvites();
    updateStats();
  }, (error) => { console.error(error); invitesTable.innerHTML = '<p class="dash-empty">تعذر تحميل الدعوات.</p>'; }));
  unsubscribers.push(onValue(ref(db, 'orders'), (snap) => {
    ordersData = snap.val() || {};
    renderOrders();
    updateStats();
  }, (error) => { console.error(error); ordersTable.innerHTML = '<p class="dash-empty">تعذر تحميل الطلبات.</p>'; }));
}

function inviteLinkFor(id, email) {
  return `${window.location.origin}/dashboardorder/?invite=${encodeURIComponent(id)}&email=${encodeURIComponent(email || '')}`;
}

function renderAgents() {
  const rows = Object.entries(agentsData);
  if (!rows.length) { agentsTable.innerHTML = '<p class="dash-empty">لا يوجد مناديب بعد.</p>'; return; }
  agentsTable.innerHTML = `<table class="dash-table"><thead><tr><th>البريد</th><th>الحالة</th><th>تاريخ القبول</th><th>إجراء</th></tr></thead><tbody>
    ${rows.map(([uid, agent]) => `<tr>
      <td>${escapeHtml(agent.email || uid)}</td>
      <td><span class="dash-badge ${agent.active ? 'active' : 'inactive'}">${agent.active ? 'نشط' : 'موقوف'}</span></td>
      <td>${formatDate(agent.acceptedAt)}</td>
      <td>${agent.active ? `<button class="dash-btn danger small" type="button" data-agent-revoke="${escapeHtml(uid)}">إيقاف</button>` : '—'}</td>
    </tr>`).join('')}
  </tbody></table>`;
}

function renderInvites() {
  const rows = Object.entries(invitesData).sort((a, b) => Number(b[1].createdAt || 0) - Number(a[1].createdAt || 0));
  if (!rows.length) { invitesTable.innerHTML = '<p class="dash-empty">لا توجد دعوات بعد.</p>'; return; }
  invitesTable.innerHTML = `<table class="dash-table"><thead><tr><th>البريد</th><th>الحالة</th><th>التاريخ</th><th>الرابط / إجراء</th></tr></thead><tbody>
    ${rows.map(([id, invite]) => {
      const label = invite.status === 'accepted' ? 'مقبولة' : invite.status === 'revoked' ? 'ملغاة' : 'معلّقة';
      const cls = invite.status === 'accepted' ? 'delivered' : invite.status === 'revoked' ? 'cancelled' : 'pending';
      const link = inviteLinkFor(id, invite.email);
      return `<tr>
        <td>${escapeHtml(invite.email || '')}</td>
        <td><span class="dash-badge ${cls}">${label}</span></td>
        <td>${formatDate(invite.createdAt)}</td>
        <td><div class="dash-actions">
          <button class="dash-btn small" type="button" data-invite-copy="${escapeHtml(link)}">نسخ الرابط</button>
          ${invite.status === 'pending' ? `<button class="dash-btn danger small" type="button" data-invite-revoke="${escapeHtml(id)}">إلغاء</button>` : ''}
        </div></td>
      </tr>`;
    }).join('')}
  </tbody></table>`;
}

function renderOrders() {
  const rows = [];
  Object.entries(ordersData).forEach(([uid, userOrders]) => {
    Object.entries(userOrders || {}).forEach(([id, order]) => rows.push({ id, uid, ...order }));
  });
  rows.sort((a, b) => Number(b.createdAt || 0) - Number(a.createdAt || 0));
  if (!rows.length) { ordersTable.innerHTML = '<p class="dash-empty">لا توجد طلبات بعد.</p>'; return; }
  ordersTable.innerHTML = `<table class="dash-table"><thead><tr><th>الطلب</th><th>العميل</th><th>الحالة</th><th>الإجمالي</th><th>المندوب</th><th>التاريخ</th></tr></thead><tbody>
    ${rows.map((order) => `<tr>
      <td>#${escapeHtml(order.id)}</td>
      <td>${escapeHtml(order.name || '')}<br><small>${escapeHtml(order.phone || '')}</small></td>
      <td><span class="dash-badge ${escapeHtml(order.status || 'pending')}">${statusLabels[order.status] || order.status || 'تم الاستلام'}</span></td>
      <td>${formatQAR(order.total || 0)}</td>
      <td>${escapeHtml(order.agent?.email || '—')}</td>
      <td>${formatDate(order.createdAt)}</td>
    </tr>`).join('')}
  </tbody></table>`;
}

function updateStats() {
  $('statAgents').textContent = String(Object.keys(agentsData).length);
  $('statInvites').textContent = String(Object.values(invitesData).filter((i) => i.status === 'pending').length);
  const orders = Object.values(ordersData).flatMap((userOrders) => Object.values(userOrders || {}));
  $('statOrders').textContent = String(orders.length);
  $('statPending').textContent = String(orders.filter((o) => (o.status || 'pending') === 'pending' || o.status === 'new').length);
}

$('adminLoginForm')?.addEventListener('submit', async (event) => {
  event.preventDefault();
  status(loginStatus, '');
  const email = $('adminEmail').value.trim().toLowerCase();
  const password = $('adminPassword').value;
  if (!isEmail(email)) return status(loginStatus, 'صيغة البريد غير صحيحة.', 'err');
  if (password.length < 6) return status(loginStatus, 'كلمة المرور 6 أحرف على الأقل.', 'err');
  const button = event.target.querySelector('button[type="submit"]');
  setBusy(button, true, 'جارٍ الدخول...');
  try {
    await signInWithEmailAndPassword(auth, email, password);
  } catch (error) {
    status(loginStatus, errorMessage(error), 'err');
  } finally {
    setBusy(button, false);
  }
});

$('claimAdminBtn')?.addEventListener('click', async () => {
  if (!currentUser) return;
  status(setupStatus, '');
  try {
    await set(ref(db, `admins/${currentUser.uid}`), true);
    await checkAdmin(currentUser);
  } catch (error) {
    console.error(error);
    status(setupStatus, errorMessage(error), 'err');
  }
});

$('adminSignOut')?.addEventListener('click', async () => {
  await signOut(auth);
  showLogin();
});
$('deniedSignOut')?.addEventListener('click', async () => {
  await signOut(auth);
  showLogin();
});

$('inviteForm')?.addEventListener('submit', async (event) => {
  event.preventDefault();
  status(inviteStatus, '');
  inviteLinkBox?.classList.add('hidden');
  const email = $('inviteEmail').value.trim().toLowerCase();
  if (!isEmail(email)) return status(inviteStatus, 'صيغة البريد غير صحيحة.', 'err');
  if (!currentUser) return;
  const button = event.target.querySelector('button[type="submit"]');
  setBusy(button, true, 'جارٍ إنشاء الدعوة...');
  try {
    const inviteRef = push(ref(db, 'agentInvites'));
    const link = inviteLinkFor(inviteRef.key, email);
    await set(inviteRef, {
      email,
      status: 'pending',
      invitedBy: currentUser.email || '',
      invitedByUid: currentUser.uid,
      createdAt: serverTimestamp()
    });
    inviteLink.textContent = link;
    inviteLink.href = link;
    inviteLinkBox?.classList.remove('hidden');
    try {
      await sendSignInLinkToEmail(auth, email, { url: link, handleCodeInApp: true });
      status(inviteStatus, 'أرسلنا رابط الدعوة إلى بريد المندوب. عليه فتح الرابط والموافقة.', 'ok');
    } catch (mailError) {
      console.error(mailError);
      status(inviteStatus, `أُنشئت الدعوة، لكن تعذر إرسال البريد: ${errorMessage(mailError)} يمكنك نسخ الرابط وإرساله يدويًا.`, 'warn');
    }
    $('inviteEmail').value = '';
  } catch (error) {
    console.error(error);
    status(inviteStatus, errorMessage(error), 'err');
  } finally {
    setBusy(button, false);
  }
});

$('copyInviteLink')?.addEventListener('click', async () => {
  const link = inviteLink?.textContent || '';
  if (!link) return;
  try {
    await navigator.clipboard.writeText(link);
    status(inviteStatus, 'تم نسخ رابط الدعوة.', 'ok');
  } catch {
    window.prompt('انسخ الرابط:', link);
  }
});

agentsTable?.addEventListener('click', async (event) => {
  const button = event.target.closest('[data-agent-revoke]');
  if (!button) return;
  if (!confirm('إيقاف صلاحية هذا المندوب؟')) return;
  try {
    await update(ref(db, `agents/${button.dataset.agentRevoke}`), { active: false, revokedAt: serverTimestamp() });
  } catch (error) {
    alert(errorMessage(error));
  }
});

invitesTable?.addEventListener('click', async (event) => {
  const copyBtn = event.target.closest('[data-invite-copy]');
  if (copyBtn) {
    try {
      await navigator.clipboard.writeText(copyBtn.dataset.inviteCopy);
      alert('تم نسخ رابط الدعوة.');
    } catch {
      window.prompt('انسخ الرابط:', copyBtn.dataset.inviteCopy);
    }
    return;
  }
  const revokeBtn = event.target.closest('[data-invite-revoke]');
  if (revokeBtn) {
    if (!confirm('إلغاء هذه الدعوة؟')) return;
    try {
      await update(ref(db, `agentInvites/${revokeBtn.dataset.inviteRevoke}`), { status: 'revoked' });
    } catch (error) {
      alert(errorMessage(error));
    }
  }
});

$('passwordForm')?.addEventListener('submit', async (event) => {
  event.preventDefault();
  status(passwordStatus, '');
  const password = $('newPassword').value;
  const confirm = $('confirmPassword').value;
  if (password.length < 6) return status(passwordStatus, 'كلمة المرور 6 أحرف على الأقل.', 'err');
  if (password !== confirm) return status(passwordStatus, 'كلمتا المرور غير متطابقتين.', 'err');
  if (!currentUser) return;
  const button = event.target.querySelector('button[type="submit"]');
  setBusy(button, true, 'جارٍ التغيير...');
  try {
    await updatePassword(currentUser, password);
    status(passwordStatus, 'تم تغيير كلمة المرور.', 'ok');
    event.target.reset();
  } catch (error) {
    status(passwordStatus, errorMessage(error), 'err');
  } finally {
    setBusy(button, false);
  }
});

$('resetPasswordBtn')?.addEventListener('click', async () => {
  if (!currentUser?.email) return;
  try {
    await sendPasswordResetEmail(auth, currentUser.email);
    status(passwordStatus, 'أرسلنا رابط إعادة تعيين كلمة المرور إلى بريدك.', 'ok');
  } catch (error) {
    status(passwordStatus, errorMessage(error), 'err');
  }
});

onAuthStateChanged(auth, (user) => {
  currentUser = user;
  if (!user) { showLogin(); return; }
  userEmailEl.textContent = user.email || '';
  signOutBtn?.classList.remove('hidden');
  checkAdmin(user);
});
