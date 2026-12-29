import { db } from './firebase-init.js';
import { push, ref, serverTimestamp } from 'https://www.gstatic.com/firebasejs/10.12.2/firebase-database.js';
import { isEmail } from './business.js';
import { toast, setBusy } from './ui.js';

const form = document.getElementById('newsletterForm');
if (form) {
  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (form.website?.value) return;
    const email = form.email.value.trim().toLowerCase();
    const consent = form.consent.checked;
    const error = document.getElementById('newsletterError');
    const button = form.querySelector('button[type="submit"]');
    const showError = (msg) => { error.textContent = msg; error.classList.add('show'); };

    error.classList.remove('show');
    if (!isEmail(email)) return showError('صيغة البريد الإلكتروني غير صحيحة.');
    if (!consent) return showError('يرجى الموافقة على استلام النشرة وسياسة الخصوصية.');

    setBusy(button, true, 'جارٍ الاشتراك...');
    try {
      await push(ref(db, 'newsletter'), {
        email,
        consent: true,
        createdAt: serverTimestamp(),
        source: 'newsletter-page'
      });
      form.reset();
      toast('تم تسجيل بريدك في النشرة بنجاح. شكرًا لك!', 'ok');
    } catch (err) {
      console.error(err);
      if (err?.code === 'PERMISSION_DENIED') {
        showError('تعذر الاشتراك الآن. تأكد من نشر قواعد Firebase أو تواصل معنا.');
      } else {
        showError('تعذر الاشتراك الآن. حاول مرة أخرى أو تواصل معنا.');
      }
    } finally {
      setBusy(button, false);
    }
  });
}
