// بيانات النشاط التجاري — عدّل الهاتف والبريد قبل نشر الإعلانات.
export const BUSINESS = {
  nameAr: 'مياه الواحة',
  nameEn: 'MYAH AL WAHA',
  tagline: 'نضارة الطبيعة في كل قطرة',
  phone: '+974 4488 7666',
  phoneDisplay: '+974 4488 7666',
  whatsapp: '97444887666',
  email: 'info@myahalwaha.qa',
  addressAr: 'المنطقة الصناعية الجديدة، الدوحة، قطر',
  pobox: '90731',
  hoursAr: 'السبت – الخميس: 8:00 صباحًا – 8:00 مساءً · الجمعة: 2:00 مساءً – 8:00 مساءً',
  company: { lat: 25.1737721, lng: 51.4423235 },
  currency: 'ر.ق',
  returnDays: 7,
  deliveryFree: true,
  social: { instagram: '', snapchat: '', x: '' }
};

export const PAYMENT_METHODS = [
  { id: 'cod_cash', label: 'الدفع عند الاستلام — نقدًا', note: 'ادفع نقدًا عند استلام طلبك.' },
  { id: 'cod_pos', label: 'الدفع عند الاستلام — شبكة نقاط البيع', note: 'ادفع بالبطاقة عبر جهاز نقاط البيع عند الاستلام.' },
  { id: 'bank_transfer', label: 'تحويل بنكي', note: 'سنرسل لك تفاصيل التحويل بعد تأكيد الطلب.' }
];

export const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
export const isEmail = (email) => EMAIL_RE.test(String(email || '').trim());
export const formatQAR = (n) => `${Number(n || 0).toFixed(2)} ر.ق`;

export function normalizeQatarPhone(raw) {
  const digits = String(raw || '').replace(/[^\d]/g, '');
  let local = digits;
  if (local.startsWith('974')) local = local.slice(3);
  if (local.startsWith('00974')) local = local.slice(5);
  if (!/^[3567]\d{7}$/.test(local)) return null;
  return `+974${local}`;
}
