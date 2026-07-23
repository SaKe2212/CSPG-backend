const backToTop = document.getElementById('backToTop');
const cartCount = document.getElementById('cart-count');
const cartToast = document.getElementById('cartToast');
const searchInput = document.getElementById('productSearch');
const productCards = Array.from(document.querySelectorAll('[data-product-card]'));

let toastTimer;

function showToast(message) {
    if (!cartToast) return;

    cartToast.textContent = message;
    cartToast.classList.add('is-visible');
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(() => {
        cartToast.classList.remove('is-visible');
    }, 1800);
}

if (backToTop) {
    window.addEventListener('scroll', () => {
        backToTop.classList.toggle('is-visible', window.scrollY > 260);
    });

    backToTop.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });
}

document.querySelectorAll('.add-to-cart').forEach((button) => {
    button.addEventListener('click', () => {
        const currentCount = Number(cartCount?.textContent || 0);

        if (cartCount) {
            cartCount.textContent = String(currentCount + 1);
        }

        button.classList.add('is-added');
        window.setTimeout(() => button.classList.remove('is-added'), 700);
        showToast('Товар добавлен в корзину');
    });
});

if (searchInput) {
    searchInput.addEventListener('input', () => {
        const query = searchInput.value.trim().toLowerCase();

        productCards.forEach((card) => {
            const haystack = `${card.dataset.name || ''} ${card.dataset.category || ''}`;
            card.classList.toggle('is-hidden', query.length > 0 && !haystack.includes(query));
        });
    });
}
