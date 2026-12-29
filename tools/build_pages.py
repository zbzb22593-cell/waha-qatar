from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PRODUCTS = [
    {"id": "19l-returnable", "name": "عبوة 19 لتر قابلة للاستبدال", "size": "19 لتر (5 جالون)", "price": 12.0, "image": "/assets/products/bottle-19l-returnable.png", "desc": "عبوة كبيرة 19 لتر (5 جالون) قابلة للاستبدال، مناسبة للمنازل والمكاتب.", "badge": "قابلة للاستبدال"},
    {"id": "19l-nonreturnable", "name": "عبوة 19 لتر غير قابلة للاستبدال", "size": "19 لتر (5 جالون)", "price": 21.0, "image": "/assets/products/bottle-19l-nonreturnable.png", "desc": "عبوة كبيرة 19 لتر (5 جالون) غير قابلة للاستبدال، مناسبة للاستخدام مرة واحدة.", "badge": "غير قابلة للاستبدال"},
    {"id": "5l-carton", "name": "كرتون 4 × 5 لتر", "size": "4 قطع × 5 لتر", "price": 3.0, "image": "/assets/products/carton-5l-4pack.png", "desc": "كرتون يحتوي على 4 عبوات 5 لتر، مناسب للمنزل والضيافة.", "badge": "كرتون 4 قطع"},
    {"id": "1.5l", "name": "قارورة 1.5 لتر", "size": "1.5 لتر", "price": 1.3, "image": "/assets/products/bottle-1.5l.png", "desc": "قارورة عائلية عملية للاستخدام اليومي.", "badge": "حجم عائلي"},
    {"id": "2l", "name": "قارورة 2 لتر", "size": "2 لتر", "price": 1.5, "image": "/assets/products/bottle-2l.png", "desc": "حجم متوسط مناسب للعائلة والاجتماعات الصغيرة.", "badge": "حجم متوسط"},
    {"id": "500ml", "name": "قارورة 500 مل", "size": "500 مل", "price": 1.0, "image": "/assets/products/bottle-500ml.png", "desc": "حجم مناسب للعمل والتنقل.", "badge": "حجم يومي"},
    {"id": "330ml", "name": "قارورة 330 مل", "size": "330 مل", "price": 0.75, "image": "/assets/products/bottle-330ml.png", "desc": "حجم صغير مناسب للمكتب والضيافة.", "badge": "حجم مكتبي"},
    {"id": "200ml", "name": "قارورة 200 مل", "size": "200 مل", "price": 0.5, "image": "/assets/products/bottle-200ml.png", "desc": "حجم صغير للمناسبات والضيافة.", "badge": "حجم صغير"},
]

def head(title, desc, extra_head=""):
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="author" content="مياه الواحة">
  <meta name="robots" content="index,follow">
  <meta name="theme-color" content="#0E7C86">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
  <link rel="icon" type="image/png" sizes="192x192" href="/assets/favicon-192.png">
  <link rel="apple-touch-icon" href="/assets/favicon-180.png">
  <link rel="manifest" href="/manifest.json">
  <link rel="preload" href="/assets/fonts/Tajawal-Regular.ttf" as="font" type="font/ttf" crossorigin>
  <link rel="preload" href="/assets/fonts/Tajawal-Bold.ttf" as="font" type="font/ttf" crossorigin>
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="مياه الواحة">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="/assets/og-share.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:alt" content="مياه الواحة — مياه شرب معبأة وتوصيل داخل الدوحة">
  <meta property="og:locale" content="ar_QA">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="/assets/og-share.jpg">
  <meta name="twitter:image:alt" content="مياه الواحة — مياه شرب معبأة وتوصيل داخل الدوحة">
  <link rel="stylesheet" href="/css/style.css">
  {extra_head}
</head>
<body>
<a class="skip-link" href="#main">تجاوز إلى المحتوى</a>
<noscript><div class="container"><div class="form-note" style="margin-top:12px">لتجربة أفضل، فعّل JavaScript. يمكنك أيضًا الطلب عبر واتساب على <a href="https://wa.me/97444887666">+974 4488 7666</a>.</div></div></noscript>'''

def header(active=""):
    cur = lambda key: ' aria-current="page"' if active == key else ''
    return f'''
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="/index.html" aria-label="مياه الواحة — الصفحة الرئيسية">
      <img src="/assets/logo.png" alt="مياه الواحة" width="1200" height="360">
    </a>
    <nav class="nav" id="mainNav" aria-label="التنقل الرئيسي">
      <a href="/index.html"{cur('home')}>الرئيسية</a>
      <a href="/index.html#products"{cur('products')}>المنتجات</a>
      <a href="/pages/delivery.html"{cur('delivery')}>التوصيل</a>
      <a href="/pages/about.html"{cur('about')}>من نحن</a>
      <a href="/pages/faq.html"{cur('faq')}>الأسئلة الشائعة</a>
      <a href="/pages/contact.html"{cur('contact')}>اتصل بنا</a>
    </nav>
    <div class="header-actions">
      <a class="header-phone" href="https://wa.me/97444887666" data-biz-whatsapp>
        <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 2 .7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.8 2.1z"/></svg>
        <span>+974 4488 7666</span>
      </a>
      <button class="cart-btn" type="button" data-cart-open aria-label="فتح سلة المشتريات">
        <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M6 6h15l-1.5 9h-12z"/><path d="M6 6 5 3H2"/><circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/></svg>
        <span class="cart-label">السلة</span>
        <span class="cart-badge" data-cart-count>0</span>
      </button>
      <button class="nav-toggle" id="navToggle" type="button" aria-label="فتح القائمة" aria-expanded="false" aria-controls="mainNav">
        <svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16"/></svg>
      </button>
    </div>
  </div>
</header>'''

def footer():
    return '''
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="/assets/logo-white.png" alt="مياه الواحة" width="1200" height="360">
        <p>مياه شرب معبأة بعناية، توصيل داخل الدوحة، ودفع عند الاستلام. نلتزم بالوضوح في الأسعار وسهولة الطلب.</p>
        <div class="pay-badges"><span class="pay-badge">نقدًا</span><span class="pay-badge">نقاط البيع</span><span class="pay-badge">تحويل بنكي</span></div>
      </div>
      <div class="footer-col">
        <h4>روابط سريعة</h4>
        <a href="/index.html">الرئيسية</a>
        <a href="/index.html#products">المنتجات</a>
        <a href="/pages/about.html">من نحن</a>
        <a href="/pages/faq.html">الأسئلة الشائعة</a>
        <a href="/pages/contact.html">اتصل بنا</a>
      </div>
      <div class="footer-col">
        <h4>السياسات</h4>
        <a href="/pages/privacy.html">سياسة الخصوصية</a>
        <a href="/pages/terms.html">الشروط والأحكام</a>
        <a href="/pages/returns.html">الاسترجاع والاسترداد</a>
        <a href="/pages/delivery.html">سياسة التوصيل</a>
        <a href="/pages/newsletter.html">النشرة الإخبارية</a>
        <a href="#" data-consent-open>إعدادات الكوكيز</a>
      </div>
      <div class="footer-col footer-contact">
        <h4>تواصل معنا</h4>
        <p data-biz-address>المنطقة الصناعية الجديدة، الدوحة، قطر (ص.ب: 90731)</p>
        <a href="https://wa.me/97444887666" data-biz-whatsapp>واتساب</a>
        <a href="mailto:info@myahalwaha.qa" data-biz-email>info@myahalwaha.qa</a>
        <p data-biz-hours>السبت – الخميس: 8:00 صباحًا – 8:00 مساءً · الجمعة: 2:00 مساءً – 8:00 مساءً</p>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> مياه الواحة. جميع الحقوق محفوظة.</span>
      <span>صُنع بعناية في قطر · <a href="/pages/privacy.html">الخصوصية</a> · <a href="/pages/terms.html">الشروط</a></span>
    </div>
  </div>
</footer>'''

COMMON_SCRIPTS = '<script type="module" src="/js/site.js"></script><script type="module" src="/js/cart.js"></script><script type="module" src="/js/consent.js"></script><script type="module" src="/js/account-menu.js"></script>'

def page(title, desc, active, body, scripts="", extra_head="", jsonld=""):
    return head(title, desc, extra_head) + header(active) + '<main id="main">' + body + '</main>' + footer() + jsonld + COMMON_SCRIPTS + scripts + '</body></html>'

def product_card(p):
    return f'''
