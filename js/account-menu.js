import { auth } from './firebase-init.js';
import { onAuthStateChanged, signOut } from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js';

const PERSON_ICON = '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="8" r="3.2"/><path d="M5 20a7 7 0 0 1 14 0"/></svg>';

function buildMenu() {
  const actions = document.querySelector('.header-actions');
  if (!actions || document.getElementById('accountMenu')) return;
  const wrap = document.createElement('div');
  wrap.className = 'account-menu';
  wrap.id = 'accountMenu';
  wrap.innerHTML = `
    <button class="account-btn" id="accountMenuBtn" type="button" aria-expanded="false" aria-controls="accountDropdown" aria-label="القائمة وحسابي">
      ${PERSON_ICON}
      <span class="account-btn-label">حسابي</span>
    </button>
    <div class="account-dropdown hidden" id="accountDropdown">
      <div class="account-dropdown-head">
        <strong id="accountMenuName">حسابي</strong>
        <small id="accountMenuEmail">زائر</small>
      </div>
      <a href="/index.html">الرئيسية</a>
      <a href="/index.html#products">المنتجات</a>
      <a href="/pages/account.html">حسابي</a>
      <a href="/pages/account.html#orders">طلباتي</a>
      <a href="/pages/auth.html" id="accountLoginLink">تسجيل الدخول</a>
      <button type="button" id="accountLogoutBtn" class="hidden">تسجيل الخروج</button>
    </div>`;
  actions.prepend(wrap);

  const btn = wrap.querySelector('#accountMenuBtn');
  const dropdown = wrap.querySelector('#accountDropdown');
  const close = () => {
    dropdown.classList.add('hidden');
    btn.setAttribute('aria-expanded', 'false');
  };
  btn.addEventListener('click', (event) => {
    event.stopPropagation();
    const open = dropdown.classList.toggle('hidden');
    btn.setAttribute('aria-expanded', String(!open));
  });
  document.addEventListener('click', (event) => {
    if (!wrap.contains(event.target)) close();
  });
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') close();
  });
  dropdown.querySelectorAll('a').forEach((link) => link.addEventListener('click', close));
  wrap.querySelector('#accountLogoutBtn').addEventListener('click', async () => {
    await signOut(auth);
    close();
    window.location.href = '/index.html';
  });

  onAuthStateChanged(auth, (user) => {
    const nameEl = wrap.querySelector('#accountMenuName');
    const emailEl = wrap.querySelector('#accountMenuEmail');
    const loginLink = wrap.querySelector('#accountLoginLink');
    const logoutBtn = wrap.querySelector('#accountLogoutBtn');
    const label = wrap.querySelector('.account-btn-label');
    if (user) {
      const display = user.displayName || (user.email || '').split('@')[0] || 'حسابي';
      nameEl.textContent = display;
      emailEl.textContent = user.email || '';
      label.textContent = display;
      loginLink.classList.add('hidden');
      logoutBtn.classList.remove('hidden');
    } else {
      nameEl.textContent = 'حسابي';
      emailEl.textContent = 'زائر — سجّل الدخول لعرض طلباتك';
      label.textContent = 'حسابي';
      loginLink.classList.remove('hidden');
      logoutBtn.classList.add('hidden');
    }
  });
}

if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', buildMenu);
else buildMenu();
