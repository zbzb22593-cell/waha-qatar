import { auth } from './firebase-init.js';
import {
  GoogleAuthProvider, createUserWithEmailAndPassword, getRedirectResult, isSignInWithEmailLink,
  onAuthStateChanged, sendEmailVerification, sendPasswordResetEmail, sendSignInLinkToEmail,
  signInWithEmailAndPassword, signInWithEmailLink, signInWithPopup, signInWithRedirect,
  signOut, updateProfile
} from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js';
import { isEmail } from './business.js';
import { setBusy } from './ui.js';

const EMAIL_KEY = 'myah_email_for_signin';
const statusEl = document.getElementById('authStatus');
const googleBtn = document.getElementById('googleBtn');
const passwordForm = document.getElementById('passwordForm');
const loginEmail = document.getElementById('loginEmail');
const authPassword = document.getElementById('authPassword');
const nameField = document.getElementById('nameField');
const authName = document.getElementById('authName');
const passwordError = document.getElementById('passwordError');
const loginBtn = document.getElementById('loginBtn');
const signupBtn = document.getElementById('signupBtn');
const resetBtn = document.getElementById('resetBtn');
const emailForm = document.getElementById('emailForm');
const emailInput = document.getElementById('emailInput');
const emailError = document.getElementById('emailError');
const emailLinkBox = document.getElementById('emailLinkBox');
const linkEmailForm = document.getElementById('linkEmailForm');
const linkEmail = document.getElementById('linkEmail');
const linkEmailError = document.getElementById('linkEmailError');
const verifyBox = document.getElementById('verifyBox');
const resendVerifyBtn = document.getElementById('resendVerifyBtn');
const accountBox = document.getElementById('authAccount');
const accountEmail = document.getElementById('authEmail');
const continueBtn = document.getElementById('continueBtn');
const signOutBtn = document.getElementById('signOutBtn');

let signupMode = false;

function params() { return new URLSearchParams(window.location.search); }

function redirectTarget() {
  const p = params();
  if (p.get('redirect') === 'checkout') return '/pages/checkout.html';
  if (p.get('redirect') === 'account') return '/pages/account.html';
  if (p.get('redirect') === 'order') {
    const id = p.get('id');
    return id ? `/pages/order-success.html?id=${encodeURIComponent(id)}` : '/';
  }
  return '';
}

function showStatus(message, type = '') {
  if (!statusEl) return;
  statusEl.textContent = message;
  statusEl.className = `auth-status ${type}`.trim();
  statusEl.hidden = !message;
}

function errorMessage(error) {
  const code = error?.code || '';
  const map = {
    'auth/invalid-email': 'صيغة البريد غير صحيحة.',
    'auth/missing-email': 'يرجى كتابة البريد الإلكتروني.',
    'auth/operation-not-allowed': 'طريقة تسجيل الدخول غير مفعّلة في Firebase. فعّل Google والبريد/كلمة المرور ورابط البريد من لوحة Firebase.',
    'auth/unauthorized-domain': 'هذا النطاق غير مصرّح به في Firebase. أضف النطاق في Authentication ← Settings ← Authorized domains.',
    'auth/unauthorized-continue-uri': 'رابط العودة غير مصرّح به في Firebase. أضف نطاق الموقع في Authentication ← Settings ← Authorized domains.',
    'auth/invalid-api-key': 'مفتاح Firebase API غير صالح. استبدله من إعدادات المشروع.',
    'auth/api-key-not-valid': 'مفتاح Firebase API غير صالح. استبدله من إعدادات المشروع.',
    'auth/configuration-not-found': 'إعدادات Firebase غير مكتملة. تحقق من js/firebase-config.js.',
    'auth/popup-blocked': 'المتصفح منع نافذة Google. اسمح بالنوافذ المنبثقة ثم حاول مرة أخرى.',
    'auth/popup-closed-by-user': 'تم إغلاق نافذة Google قبل إكمال تسجيل الدخول.',
    'auth/invalid-action-code': 'رابط التأكيد غير صالح أو تم استخدامه. اطلب رابطًا جديدًا.',
    'auth/expired-action-code': 'انتهت صلاحية رابط التأكيد. اطلب رابطًا جديدًا.',
    'auth/email-already-in-use': 'هذا البريد مسجّل بالفعل. سجّل الدخول بكلمة المرور أو استخدم «نسيت كلمة المرور».',
    'auth/weak-password': 'كلمة المرور ضعيفة. استخدم 6 أحرف على الأقل.',
    'auth/wrong-password': 'كلمة المرور غير صحيحة.',
    'auth/user-not-found': 'لا يوجد حساب بهذا البريد. أنشئ حسابًا جديدًا أو استخدم رابط البريد.',
    'auth/invalid-credential': 'البريد أو كلمة المرور غير صحيحة.',
    'auth/requires-recent-login': 'لأمان الحساب، سجّل الخروج ثم الدخول مجددًا وأعد المحاولة.',
    'auth/network-request-failed': 'تعذر الاتصال بالشبكة. تحقق من الإنترنت وحاول مرة أخرى.',
    'auth/too-many-requests': 'محاولات كثيرة. انتظر قليلًا ثم حاول مرة أخرى.'
  };
  return map[code] || 'تعذر إكمال العملية. حاول مرة أخرى.';
}