<article class="product-card">
  <div class="product-media">
    <span class="product-badge">{p['badge']}</span>
    <img src="{p['image']}" alt="{p['name']} — {p['size']}" loading="lazy" width="600" height="800">
  </div>
  <div class="product-body">
    <h3 class="product-name">{p['name']}</h3>
    <div class="product-size">{p['size']}</div>
    <p class="product-desc">{p['desc']}</p>
    <div class="product-foot">
      <div class="product-price">{p['price']:.2f} ر.ق<small>شامل التوصيل داخل الدوحة</small></div>
      <button class="add-btn" type="button" data-add="{p['id']}" aria-label="أضف {p['name']} إلى السلة">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>
        أضف إلى السلة
      </button>
    </div>
  </div>
</article>'''

TRUST = '''
<section class="trust" aria-label="مزايا الخدمة">
  <div class="container"><div class="trust-grid">
    <div class="trust-item"><span class="t-ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 7h11v8H3z"/><path d="M14 10h4l3 3v2h-7z"/><circle cx="7" cy="18" r="1.6"/><circle cx="18" cy="18" r="1.6"/></svg></span><span>توصيل داخل الدوحة<small>نحسب المسافة والوقت من عنوانك</small></span></div>
    <div class="trust-item"><span class="t-ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/></svg></span><span>دفع مرن<small>نقدًا أو نقاط بيع أو تحويل</small></span></div>
    <div class="trust-item"><span class="t-ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v5h5"/></svg></span><span>إرجاع خلال 7 أيام<small>بشروط واضحة ومعلنة</small></span></div>
    <div class="trust-item"><span class="t-ico"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 13a8 8 0 0 1 16 0"/><path d="M4 13v4a2 2 0 0 0 2 2h2v-6H4z"/><path d="M20 13v4a2 2 0 0 1-2 2h-2v-6h4z"/></svg></span><span>دعم مباشر<small>هاتف وواتساب</small></span></div>
  </div></div>
</section>'''

HOME = f'''
<section class="hero">
  <div class="container hero-grid">
    <div class="hero-copy">
      <span class="eyebrow">مياه شرب معبأة في قطر</span>
      <h1 class="hero-title">مياه الواحة<br><span>نضارة الطبيعة في كل قطرة</span></h1>
      <p class="hero-sub">اختر عبواتك، أدخل عنوانك، ونحن نحسب المسافة والوقت من مستودعنا إلى باب منزلك. الدفع عند الاستلام.</p>
      <div class="hero-actions"><a class="btn btn-primary" href="#products">تسوق الآن</a><a class="btn btn-outline" href="/pages/delivery.html">كيف نوصّل؟</a></div>
      <div class="hero-points">
        <span><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m5 12 4 4L19 6"/></svg> توصيل داخل الدوحة</span>
        <span><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m5 12 4 4L19 6"/></svg> دفع عند الاستلام</span>
        <span><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="m5 12 4 4L19 6"/></svg> إرجاع خلال 7 أيام</span>
      </div>
    </div>
    <div class="hero-visual" aria-hidden="true">
      <div class="hero-blob"></div>
      <img class="hero-bottle-main" src="/assets/products/bottle-19l-returnable.png" alt="" width="600" height="800">
      <img class="hero-bottle-small" src="/assets/products/bottle-1.5l.png" alt="" width="600" height="800">
    </div>
  </div>
</section>
{TRUST}
<section class="section products" id="products">
  <div class="container">
    <div class="section-head"><span class="eyebrow">منتجاتنا</span><h2>اختر الحجم المناسب ليومك</h2><p>عبوات مختلفة للمنزل والمكتب والضيافة. الأسعار بالريال القطري، والتوصيل مجاني داخل الدوحة.</p></div>
    <div class="product-grid" id="productGrid">{''.join(product_card(p) for p in PRODUCTS)}</div>
    <p class="muted center" style="font-size:.82rem;margin-top:18px">الصور لأغراض العرض، وقد يختلف شكل العبوة قليلًا. جميع الأسعار بالريال القطري.</p>
  </div>
</section>
<section class="section section-sm" style="background:#fff;border-block:1px solid var(--line)">
  <div class="container"><div class="section-head"><span class="eyebrow">كيف تطلب؟</span><h2>ثلاث خطوات فقط</h2></div>
    <div class="steps">
      <div class="step"><div class="step-num">1</div><h3>اختر منتجاتك</h3><p>أضف العبوات التي تحتاجها إلى السلة، وعدّل الكميات بسهولة.</p></div>
      <div class="step"><div class="step-num">2</div><h3>أدخل عنوانك</h3><p>سجّل بحسابك أو عبر Google، ثم أدخل الاسم والهاتف والعنوان وحدد موقعك على الخريطة.</p></div>
      <div class="step"><div class="step-num">3</div><h3>استلم طلبك</h3><p>نحسب المسافة والوقت، ونؤكد الموعد معك. الدفع عند الاستلام.</p></div>
    </div>
  </div>
</section>
<section class="section">
  <div class="container"><div class="section-head"><span class="eyebrow">لماذا مياه الواحة؟</span><h2>وضوح في كل خطوة</h2></div>
    <div class="feature-grid">
      <div class="feature"><div class="f-ico"><svg width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 3s6 6.4 6 11a6 6 0 0 1-12 0c0-4.6 6-11 6-11z"/></svg></div><h3>عبوات مغلقة</h3><p>عبوات مخصصة لمياه الشرب، تُغلق وتحفظ بعناية قبل التوصيل.</p></div>
      <div class="feature"><div class="f-ico"><svg width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 9h10M7 13h6"/></svg></div><h3>أسعار واضحة</h3><p>السعر الظاهر هو ما تدفعه. التوصيل مجاني داخل الدوحة، والدفع عند الاستلام.</p></div>
      <div class="feature"><div class="f-ico"><svg width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M12 21s7-4.5 7-11a7 7 0 1 0-14 0c0 6.5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/></svg></div><h3>توصيل محسوب</h3><p>نحسب المسافة والوقت من مستودعنا في المنطقة الصناعية إلى عنوانك.</p></div>
    </div>
  </div>
</section>
<section class="section section-sm"><div class="container"><div class="cta-band"><div><h2>موعد التوصيل يُحسب من عنوانك</h2><p>عند إتمام الطلب نحدد المسافة والوقت المتوقع. وإذا تجاوز الوقت يومًا واحدًا، يمكنك اختيار تاريخ ووقت الاستلام المناسبين.</p></div><a class="btn" href="/pages/delivery.html">تفاصيل التوصيل</a></div></div></section>
<section class="section section-sm"><div class="container"><div class="cta-band" style="background:linear-gradient(135deg,#0E7C86,#2FB7C4)"><div><h2>تابع أخبار مياه الواحة</h2><p>أحجام جديدة، تحديثات التوصيل، ومعلومات مفيدة عن حفظ العبوات. اشترك في النشرة الإخبارية.</p></div><a class="btn" href="/pages/newsletter.html">اشترك في النشرة</a></div></div></section>
<section class="section section-sm"><div class="container"><div class="contact-card"><h2>تواصل معنا</h2>
  <div class="contact-line"><strong>العنوان</strong><span data-biz-address>المنطقة الصناعية الجديدة، الدوحة، قطر (ص.ب: 90731)</span></div>
  <div class="contact-line"><strong>واتساب</strong><a href="https://wa.me/97444887666" data-biz-whatsapp>+974 4488 7666</a></div>
  <div class="contact-line"><strong>البريد</strong><a href="mailto:info@myahalwaha.qa" data-biz-email>info@myahalwaha.qa</a></div>
  <div class="contact-line"><strong>ساعات العمل</strong><span data-biz-hours>السبت – الخميس: 8:00 صباحًا – 8:00 مساءً · الجمعة: 2:00 مساءً – 8:00 مساءً</span></div>
