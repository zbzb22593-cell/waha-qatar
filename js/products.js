export const PRODUCTS = [
  {
    id: '19l-returnable',
    name: 'عبوة 19 لتر قابلة للاستبدال',
    size: '19 لتر (5 جالون)',
    price: 12,
    image: '/assets/products/bottle-19l-returnable.png',
    desc: 'عبوة كبيرة 19 لتر (5 جالون) قابلة للاستبدال، مناسبة للمنازل والمكاتب.',
    badge: 'قابلة للاستبدال'
  },
  {
    id: '19l-nonreturnable',
    name: 'عبوة 19 لتر غير قابلة للاستبدال',
    size: '19 لتر (5 جالون)',
    price: 21,
    image: '/assets/products/bottle-19l-nonreturnable.png',
    desc: 'عبوة كبيرة 19 لتر (5 جالون) غير قابلة للاستبدال، مناسبة للاستخدام مرة واحدة.',
    badge: 'غير قابلة للاستبدال'
  },
  {
    id: '5l-carton',
    name: 'كرتون 4 × 5 لتر',
    size: '4 قطع × 5 لتر',
    price: 3,
    image: '/assets/products/carton-5l-4pack.png',
    desc: 'كرتون يحتوي على 4 عبوات 5 لتر، مناسب للمنزل والضيافة.',
    badge: 'كرتون 4 قطع'
  },
  {
    id: '1.5l',
    name: 'قارورة 1.5 لتر',
    size: '1.5 لتر',
    price: 1.3,
    image: '/assets/products/bottle-1.5l.png',
    desc: 'قارورة عائلية عملية للاستخدام اليومي.',
    badge: 'حجم عائلي'
  },
  {
    id: '2l',
    name: 'قارورة 2 لتر',
    size: '2 لتر',
    price: 1.5,
    image: '/assets/products/bottle-2l.png',
    desc: 'حجم متوسط مناسب للعائلة والاجتماعات الصغيرة.',
    badge: 'حجم متوسط'
  },
  {
    id: '500ml',
    name: 'قارورة 500 مل',
    size: '500 مل',
    price: 1,
    image: '/assets/products/bottle-500ml.png',
    desc: 'حجم مناسب للعمل والتنقل.',
    badge: 'حجم يومي'
  },
  {
    id: '330ml',
    name: 'قارورة 330 مل',
    size: '330 مل',
    price: 0.75,
    image: '/assets/products/bottle-330ml.png',
    desc: 'حجم صغير مناسب للمكتب والضيافة.',
    badge: 'حجم مكتبي'
  },
  {
    id: '200ml',
    name: 'قارورة 200 مل',
    size: '200 مل',
    price: 0.5,
    image: '/assets/products/bottle-200ml.png',
    desc: 'حجم صغير للمناسبات والضيافة.',
    badge: 'حجم صغير'
  }
];

export const getProduct = (id) => PRODUCTS.find((p) => p.id === id);
