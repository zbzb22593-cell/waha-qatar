const KEY = 'myah_consent_v1';
let banner;
let analyticsLoaded = false;

function buildBanner() {
  if (banner) return banner;
  banner = document.createElement('div');
  banner.className = 'cookie-banner';
  banner.setAttribute('role', 'dialog');
  banner.setAttribute('aria-label', 'إعدادات ملفات تعريف الارتباط');
  banner.innerHTML = `
    <p><strong>ملفات تعريف الارتباط:</strong> نستخدم ملفات أساسية لتشغيل السلة وتسجيل الدخول، وملفات تحليلية اختيارية لتحسين الموقع. يمكنك قبول التحليلات أو رفضها. <a href="/pages/privacy.html">سياسة الخصوصية</a></p>
    <div class="cookie-actions">
      <button class="btn btn-outline" type="button" data-consent-decline>رفض التحليلات</button>
      <button class="btn btn-primary" type="button" data-consent-accept>قبول التحليلات</button>
    </div>`;
  banner.addEventListener('click', (event) => {
    if (event.target.closest('[data-consent-accept]')) {
      localStorage.setItem(KEY, 'accepted');
      hideBanner();
      loadAnalytics();
    }
    if (event.target.closest('[data-consent-decline]')) {
      localStorage.setItem(KEY, 'declined');
      hideBanner();
    }
  });
  document.body.appendChild(banner);
  return banner;
}

function showBanner() { buildBanner().classList.add('show'); }
function hideBanner() { banner?.classList.remove('show'); }

async function loadAnalytics() {
  if (analyticsLoaded) return;
  analyticsLoaded = true;
  try {
    const [{ app }, analytics] = await Promise.all([
      import('./firebase-init.js'),
      import('https://www.gstatic.com/firebasejs/10.12.2/firebase-analytics.js')
    ]);
    if (await analytics.isSupported()) analytics.getAnalytics(app);
  } catch (error) {
    console.warn('Analytics not loaded', error);
  }
}

document.addEventListener('click', (event) => {
  if (event.target.closest('[data-consent-open]')) {
    event.preventDefault();
    showBanner();
  }
});

function scheduleBanner() {
  const choice = localStorage.getItem(KEY);
  if (choice === 'accepted') loadAnalytics();
  else if (choice !== 'declined') setTimeout(showBanner, 700);
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', scheduleBanner);
else scheduleBanner();