</div></div></section>'''

HOME_JSONLD = '''
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Store","name":"مياه الواحة","description":"مياه شرب معبأة وتوصيل داخل الدوحة، قطر.","image":"/assets/og-share.jpg","telephone":"+974 4488 7666","email":"info@myahalwaha.qa","currenciesAccepted":"QAR","paymentAccepted":"Cash, POS, Bank Transfer","priceRange":"ر.ق","address":{"@type":"PostalAddress","streetAddress":"المنطقة الصناعية الجديدة","addressLocality":"الدوحة","addressCountry":"QA","postOfficeBoxNumber":"90731"},"areaServed":"Doha, Qatar","openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Saturday","Sunday","Monday","Tuesday","Wednesday","Thursday"],"opens":"08:00","closes":"20:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Friday","opens":"14:00","closes":"20:00"}]}
</script>'''

(ROOT / "index.html").write_text(page(
    "مياه الواحة | مياه شرب معبأة وتوصيل داخل الدوحة",
    "اطلب مياه الواحة: عبوات بأحجام مختلفة، توصيل داخل الدوحة، دفع عند الاستلام، وإرجاع خلال 7 أيام.",
    "home", HOME, '<script type="module" src="/js/main.js"></script>', jsonld=HOME_JSONLD), encoding="utf-8")
print("home written")

ABOUT = '''
<section class="page-hero"><div class="container"><span class="eyebrow">من نحن</span><h1>مياه الواحة</h1><p>علامة قطرية لتعبئة وتوصيل مياه الشرب، تعمل من المنطقة الصناعية الجديدة في الدوحة.</p></div></section>
<section class="section"><div class="container"><div class="prose">
  <h2>من نحن</h2>
  <p>مياه الواحة علامة قطرية متخصصة في تعبئة وتوصيل مياه الشرب. نعمل من مستودعنا في المنطقة الصناعية الجديدة بالدوحة، ونقدم عبوات بأحجام مختلفة تناسب المنزل والمكتب والضيافة.</p>
  <p>هدفنا أن تكون تجربة طلب المياه واضحة وسهلة: تعرف السعر قبل الطلب، وتحدد عنوانك، وتختار طريقة الدفع المناسبة، وتستلم طلبك في الموعد المتفق عليه.</p>
  <h2>رسالتنا</h2>
  <p>توفير مياه شرب معبأة بخدمة توصيل منظمة وشفافة داخل الدوحة، مع الالتزام باحترام وقت العميل وخصوصيته.</p>
  <h2>قيمنا</h2>
  <ul>
    <li><strong>الوضوح:</strong> الأسعار ورسوم التوصيل وسياسات الاسترجاع معلنة قبل إتمام الطلب.</li>
    <li><strong>الجودة:</strong> عبوات مخصصة لمياه الشرب، تُغلق وتحفظ بعناية قبل التوصيل.</li>
    <li><strong>سهولة الطلب:</strong> خطوات قليلة، ودفع عند الاستلام، وإمكانية اختيار موعد الاستلام عند الحاجة.</li>
    <li><strong>احترام الخصوصية:</strong> نجمع الحد الأدنى من البيانات اللازمة لتنفيذ الطلب، ونوضح ذلك في سياسة الخصوصية.</li>
  </ul>
  <h2>معلومات النشاط</h2>
  <div class="note">
    <p><strong>الاسم التجاري:</strong> مياه الواحة</p>
    <p><strong>العنوان:</strong> المنطقة الصناعية الجديدة، الدوحة، قطر (ص.ب: 90731)</p>
    <p><strong>واتساب:</strong> <a href="https://wa.me/97444887666" data-biz-whatsapp>+974 4488 7666</a></p>
    <p><strong>البريد:</strong> <a href="mailto:info@myahalwaha.qa" data-biz-email>info@myahalwaha.qa</a></p>
    <p><strong>ساعات العمل:</strong> <span data-biz-hours>السبت – الخميس: 8:00 صباحًا – 8:00 مساءً · الجمعة: 2:00 مساءً – 8:00 مساءً</span></p>
  </div>
  <h2>روابط مفيدة</h2>
  <p>تعرّف على <a href="/pages/delivery.html">سياسة التوصيل</a>، و<a href="/pages/returns.html">سياسة الاسترجاع والاسترداد</a>، و<a href="/pages/terms.html">الشروط والأحكام</a>.</p>
</div></div></section>'''

CONTACT = '''
<section class="page-hero"><div class="container"><span class="eyebrow">اتصل بنا</span><h1>كيف يمكننا مساعدتك؟</h1><p>فريق مياه الواحة جاهز للرد على استفساراتك عن الطلبات والتوصيل والاسترجاع.</p></div></section>
<section class="section"><div class="container"><div class="contact-grid">
  <div class="contact-card">
    <h2>بيانات التواصل</h2>
    <div class="contact-line"><strong>العنوان</strong><span data-biz-address>المنطقة الصناعية الجديدة، الدوحة، قطر (ص.ب: 90731)</span></div>
    <div class="contact-line"><strong>واتساب</strong><a href="https://wa.me/97444887666" data-biz-whatsapp>راسلنا على واتساب</a></div>
    <div class="contact-line"><strong>البريد</strong><a href="mailto:info@myahalwaha.qa" data-biz-email>info@myahalwaha.qa</a></div>
    <div class="contact-line"><strong>ساعات العمل</strong><span data-biz-hours>السبت – الخميس: 8:00 صباحًا – 8:00 مساءً · الجمعة: 2:00 مساءً – 8:00 مساءً</span></div>
    <div class="contact-line"><strong>الموقع</strong><a href="https://www.openstreetmap.org/?mlat=25.1737721&amp;mlon=51.4423235#map=14/25.1738/51.4423" target="_blank" rel="noopener">افتح الموقع على الخريطة</a></div>
  </div>
  <div class="contact-card">
    <h2>قبل أن تتواصل</h2>
    <p class="muted">للاستفسار عن طلب، جهّز رقم الطلب والبريد المستخدم في تسجيل الدخول. ستجد رقم الطلب في صفحة تأكيد الطلب.</p>
    <h3>موضوعات سريعة</h3>
    <ul>
      <li><a href="/pages/delivery.html">التوصيل والمواعيد</a></li>
      <li><a href="/pages/returns.html">الاسترجاع والاسترداد</a></li>
      <li><a href="/pages/faq.html">الأسئلة الشائعة</a></li>
      <li><a href="/pages/terms.html">الشروط والأحكام</a></li>
      <li><a href="/pages/privacy.html">سياسة الخصوصية</a></li>
    </ul>
    <p class="muted" style="font-size:.84rem">لا تشارك معلومات حساسة مثل بيانات البطاقة أو كلمات المرور في الملاحظات أو الرسائل.</p>
  </div>
</div></div></section>'''

FAQ = '''
<section class="page-hero"><div class="container"><span class="eyebrow">الأسئلة الشائعة</span><h1>إجابات سريعة</h1><p>كل ما تحتاج معرفته عن الطلب، التوصيل، الدفع، والاسترجاع.</p></div></section>
<section class="section"><div class="container"><div class="faq-list">
  <details class="faq-item"><summary>كيف أطلب من مياه الواحة؟</summary><div class="faq-body">أضف المنتجات إلى السلة من الصفحة الرئيسية، اضغط «متابعة الطلب»، سجّل بحسابك أو عبر Google، ثم أدخل الاسم والهاتف والعنوان وحدد موقعك على الخريطة. بعد التأكيد يظهر لك رقم الطلب والوقت المتوقع للتوصيل.</div></details>
  <details class="faq-item"><summary>كيف أسجّل الدخول؟</summary><div class="faq-body">يمكنك الدخول عبر Google، أو إنشاء حساب بالبريد الإلكتروني وكلمة مرور، أو طلب رابط دخول يُرسل إلى بريدك. اختر الطريقة الأنسب لك.</div></details>
  <details class="faq-item"><summary>هل أحتاج إلى كلمة مرور؟</summary><div class="faq-body">إذا استخدمت Google أو رابط البريد فلا تحتاج كلمة مرور. وإذا أنشأت حسابًا بالبريد يمكنك تعيين كلمة مرور وتغييرها لاحقًا.</div></details>
  <details class="faq-item"><summary>ما طرق الدفع المتاحة؟</summary><div class="faq-body">الدفع عند الاستلام: نقدًا أو عبر شبكة نقاط البيع. يمكنك أيضًا اختيار التحويل البنكي، وسنرسل لك التفاصيل بعد تأكيد الطلب.</div></details>
  <details class="faq-item"><summary>هل التوصيل مجاني؟</summary><div class="faq-body">التوصيل مجاني داخل الدوحة. للمناطق خارج النطاق المعتاد، تواصل معنا لتأكيد الإمكانية والتكلفة قبل الطلب.</div></details>
  <details class="faq-item"><summary>كيف تحسبون وقت التوصيل؟</summary><div class="faq-body">نحدد موقع مستودعنا في المنطقة الصناعية الجديدة وموقعك على الخريطة، ثم نحسب المسافة والوقت المتوقع. يظهر التقدير قبل تأكيد الطلب، وقد يتأثر بحركة المرور.</div></details>
  <details class="faq-item"><summary>ماذا لو تجاوز وقت التوصيل يومًا واحدًا؟</summary><div class="faq-body">إذا تجاوز الوقت المتوقع يومًا واحدًا، يظهر لك زر «تعديل تاريخ ووقت الاستلام» بعد تأكيد الطلب، ويمكنك اختيار تاريخ مستقبلي ووقت صباحي أو مسائي أو «أي وقت لا يهم».</div></details>
  <details class="faq-item"><summary>ما سياسة الاسترجاع؟</summary><div class="faq-body">يمكنك طلب الاسترجاع خلال 7 أيام من الاستلام وفق الشروط المنشورة في <a href="/pages/returns.html">سياسة الاسترجاع والاسترداد</a>. العبوات المفتوحة غير قابلة للإرجاع لأسباب صحية إلا إذا كانت معيبة.</div></details>
  <details class="faq-item"><summary>هل بياناتي محفوظة؟</summary><div class="faq-body">نستخدم Firebase من Google لتسجيل الدخول وقاعدة البيانات، ولا نبيع بياناتك. راجع <a href="/pages/privacy.html">سياسة الخصوصية</a> لمعرفة التفاصيل وحقوقك.</div></details>
  <details class="faq-item"><summary>كيف أتواصل معكم؟</summary><div class="faq-body">عبر واتساب أو البريد الإلكتروني الموجود في <a href="/pages/contact.html">صفحة الاتصال</a>.</div></details>
