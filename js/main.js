import { addToCart } from './cart.js';

document.addEventListener('click', (event) => {
  const button = event.target.closest('[data-add]');
  if (!button) return;
  event.preventDefault();
  addToCart(button.dataset.add, 1);
});