function needsVerification(user) {
  return Boolean(user?.providerData?.some((p) => p.providerId === 'password')) && !user.emailVerified;
}

function showLoggedOut() {
  googleBtn?.classList.remove('hidden');
  passwordForm?.classList.remove('hidden');
  emailForm?.classList.remove('hidden');
  emailLinkBox?.classList.add('hidden');
  verifyBox?.classList.add('hidden');
  accountBox?.classList.add('hidden');
}

function showVerify() {
  googleBtn?.classList.add('hidden');
  passwordForm?.classList.add('hidden');
  emailForm?.classList.add('hidden');
  emailLinkBox?.classList.add('hidden');
  accountBox?.classList.add('hidden');
  verifyBox?.classList.remove('hidden');
}

function showAccount(user) {
  googleBtn?.classList.add('hidden');
  passwordForm?.classList.add('hidden');
  emailForm?.classList.add('hidden');
  emailLinkBox?.classList.add('hidden');
  verifyBox?.classList.add('hidden');
  accountBox?.classList.remove('hidden');
  if (accountEmail) accountEmail.textContent = user.email;
  const target = redirectTarget();
  if (continueBtn) {
    continueBtn.onclick = () => { window.location.href = target || '/pages/account.html'; };
  }
  if (signOutBtn) {
    signOutBtn.onclick = async () => {
      await signOut(auth);
      showStatus('تم تسجيل الخروج.', 'ok');
      showLoggedOut();
      window.location.reload();
    };
  }
  if (target) setTimeout(() => window.location.replace(target), 700);
}

function handleUser(user) {
  if (!user) return showLoggedOut();
  if (needsVerification(user)) {
    showStatus('تم إنشاء الحساب. افتح بريدك واضغط رابط التأكيد لتفعيل الحساب.', 'warn');
    showVerify();
    return;
  }
  showStatus('');
  showAccount(user);
}

async function completeEmailLink(email) {
  if (!isEmail(email)) throw new Error('EMAIL_INVALID');
  await signInWithEmailLink(auth, email.trim().toLowerCase(), window.location.href);
  localStorage.removeItem(EMAIL_KEY);
  const target = redirectTarget();
  const p = params();
  const clean = `/pages/auth.html${target ? `?redirect=${p.get('redirect')}${p.get('id') ? `&id=${encodeURIComponent(p.get('id'))}` : ''}` : ''}`;
  window.history.replaceState(null, '', clean);
}

googleBtn?.addEventListener('click', async () => {
  showStatus('');
  const provider = new GoogleAuthProvider();
  provider.setCustomParameters({ prompt: 'select_account' });
  try {
    await signInWithPopup(auth, provider);
  } catch (error) {
    if (['auth/popup-blocked', 'auth/operation-not-supported-in-this-environment'].includes(error?.code)) {
      try { await signInWithRedirect(auth, provider); return; } catch (redirectError) { return showStatus(errorMessage(redirectError), 'err'); }
    }
    showStatus(errorMessage(error), 'err');
  }
});

passwordForm?.addEventListener('submit', async (event) => {
  event.preventDefault();
  passwordError?.classList.remove('show');
  const email = loginEmail.value.trim().toLowerCase();
  const password = authPassword.value;
  if (!isEmail(email)) {
    if (passwordError) { passwordError.textContent = 'صيغة البريد غير صحيحة.'; passwordError.classList.add('show'); }
    return;
  }
  if (password.length < 6) {
    if (passwordError) { passwordError.textContent = 'كلمة المرور 6 أحرف على الأقل.'; passwordError.classList.add('show'); }
    return;
  }
  setBusy(loginBtn, true, 'جارٍ الدخول...');
  try {
    await signInWithEmailAndPassword(auth, email, password);
    showStatus('');
  } catch (error) {
    showStatus(errorMessage(error), 'err');
  } finally {
    setBusy(loginBtn, false);
  }
});