</div></div></section>'''

DELIVERY = '''
<section class="page-hero"><div class="container"><span class="eyebrow">سياسة التوصيل</span><h1>التوصيل والمواعيد</h1><p>كيف نحدد موعد التوصيل، وما الذي تحتاجه لاستلام طلبك بسلاسة.</p></div></section>
<section class="section"><div class="container"><div class="prose">
  <div class="toc"><a href="#areas">المناطق</a><a href="#times">المواعيد</a><a href="#fees">الرسوم</a><a href="#estimate">حساب الوقت</a><a href="#schedule">جدولة الاستلام</a><a href="#address">دقة العنوان</a><a href="#delays">التأخير</a><a href="#receive">الاستلام</a></div>
  <h2 id="areas">مناطق التوصيل</h2>
  <p>نوصل داخل الدوحة والمناطق المجاورة لها. إذا كان عنوانك خارج النطاق المعتاد، تواصل معنا قبل الطلب لتأكيد إمكانية التوصيل والتكلفة.</p>
  <h2 id="times">مواعيد العمل</h2>
  <p>ساعات العمل: <span data-biz-hours>السبت – الخميس: 8:00 صباحًا – 8:00 مساءً · الجمعة: 2:00 مساءً – 8:00 مساءً</span>.</p>
  <p>يتم تأكيد موعد التوصيل بعد الطلب. الوقت المتوقع يظهر لك عند إتمام الطلب بناءً على المسافة من مستودعنا إلى عنوانك.</p>
  <h2 id="fees">رسوم التوصيل</h2>
  <p>التوصيل مجاني داخل الدوحة. لا توجد رسوم مخفية، والسعر الظاهر للمنتج هو ما تدفعه. للمناطق خارج النطاق، قد تُطبق تكلفة يتم الاتفاق عليها قبل تأكيد الطلب.</p>
  <h2 id="estimate">كيف نحسب وقت التوصيل؟</h2>
  <ol>
    <li>نحدد موقع مستودعنا في المنطقة الصناعية الجديدة (ص.ب: 90731).</li>
    <li>نستخدم العنوان الذي تدخله أو الدبوس الذي تحدده على الخريطة.</li>
    <li>نحسب مسار الطريق والمسافة والوقت المتوقع، ونعرض التقدير قبل تأكيد الطلب.</li>
  </ol>
  <p>الوقت تقديري وقد يتأثر بحركة المرور أو الأحوال الجوية. سيتم التواصل معك إذا طرأ تغيير مؤثر على الموعد.</p>
  <h2 id="schedule">جدولة الاستلام</h2>
  <p>إذا تجاوز الوقت المتوقع يومًا واحدًا، يظهر بعد تأكيد الطلب زر «تعديل تاريخ ووقت الاستلام». يمكنك اختيار تاريخ مستقبلي خلال 14 يومًا، ووقت صباحي أو مسائي أو «أي وقت لا يهم».</p>
  <h2 id="address">دقة العنوان</h2>
  <p>يرجى كتابة عنوان واضح وتحديد موقعك على الخريطة بدقة، والتأكد من رقم الهاتف. العنوان غير الدقيق قد يؤدي إلى تأخير التوصيل أو تعذر الوصول إليك.</p>
  <h2 id="delays">التأخير</h2>
  <p>قد تتأثر المواعيد بحركة المرور أو الأحوال الجوية أو ظروف خارجة عن إرادتنا. في حال حدوث تأخير، سنحاول التواصل معك على رقم الهاتف المسجل.</p>
  <h2 id="receive">الاستلام</h2>
  <p>يرجى التأكد من وجود شخص بالغ في العنوان لاستلام الطلب. يمكنك إضافة ملاحظات للتوصيل عند إتمام الطلب، مثل علامة مميزة أو تعليمات الوصول.</p>
  <h2>الأسئلة</h2>
  <p>لأي استفسار عن التوصيل، راجع <a href="/pages/faq.html">الأسئلة الشائعة</a> أو <a href="/pages/contact.html">تواصل معنا</a>.</p>
