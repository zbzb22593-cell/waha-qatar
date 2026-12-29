import { BUSINESS } from './business.js';

function applyBusiness() {
  const fullAddress = `${BUSINESS.addressAr} (ص.ب: ${BUSINESS.pobox})`;
  document.querySelectorAll('[data-biz-phone]').forEach((el) => {
    if (el.tagName === 'A') el.href = `tel:${BUSINESS.phone.replace(/\s/g, '')}`;
    const span = el.querySelector('span');
    if (span) span.textContent = BUSINESS.phoneDisplay;
    else el.textContent = BUSINESS.phoneDisplay;
  });
  document.querySelectorAll('[data-biz-email]').forEach((el) => {
    if (el.tagName === 'A') el.href = `mailto:${BUSINESS.email}`;
    const span = el.querySelector('span');
    if (span) span.textContent = BUSINESS.email;
    else el.textContent = BUSINESS.email;
  });
  document.querySelectorAll('[data-biz-whatsapp]').forEach((el) => {
    if (el.tagName === 'A') {
      el.href = `https://wa.me/${BUSINESS.whatsapp}`;
      el.target = '_blank';
      el.rel = 'noopener';
      const span = el.querySelector('span');
      if (span) span.textContent = 'واتساب';
      else if (el.childElementCount === 0) el.textContent = 'واتساب';
    }
  });
  document.querySelectorAll('[data-biz-address]').forEach((el) => { el.textContent = fullAddress; });
  document.querySelectorAll('[data-biz-hours]').forEach((el) => { el.textContent = BUSINESS.hoursAr; });
  document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = String(new Date().getFullYear()); });
}

function initNav() {
  const toggle = document.getElementById('navToggle');
  const nav = document.getElementById('mainNav');
  if (!toggle || !nav) return;
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
  });
  nav.querySelectorAll('a').forEach((link) => link.addEventListener('click', () => {
    nav.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
  }));
}

document.addEventListener('DOMContentLoaded', () => {
  applyBusiness();
  initNav();
});