signupBtn?.addEventListener('click', async () => {
  passwordError?.classList.remove('show');
  if (!signupMode) {
    signupMode = true;
    nameField?.classList.remove('hidden');
    signupBtn.textContent = 'تأكيد إنشاء الحساب';
    authName?.focus();
    return;
  }
  const email = loginEmail.value.trim().toLowerCase();
  const password = authPassword.value;
  const name = authName.value.trim();
  if (name.length < 2) {
    if (passwordError) { passwordError.textContent = 'يرجى كتابة الاسم.'; passwordError.classList.add('show'); }
    return;
  }
  if (!isEmail(email)) {
    if (passwordError) { passwordError.textContent = 'صيغة البريد غير صحيحة.'; passwordError.classList.add('show'); }
    return;
  }
  if (password.length < 6) {
    if (passwordError) { passwordError.textContent = 'كلمة المرور 6 أحرف على الأقل.'; passwordError.classList.add('show'); }
    return;
  }
  setBusy(signupBtn, true, 'جارٍ إنشاء الحساب...');
  try {
    const credential = await createUserWithEmailAndPassword(auth, email, password);
    await updateProfile(credential.user, { displayName: name });
    await sendEmailVerification(credential.user);
    showStatus('أنشأنا الحساب وأرسلنا رابط تأكيد إلى بريدك. افتح الرابط لتفعيل الحساب.', 'ok');
    signupMode = false;
    nameField?.classList.add('hidden');
    signupBtn.textContent = 'إنشاء حساب جديد';
    handleUser(credential.user);
  } catch (error) {
    showStatus(errorMessage(error), 'err');
  } finally {
    setBusy(signupBtn, false);
  }
});

resetBtn?.addEventListener('click', async () => {
  passwordError?.classList.remove('show');
  const email = loginEmail.value.trim().toLowerCase();
  if (!isEmail(email)) {
    if (passwordError) { passwordError.textContent = 'اكتب البريد الإلكتروني أولًا.'; passwordError.classList.add('show'); }
    return;
  }
  try {
    await sendPasswordResetEmail(auth, email);
    showStatus('أرسلنا رابط إعادة تعيين كلمة المرور إلى بريدك.', 'ok');
  } catch (error) {
    showStatus(errorMessage(error), 'err');
  }
});

resendVerifyBtn?.addEventListener('click', async () => {
  if (!auth.currentUser) return;
  try {
    await sendEmailVerification(auth.currentUser);
    showStatus('أعدنا إرسال رابط التأكيد إلى بريدك.', 'ok');
  } catch (error) {
    showStatus(errorMessage(error), 'err');
  }
});

emailForm?.addEventListener('submit', async (event) => {
  event.preventDefault();
  emailError?.classList.remove('show');
  const email = emailInput.value.trim().toLowerCase();
  if (!isEmail(email)) {
    if (emailError) { emailError.textContent = 'صيغة البريد غير صحيحة.'; emailError.classList.add('show'); }
    emailInput.classList.add('invalid');
    return;
  }
  emailInput.classList.remove('invalid');
  const button = emailForm.querySelector('button[type="submit"]');
  setBusy(button, true, 'جارٍ الإرسال...');
  try {
    await sendSignInLinkToEmail(auth, email, {
      url: `${window.location.origin}/pages/auth.html${window.location.search}`,
      handleCodeInApp: true
    });
    localStorage.setItem(EMAIL_KEY, email);
    showStatus('أرسلنا رابط دخول إلى بريدك. افتح الرسالة واضغط الرابط لإكمال الدخول.', 'ok');
    emailForm.reset();
  } catch (error) {
    console.warn('auth email link error', error?.code, error?.message);
    showStatus(errorMessage(error), 'err');
  } finally {
    setBusy(button, false);
  }
});

linkEmailForm?.addEventListener('submit', async (event) => {
  event.preventDefault();
  linkEmailError?.classList.remove('show');
  const email = linkEmail.value.trim().toLowerCase();
  if (!isEmail(email)) {
    if (linkEmailError) { linkEmailError.textContent = 'صيغة البريد غير صحيحة.'; linkEmailError.classList.add('show'); }
    return;
  }
  try {
    await completeEmailLink(email);
  } catch (error) {
    if (error?.message === 'EMAIL_INVALID') {
      if (linkEmailError) { linkEmailError.textContent = 'صيغة البريد غير صحيحة.'; linkEmailError.classList.add('show'); }
    } else {
      showStatus(errorMessage(error), 'err');
    }
  }
});

(async function init() {
  try {
    const result = await getRedirectResult(auth);
    if (result?.user) handleUser(result.user);
  } catch (error) {
    showStatus(errorMessage(error), 'err');
  }

  if (isSignInWithEmailLink(auth, window.location.href)) {
    const stored = localStorage.getItem(EMAIL_KEY);
    if (!stored) {
      emailLinkBox?.classList.remove('hidden');
      googleBtn?.classList.add('hidden');
      passwordForm?.classList.add('hidden');
      emailForm?.classList.add('hidden');
      linkEmail?.focus();
    } else {
      try { await completeEmailLink(stored); }
      catch (error) { showStatus(errorMessage(error), 'err'); }
    }
  }

  onAuthStateChanged(auth, handleUser);
})();