</div></div></section>'''

(ROOT / "pages/about.html").write_text(page("من نحن | مياه الواحة", "تعرّف على مياه الواحة: علامة قطرية لتعبئة وتوصيل مياه الشرب من المنطقة الصناعية الجديدة في الدوحة.", "about", ABOUT), encoding="utf-8")
(ROOT / "pages/contact.html").write_text(page("اتصل بنا | مياه الواحة", "بيانات التواصل مع مياه الواحة: واتساب، البريد، العنوان، وساعات العمل.", "contact", CONTACT), encoding="utf-8")
(ROOT / "pages/faq.html").write_text(page("الأسئلة الشائعة | مياه الواحة", "إجابات عن الطلب، تسجيل الدخول، التوصيل، الدفع، والاسترجاع في مياه الواحة.", "faq", FAQ), encoding="utf-8")
(ROOT / "pages/delivery.html").write_text(page("سياسة التوصيل | مياه الواحة", "مناطق التوصيل، المواعيد، الرسوم، حساب وقت التوصيل، وجدولة الاستلام في مياه الواحة.", "delivery", DELIVERY), encoding="utf-8")
print("static pages 1 written")

PRIVACY = '''
<section class="page-hero"><div class="container"><span class="eyebrow">سياسة الخصوصية</span><h1>خصوصيتك تهمنا</h1><p>نوضح هنا ما نجمعه من بيانات، وكيف نستخدمه، وحقوقك.</p></div></section>
<section class="section"><div class="container"><div class="prose">
<div class="toc"><a href="#who">من نحن</a><a href="#data">البيانات</a><a href="#use">الاستخدام</a><a href="#share">المشاركة</a><a href="#cookies">الكوكيز</a><a href="#retention">الاحتفاظ</a><a href="#rights">حقوقك</a><a href="#contact">التواصل</a></div>
<p><strong>آخر تحديث:</strong> يناير 2026</p>
<h2 id="who">من نحن</h2>
<p>مياه الواحة علامة قطرية لتعبئة وتوصيل مياه الشرب، تعمل من المنطقة الصناعية الجديدة، الدوحة، قطر (ص.ب: 90731). نحن مسؤولون عن البيانات التي نجمعها عبر هذا الموقع.</p>
<h2 id="data">البيانات التي نجمعها</h2>
<ul>
<li><strong>بيانات الحساب:</strong> البريد الإلكتروني، الاسم، رقم الهاتف، عنوان التوصيل، وأي ملاحظات تضيفها.</li>
<li><strong>بيانات الطلب:</strong> المنتجات والكميات، الإجمالي، طريقة الدفع، موقع التوصيل التقريبي، المسافة والوقت المتوقع، وسجل الطلبات.</li>
<li><strong>بيانات تقنية:</strong> عنوان IP، نوع المتصفح والجهاز، الصفحات التي تزورها، وملفات تعريف الارتباط. نستخدم تحليلات Google/Firebase فقط بعد موافقتك.</li>
<li><strong>بيانات التواصل:</strong> الرسائل التي ترسلها إلينا عبر البريد أو واتساب أو الهاتف.</li>
</ul>
<p>لا نطلب بيانات بطاقة الدفع عبر الموقع. الدفع يتم عند الاستلام نقدًا أو عبر جهاز نقاط البيع، أو بالتحويل البنكي.</p>
<h2 id="use">كيف نستخدم البيانات</h2>
<ul><li>إنشاء حسابك وإدارته والتحقق من بريدك.</li><li>تنفيذ الطلب وحساب المسافة والوقت وتنسيق التوصيل.</li><li>التواصل معك بخصوص الطلب أو الاسترجاع أو الدعم.</li><li>تحسين الموقع والخدمة باستخدام إحصاءات مجمعة (بعد الموافقة).</li><li>حماية الموقع من الاحتيال وإساءة الاستخدام والامتثال للقانون.</li></ul>
<h2 id="share">مشاركة البيانات</h2>
<p>لا نبيع بياناتك الشخصية. قد نشاركها مع Google/Firebase (تسجيل الدخول وقاعدة البيانات والتحليلات بعد الموافقة)، وOpenStreetMap/Nominatim وOSRM (تحويل العنوان وحساب المسافة)، وفريق التوصيل (الاسم والهاتف والعنوان)، ومزود الدفع أو نقاط البيع، والجهات المختصة عند وجود التزام قانوني.</p>
<h2 id="cookies">ملفات تعريف الارتباط</h2>
<p>نستخدم ملفات أساسية لتشغيل السلة وتسجيل الدخول وحفظ موافقتك. نستخدم ملفات تحليلية اختيارية (Firebase Analytics) فقط بعد موافقتك. يمكنك رفض التحليلات أو تغيير اختيارك من رابط «إعدادات الكوكيز» أسفل الموقع.</p>
<h2 id="retention">مدة الاحتفاظ</h2>
<ul><li>بيانات الطلبات: حتى 24 شهرًا لأغراض المحاسبة والدعم.</li><li>بيانات الحساب: حتى تطلب حذفها، مع الاحتفاظ بما يلزم قانونًا.</li><li>بيانات التحليلات: وفق إعدادات Firebase، وقد تصل إلى 14 شهرًا.</li><li>بيانات النشرة: حتى إلغاء الاشتراك.</li></ul>
<h2 id="security">الأمان</h2>
<p>نستخدم HTTPS وقواعد وصول في Firebase، ونقصر الوصول إلى البيانات على من يحتاجها لتنفيذ الخدمة. لا يمكن ضمان أمان أي نظام بنسبة 100%، لكننا نتخذ إجراءات معقولة لحماية بياناتك.</p>
<h2 id="rights">حقوقك</h2>
<p>يمكنك طلب الوصول إلى بياناتك أو تصحيحها أو حذفها، أو سحب موافقتك على التحليلات أو النشرة، أو الاعتراض على معالجة معينة. راسلنا على <a href="mailto:info@myahalwaha.qa" data-biz-email>info@myahalwaha.qa</a> وسنرد خلال مدة معقولة. يمكنك أيضًا تقديم شكوى إلى الجهة المختصة في قطر.</p>
<h2 id="children">الأطفال</h2>
<p>الموقع مخصص لمن هم 18 عامًا أو أكثر. لا نجمع بيانات الأطفال عن قصد. إذا اعتقدت أن طفلًا أدخل بيانات، تواصل معنا لحذفها.</p>
<h2 id="transfers">النقل الدولي</h2>
<p>قد تعالج Google/Firebase البيانات خارج قطر. نعتمد على الضمانات التعاقدية والقانونية المتاحة لمزودي الخدمة لحماية البيانات.</p>
<h2 id="changes">التحديثات</h2>
<p>قد نحدّث هذه السياسة عند تغيير الخدمة أو المتطلبات القانونية. سننشر النسخة المحدثة على هذه الصفحة مع تاريخ التحديث.</p>
<h2 id="contact">التواصل</h2>
<p>لأي استفسار عن الخصوصية: <a href="mailto:info@myahalwaha.qa" data-biz-email>info@myahalwaha.qa</a> — <a href="https://wa.me/97444887666" data-biz-whatsapp>+974 4488 7666</a> — المنطقة الصناعية الجديدة، الدوحة، قطر (ص.ب: 90731).</p>
<div class="note">لا تضع معلومات حساسة (مثل بيانات البطاقة أو كلمات المرور أو المعلومات الصحية) في حقل الملاحظات.</div>
</div></div></section>'''

(ROOT / "pages/privacy.html").write_text(page("سياسة الخصوصية | مياه الواحة", "كيف تجمع مياه الواحة بياناتك وتستخدمها وتحميها، وحقوقك في الوصول والحذف وسحب الموافقة.", "", PRIVACY), encoding="utf-8")
print("privacy written")

TERMS = '''
<section class="page-hero"><div class="container"><span class="eyebrow">الشروط والأحكام</span><h1>شروط استخدام الموقع</h1><p>يرجى قراءة هذه الشروط قبل استخدام الموقع أو إتمام طلب.</p></div></section>
<section class="section"><div class="container"><div class="prose">
<div class="toc"><a href="#accept">القبول</a><a href="#eligibility">الأهلية</a><a href="#account">الحساب</a><a href="#products">المنتجات</a><a href="#orders">الطلبات</a><a href="#payment">الدفع</a><a href="#delivery">التوصيل</a><a href="#returns">الاسترجاع</a><a href="#ip">الملكية الفكرية</a><a href="#prohibited">الاستخدام المحظور</a><a href="#liability">المسؤولية</a><a href="#law">القانون</a><a href="#contact">التواصل</a></div>
<p><strong>آخر تحديث:</strong> يناير 2026</p>
<h2 id="accept">1. القبول</h2>
<p>باستخدامك موقع مياه الواحة أو إتمام طلب، فإنك توافق على هذه الشروط وعلى <a href="/pages/privacy.html">سياسة الخصوصية</a> و<a href="/pages/returns.html">سياسة الاسترجاع</a>. إذا لم توافق، يرجى عدم استخدام الموقع.</p>
<h2 id="eligibility">2. الأهلية</h2>
<p>يجب أن تكون 18 عامًا أو أكثر لإتمام طلب. يمكنك التسجيل عبر Google أو البريد الإلكتروني وكلمة المرور أو رابط بريدي. أنت مسؤول عن صحة البيانات التي تدخلها.</p>
<h2 id="account">3. الحساب</h2>
<p>نستخدم Google أو البريد الإلكتروني مع كلمة مرور أو رابط تأكيد. أنت مسؤول عن الحفاظ على أمان بريدك وحسابك. أنت مسؤول عن الحفاظ على أمان بريدك وعدم مشاركة حسابك. أبلغنا فورًا عن أي استخدام غير مصرح به.</p>
<h2 id="products">4. المنتجات والأسعار</h2>
<ul><li>نبيع عبوات مياه شرب بأحجام مختلفة. الصور لأغراض العرض وقد يختلف شكل العبوة قليلًا.</li><li>الأسعار بالريال القطري وتشمل ما هو معلن في صفحة المنتج. التوصيل مجاني داخل الدوحة ما لم يُذكر خلاف ذلك.</li><li>قد تتغير الأسعار أو تتوفر المنتجات قبل تأكيد الطلب. سيظهر السعر النهائي قبل التأكيد.</li></ul>
<h2 id="orders">5. الطلبات</h2>
<p>الطلب يصبح مؤكدًا بعد إتمام النموذج وحفظه بنجاح وظهور رقم الطلب. نحتفظ بحق رفض أو إلغاء أي طلب لأسباب مشروعة، مثل عدم توفر المنتج أو عنوان غير صحيح أو اشتباه في الاحتيال، مع إبلاغك.</p>
<h2 id="payment">6. الدفع</h2>
<p>الدفع عند الاستلام نقدًا أو عبر شبكة نقاط البيع، أو بالتحويل البنكي. لا نطلب بيانات بطاقة عبر الموقع. أي رسوم بنكية يفرضها مصرفك هي مسؤوليتك.</p>
<h2 id="delivery">7. التوصيل</h2>
<p>نوصل داخل الدوحة والمناطق المجاورة. الوقت المتوقع يُحسب من عنوانك وقد يتأثر بحركة المرور أو الأحوال الجوية. يرجى التأكد من دقة العنوان ورقم الهاتف. إذا تعذر الوصول، قد نتواصل معك لإعادة الجدولة.</p>
<h2 id="returns">8. الاسترجاع والاسترداد</h2>
<p>يمكن طلب الاسترجاع خلال 7 أيام من الاستلام وفق <a href="/pages/returns.html">سياسة الاسترجاع والاسترداد</a>. العبوات المفتوحة غير قابلة للإرجاع لأسباب صحية إلا إذا كانت معيبة.</p>
<h2 id="ip">9. الملكية الفكرية</h2>
<p>شعار مياه الواحة ونصوص الموقع وتصاميمه وصوره مملوكة لنا أو مرخصة لنا. لا يجوز نسخها أو استخدامها تجاريًا دون إذن كتابي.</p>
<h2 id="prohibited">10. الاستخدام المحظور</h2>
<ul><li>استخدام الموقع لأي غرض غير قانوني أو مخالف للآداب العامة.</li><li>محاولة الوصول غير المصرح به إلى الأنظمة أو بيانات المستخدمين.</li><li>إدخال بيانات كاذبة أو انتحال شخصية.</li><li>استخدام أدوات آلية لجمع البيانات أو إرباك الخدمة.</li></ul>
<h2 id="liability">11. المسؤولية</h2>
<p>نقدم الخدمة كما هي ضمن حدود القانون. لا نتحمل مسؤولية الأضرار غير المباشرة أو التبعية الناتجة عن استخدام الموقع، باستثناء ما لا يجوز استبعاده قانونًا. لا شيء في هذه الشروط يحد من حقوقك الإلزامية كمستهلك.</p>
<h2 id="law">12. القانون الواجب التطبيق</h2>
<p>تخضع هذه الشروط لقوانين دولة قطر، وتختص المحاكم القطرية بأي نزاع، مع مراعاة قواعد حماية المستهلك المعمول بها.</p>
<h2 id="changes">13. التغييرات</h2>
<p>قد نحدّث هذه الشروط من وقت لآخر. تسري النسخة المنشورة على هذه الصفحة من تاريخ تحديثها.</p>
<h2 id="contact">14. التواصل</h2>
<p>لأي استفسار: <a href="mailto:info@myahalwaha.qa" data-biz-email>info@myahalwaha.qa</a> — <a href="https://wa.me/97444887666" data-biz-whatsapp>+974 4488 7666</a> — المنطقة الصناعية الجديدة، الدوحة، قطر (ص.ب: 90731).</p>
</div></div></section>'''

(ROOT / "pages/terms.html").write_text(page("الشروط والأحكام | مياه الواحة", "شروط استخدام موقع مياه الواحة والطلب والدفع والتوصيل والاسترجاع والمسؤولية.", "", TERMS), encoding="utf-8")
print("terms written")

RETURNS = '''
<section class="page-hero"><div class="container"><span class="eyebrow">الاسترجاع والاسترداد</span><h1>إرجاع خلال 7 أيام</h1><p>نريد أن تكون راضيًا عن طلبك. إليك الشروط والخطوات بوضوح.</p></div></section>
<section class="section"><div class="container"><div class="prose">
<div class="toc"><a href="#window">المدة</a><a href="#conditions">الشروط</a><a href="#damaged">التالف أو الخطأ</a><a href="#not">غير القابل للإرجاع</a><a href="#how">كيف تطلب الإرجاع</a><a href="#refund">الاسترداد</a><a href="#contact">التواصل</a></div>
<h2 id="window">مدة الاسترجاع</h2>
<p>يمكنك طلب الاسترجاع خلال <strong>7 أيام</strong> من تاريخ استلام الطلب.</p>
<h2 id="conditions">شروط الاسترجاع</h2>
<ul><li>أن تكون العبوة مغلقة وغير مستخدمة وفي حالتها الأصلية.</li><li>إرفاق إثبات الشراء أو رقم الطلب.</li><li>أن يكون الطلب قد استُلم من موقعنا أو من فريق التوصيل.</li><li>لأسباب صحية، لا نقبل إرجاع العبوات المفتوحة إلا إذا كانت معيبة.</li></ul>
<h2 id="damaged">الطلب التالف أو الخاطئ</h2>
<p>إذا وصل الطلب تالفًا أو مختلفًا عن المطلوب، تواصل معنا خلال 48 ساعة من الاستلام مع صور توضح الحالة ورقم الطلب. سنرتب استبدالًا أو استردادًا حسب الحالة.</p>
<h2 id="not">حالات غير قابلة للإرجاع</h2>
<ul><li>العبوات المفتوحة أو المستخدمة، إلا إذا كانت معيبة.</li><li>المنتجات المجانية أو الترويجية (إن وجدت).</li><li>المنتجات التي تضررت بسبب سوء الاستخدام أو التخزين بعد الاستلام.</li></ul>
<h2 id="how">كيف تطلب الإرجاع</h2>
<ol><li>تواصل معنا عبر واتساب أو البريد، واذكر رقم الطلب وسبب الإرجاع.</li><li>أرفق صورًا للعبوة والملصق إن كان الطلب تالفًا أو خاطئًا.</li><li>سنراجع الطلب ونبلغك بالموافقة وطريقة إعادة المنتج خلال مدة معقولة.</li><li>بعد استلام المنتج وفحصه، نبدأ إجراء الاسترداد أو الاستبدال.</li></ol>
<h2 id="refund">طريقة ومدة الاسترداد</h2>
<table><thead><tr><th>الحالة</th><th>الإجراء</th></tr></thead><tbody>
<tr><td>عبوة مغلقة غير مستخدمة</td><td>استرجاع أو استبدال خلال 7 أيام</td></tr>
<tr><td>عبوة تالفة أو خطأ في الطلب</td><td>استبدال أو استرداد كامل</td></tr>
<tr><td>عبوة مفتوحة</td><td>غير قابلة للإرجاع إلا إذا كانت معيبة</td></tr>
</tbody></table>
<p>يتم الاسترداد بنفس طريقة الدفع الأصلية (نقدًا، نقاط بيع، أو تحويل بنكي). قد يستغرق ظهور المبلغ من 7 إلى 14 يوم عمل بعد الموافقة، حسب البنك أو مزود الدفع.</p>
<p>إذا كان سبب الإرجاع خطأً منا، لا تتحمل رسوم التوصيل. التوصيل مجاني أصلًا داخل الدوحة، ولا توجد رسوم مخفية.</p>
<h2 id="contact">التواصل</h2>
<p>لطلب إرجاع: <a href="mailto:info@myahalwaha.qa" data-biz-email>info@myahalwaha.qa</a> — <a href="https://wa.me/97444887666" data-biz-whatsapp>واتساب</a>.</p>
<div class="note">احتفظ بالعبوة والملصق حتى يتم مراجعة طلب الإرجاع.</div>
</div></div></section>'''

(ROOT / "pages/returns.html").write_text(page("الاسترجاع والاسترداد | مياه الواحة", "سياسة استرجاع مياه الواحة: 7 أيام، الشروط، الطلبات التالفة، وطريقة الاسترداد.", "", RETURNS), encoding="utf-8")
print("returns written")

NEWSLETTER = '''
<section class="page-hero"><div class="container"><span class="eyebrow">النشرة الإخبارية</span><h1>تابع أخبار مياه الواحة</h1><p>تحديثات المنتجات والتوصيل، ومعلومات مفيدة عن حفظ العبوات.</p></div></section>
<section class="section"><div class="container">
<div class="news-grid">
<article class="news-card"><div class="news-date">يناير 2026</div><h3>أحجام تناسب كل احتياج</h3><p>من عبوة 5 جالون للمنزل إلى 200 مل للضيافة، اختر الحجم الذي يناسب يومك.</p></article>
<article class="news-card"><div class="news-date">يناير 2026</div><h3>توصيل محسوب داخل الدوحة</h3><p>نحسب المسافة والوقت من مستودعنا إلى عنوانك، ونؤكد الموعد معك.</p></article>
<article class="news-card"><div class="news-date">يناير 2026</div><h3>دفع عند الاستلام</h3><p>نقدًا أو عبر شبكة نقاط البيع أو تحويل بنكي. اختر ما يناسبك.</p></article>
</div>
<form id="newsletterForm" class="newsletter-form" novalidate>
<h2>اشترك في النشرة</h2>
<p class="muted" style="font-size:.9rem">رسائل قليلة ومفيدة، ولا نشارك بريدك مع أي طرف للتسويق.</p>
<div class="form-row">
<div class="field" style="margin:0"><label for="newsletterEmail">البريد الإلكتروني</label><input class="input" id="newsletterEmail" name="email" type="email" inputmode="email" autocomplete="email" placeholder="name@email.com" required></div>
<button class="btn btn-primary" type="submit">اشترك</button>
</div>
<input type="text" name="website" class="hidden" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="checkbox" style="margin-top:12px"><input type="checkbox" name="consent" required> أوافق على استلام النشرة الإخبارية وعلى <a href="/pages/privacy.html">سياسة الخصوصية</a>.</label>
<p class="error-text" id="newsletterError"></p>
<p class="hint">نقبل البريد الإلكتروني فقط. يمكنك إلغاء الاشتراك بالتواصل معنا في أي وقت.</p>
</form>
</div></section>'''

(ROOT / "pages/newsletter.html").write_text(page("النشرة الإخبارية | مياه الواحة", "اشترك في نشرة مياه الواحة لمعرفة تحديثات المنتجات والتوصيل.", "", NEWSLETTER, '<script type="module" src="/js/newsletter.js"></script>'), encoding="utf-8")
print("newsletter written")

ACCOUNT = '''
<section class="page-hero"><div class="container"><span class="eyebrow">حسابي</span><h1>حسابي وطلباتي</h1><p>راجع بيانات حسابك، تابع حالة طلباتك، وألغِ الطلب قبل قبوله من المندوب.</p></div></section>
<section class="section"><div class="container">
  <div id="accountLoading" class="form-card center">جارٍ تحميل الحساب...</div>
  <div id="accountGuest" class="form-card center hidden">
    <h2>سجّل الدخول</h2>
    <p class="muted">سجّل الدخول لعرض حسابك وسجل طلباتك وحالاتها.</p>
    <a class="btn btn-primary" href="/pages/auth.html?redirect=account">تسجيل الدخول</a>
  </div>
  <div id="accountContent" class="hidden">
    <div class="account-head form-card">
      <div><h2 id="accountName">حسابي</h2><p class="muted" id="accountEmail"></p></div>
      <button class="btn btn-outline btn-sm" id="accountSignOut" type="button">تسجيل الخروج</button>
    </div>
    <div id="accountVerify" class="form-note hidden" style="margin-top:12px">
      <strong>بريدك غير مؤكد.</strong> افتح بريدك واضغط رابط التأكيد لتفعيل الحساب قبل إتمام الطلب.
      <button class="btn btn-outline btn-sm" id="resendVerify" type="button">إعادة إرسال رابط التأكيد</button>
    </div>
    <div class="section-head" id="orders"><span class="eyebrow">طلباتي</span><h2>سجل الطلبات</h2><p>تظهر حالة الطلب وسبب الرفض إن وجد.</p></div>
    <div id="ordersList" class="orders-list"></div>
    <p id="ordersEmpty" class="muted center hidden">لا توجد طلبات بعد. <a href="/index.html#products">اطلب الآن</a>.</p>
  </div>
</div></section>'''

(ROOT / "pages/account.html").write_text(page("حسابي وطلباتي | مياه الواحة", "حسابك في مياه الواحة: بياناتك وسجل طلباتك وحالة كل طلب.", "account", ACCOUNT, '<script type="module" src="/js/account.js"></script>'), encoding="utf-8")
print("account written")

AUTH = '''
<section class="auth-wrap">
  <div class="auth-card">
    <img class="auth-logo" src="/assets/logo.png" alt="مياه الواحة" width="1200" height="360">
    <h1>تسجيل الدخول</h1>
    <p class="auth-sub">سجّل عبر Google، أو بالبريد الإلكتروني وكلمة المرور، أو برابط بريدي.</p>
    <div id="authStatus" class="auth-status" hidden></div>
    <button class="google-btn" id="googleBtn" type="button">
      <svg width="19" height="19" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.3 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.9 1.2 8 3.1l5.7-5.7C34.1 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.3-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.9 1.2 8 3.1l5.7-5.7C34.1 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.3 0-9.7-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.3-2.2 4.2-4.1 5.6l6.2 5.2C36.9 39.2 44 34 44 24c0-1.3-.1-2.3-.4-3.5z"/></svg>
      المتابعة باستخدام Google
    </button>
    <div class="divider">أو بالبريد الإلكتروني</div>
    <form id="passwordForm" novalidate>
      <div class="field">
        <label for="loginEmail">البريد الإلكتروني</label>
        <input class="input" id="loginEmail" type="email" inputmode="email" autocomplete="email" placeholder="name@email.com" required>
      </div>
      <div class="field">
        <label for="authPassword">كلمة المرور</label>
        <input class="input" id="authPassword" type="password" autocomplete="current-password" placeholder="6 أحرف على الأقل" required>
      </div>
      <div class="field hidden" id="nameField">
        <label for="authName">الاسم (لإنشاء حساب جديد)</label>
        <input class="input" id="authName" type="text" autocomplete="name" placeholder="اسمك">
      </div>
      <p class="error-text" id="passwordError"></p>
      <button class="btn btn-primary btn-block" id="loginBtn" type="submit">تسجيل الدخول</button>
      <button class="btn btn-outline btn-block" id="signupBtn" type="button" style="margin-top:8px">إنشاء حساب جديد</button>
      <button class="auth-link" id="resetBtn" type="button">نسيت كلمة المرور؟</button>
    </form>
    <div class="divider">أو دخول برابط البريد</div>
    <form id="emailForm" novalidate>
      <div class="field">
        <label for="emailInput">البريد الإلكتروني</label>
        <input class="input" id="emailInput" type="email" inputmode="email" autocomplete="email" placeholder="name@email.com" required>
        <p class="error-text" id="emailError"></p>
      </div>
      <button class="btn btn-outline btn-block" type="submit">إرسال رابط الدخول</button>
    </form>
    <div class="gmail-note"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/></svg><span>سيصلك رابط آمن إلى بريدك؛ اضغطه لإكمال الدخول. إذا فتحت الرابط على جهاز آخر، أدخل نفس البريد.</span></div>
    <div id="emailLinkBox" class="hidden">
      <div class="auth-status">افتح الرابط من نفس الجهاز. إذا لم يعمل، أدخل البريد الذي أرسلنا إليه الرابط.</div>
      <form id="linkEmailForm" novalidate>
        <div class="field"><label for="linkEmail">البريد الإلكتروني</label><input class="input" id="linkEmail" type="email" placeholder="name@email.com" required><p class="error-text" id="linkEmailError"></p></div>
        <button class="btn btn-primary btn-block" type="submit">تأكيد الدخول</button>
      </form>
    </div>
    <div id="verifyBox" class="hidden">
      <div class="auth-status warn">تم إنشاء الحساب. افتح بريدك واضغط رابط التأكيد لتفعيل الحساب قبل إتمام الطلب.</div>
      <button class="btn btn-primary btn-block" id="resendVerifyBtn" type="button">إعادة إرسال رابط التأكيد</button>
    </div>
    <div id="authAccount" class="hidden">
      <div class="auth-status ok">تم تسجيل الدخول باسم <strong id="authEmail"></strong></div>
      <button class="btn btn-primary btn-block" id="continueBtn" type="button">متابعة</button>
      <a class="btn btn-outline btn-block" href="/pages/account.html" style="margin-top:8px">حسابي وطلباتي</a>
      <button class="btn btn-outline btn-block" id="signOutBtn" type="button" style="margin-top:8px">تسجيل الخروج</button>
    </div>
    <p class="hint center" style="margin-top:18px">بالمتابعة أنت توافق على <a href="/pages/terms.html">الشروط</a> و<a href="/pages/privacy.html">سياسة الخصوصية</a>.</p>
  </div>
</section>'''

(ROOT / "pages/auth.html").write_text(page("تسجيل الدخول | مياه الواحة", "سجّل أو أنشئ حسابًا في مياه الواحة عبر Google أو البريد الإلكتروني وكلمة المرور أو رابط بريدي.", "", AUTH, '<script type="module" src="/js/auth.js"></script>'), encoding="utf-8")
print("auth written")

CHECKOUT = '''
<section class="page-hero"><div class="container"><span class="eyebrow">إتمام الطلب</span><h1>تأكيد الطلب</h1><p>أدخل بيانات التوصيل، حدد موقعك، واختر طريقة الدفع. سنحسب المسافة والوقت قبل التأكيد.</p></div></section>
<section class="section"><div class="container"><div class="checkout-grid">
  <div class="form-card">
    <div class="form-note" style="margin-bottom:16px">مسجّل الدخول: <strong id="checkoutEmail"></strong></div>
    <form id="checkoutForm" novalidate>
      <div class="form-row">
        <div class="field"><label for="nameInput">الاسم <span class="req">*</span></label><input class="input" id="nameInput" name="name" autocomplete="name" required></div>
        <div class="field"><label for="phoneInput">رقم الهاتف <span class="req">*</span></label><input class="input" id="phoneInput" name="phone" type="tel" inputmode="tel" placeholder="33333333" autocomplete="tel" required><p class="hint">رقم قطري: 8 أرقام يبدأ بـ 3 أو 5 أو 6 أو 7.</p></div>
      </div>
      <div class="field"><label for="addressInput">عنوان المنزل <span class="req">*</span></label><textarea class="textarea" id="addressInput" name="address" placeholder="المنطقة، الشارع، رقم المبنى، علامة مميزة..." autocomplete="street-address" required></textarea></div>
      <div class="map-box"><div id="map"></div></div>
      <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:8px"><button class="btn btn-outline btn-sm" id="useLocationBtn" type="button">تحديد موقعي الحالي</button><span class="hint" id="geocodeHint">يمكنك تحريك الدبوس لتحديد موقعك بدقة.</span></div>
      <div class="estimate" id="estimateBox"><h3>تقدير التوصيل</h3><p class="estimate-note">أدخل عنوانك أو حدد موقعك على الخريطة لحساب المسافة والوقت.</p></div>
      <div class="field"><label for="notesInput">ملاحظات (اختياري)</label><textarea class="textarea" id="notesInput" name="notes" maxlength="500" placeholder="تعليمات الوصول أو أي ملاحظة..."></textarea><p class="hint">لا تضع معلومات حساسة في الملاحظات.</p></div>
      <div class="field"><label>طريقة الدفع <span class="req">*</span></label><div class="radio-grid" id="paymentMethods"></div></div>
      <label class="checkbox" style="margin:6px 0 14px"><input type="checkbox" id="consentInput" required> أوافق على <a href="/pages/terms.html">الشروط والأحكام</a> و<a href="/pages/privacy.html">سياسة الخصوصية</a>.</label>
      <p class="error-text" id="checkoutError"></p>
      <button class="btn btn-primary btn-block" id="submitOrderBtn" type="submit">تأكيد الطلب</button>
      <p class="hint center" style="margin-top:10px">الدفع عند الاستلام. لن نطلب بيانات بطاقة عبر الموقع.</p>
    </form>
  </div>
  <aside class="summary-card">
    <h2>ملخص الطلب</h2>
    <div class="summary-items" id="summaryItems"></div>
    <div class="summary-row"><span>المجموع الفرعي</span><strong id="summarySubtotal">0.00 ر.ق</strong></div>
    <div class="summary-row"><span>التوصيل</span><strong id="summaryDelivery">مجاني</strong></div>
    <div class="summary-row total"><span>الإجمالي</span><span id="summaryTotal">0.00 ر.ق</span></div>
    <p class="hint">الأسعار بالريال القطري. التوصيل مجاني داخل الدوحة.</p>
    <p class="hint">بإتمام الطلب، تُحفظ بيانات الطلب في حسابك. راجع <a href="/pages/privacy.html">سياسة الخصوصية</a>.</p>
  </aside>
</div></div></section>'''

(ROOT / "pages/checkout.html").write_text(page(
    "تأكيد الطلب | مياه الواحة",
    "أدخل بيانات التوصيل وحدد موقعك واختر طريقة الدفع. نحسب المسافة والوقت من مستودعنا إلى عنوانك.",
    "", CHECKOUT,
    '<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script><script type="module" src="/js/checkout.js"></script>',
    '<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">'), encoding="utf-8")
print("checkout written")

SUCCESS = '''
<section class="section"><div class="container"><div class="success-wrap">
  <div id="orderLoading" class="form-card center">جارٍ تحميل تفاصيل الطلب...</div>
  <div id="orderError" class="form-card center hidden"></div>
  <div id="orderContent" class="success-card hidden">
    <div class="success-icon"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m5 12 4 4L19 6"/></svg></div>
    <h1>تم استلام طلبك</h1>
    <p class="lead">شكرًا لك. سنتواصل معك لتأكيد التفاصيل وموعد التوصيل.</p>
    <div class="order-meta">
      <div><span>رقم الطلب</span><strong id="orderId">—</strong></div>
      <div><span>الحالة</span><strong id="orderStatus">جديد</strong></div>
      <div><span>التاريخ</span><strong id="orderDate">—</strong></div>
      <div><span>الاسم</span><strong id="orderName">—</strong></div>
      <div><span>الهاتف</span><strong id="orderPhone">—</strong></div>
      <div><span>الدفع</span><strong id="orderPayment">—</strong></div>
      <div><span>المسافة</span><strong id="orderDistance">—</strong></div>
      <div><span>الوقت المتوقع</span><strong id="orderDuration">—</strong></div>
      <div><span>موعد الاستلام</span><strong id="orderSchedule">—</strong></div>
    </div>
    <p class="status-note" id="orderStatusNote"></p>
    <div class="rejection-note hidden" id="orderRejection"></div>
    <p><strong>العنوان:</strong> <span id="orderAddress">—</span></p>
    <p><strong>ملاحظات:</strong> <span id="orderNotes">—</span></p>
    <h2>المنتجات</h2>
    <div class="order-items" id="orderItems"></div>
    <div class="summary-row total"><span>الإجمالي</span><span id="orderTotal">0.00 ر.ق</span></div>
    <div class="center" style="margin-top:18px">
      <button class="btn btn-outline hidden" id="scheduleBtn" type="button">تعديل تاريخ ووقت الاستلام</button>
      <p class="hint" id="scheduleHint">إذا كان التوصيل متاحًا خلال أقل من يوم، سنؤكد الموعد معك هاتفيًا.</p>
    </div>
    <div class="schedule-box hidden" id="scheduleBox">
      <h2>اختر موعد الاستلام</h2>
      <p class="hint">التوصيل قد يستغرق أكثر من يوم. اختر تاريخًا مستقبلًا ووقتًا مناسبًا.</p>
      <form id="scheduleForm" novalidate>
        <div class="field"><label for="scheduleDate">التاريخ</label><select class="select" id="scheduleDate" required></select></div>
        <div class="field"><label>الوقت</label><div class="slot-grid">
          <label class="slot"><input type="radio" name="scheduleTime" value="morning" required> صباحًا<br><small>8:00 – 12:00</small></label>
          <label class="slot"><input type="radio" name="scheduleTime" value="evening"> مساءً<br><small>4:00 – 8:00</small></label>
          <label class="slot"><input type="radio" name="scheduleTime" value="anytime"> أي وقت<br><small>لا يهم</small></label>
        </div></div>
        <p class="error-text" id="scheduleError"></p>
        <p class="auth-status ok hidden" id="scheduleSuccess"></p>
        <button class="btn btn-primary btn-block" type="submit">حفظ الموعد</button>
      </form>
    </div>
    <div class="center" style="margin-top:22px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap">
      <a class="btn btn-primary" href="/index.html">العودة للرئيسية</a>
      <a class="btn btn-outline" href="/index.html#products">طلب جديد</a>
    </div>
  </div>
</div></div></section>'''

NOTFOUND = '''
<section class="notfound"><div><div class="code">404</div><h1>الصفحة غير موجودة</h1><p class="muted">قد يكون الرابط قديمًا أو تم نقل الصفحة.</p><a class="btn btn-primary" href="/index.html">العودة للرئيسية</a></div></section>'''

(ROOT / "pages/order-success.html").write_text(page("تم استلام الطلب | مياه الواحة", "تفاصيل طلبك من مياه الواحة، الوقت المتوقع للتوصيل، وإمكانية تعديل موعد الاستلام.", "", SUCCESS, '<script type="module" src="/js/order-success.js"></script>'), encoding="utf-8")
(ROOT / "404.html").write_text(page("الصفحة غير موجودة | مياه الواحة", "الصفحة المطلوبة غير موجودة في موقع مياه الواحة.", "", NOTFOUND), encoding="utf-8")
print("success and 404 written")
