const languageLink = document.querySelector('[data-language]');
const header = document.querySelector('.site-header');

function updateHeader() {
    header.classList.toggle('scrolled', window.scrollY > 16);
}

updateHeader();
window.addEventListener('scroll', updateHeader, { passive: true });

function saveLanguage(language) {
    try {
        localStorage.setItem('portfolio-language', language);
    } catch {
        // The alternate edition is still reachable when storage is unavailable.
    }
}

languageLink.addEventListener('click', () => saveLanguage(languageLink.dataset.language));

let isRedirecting = false;
try {
    const preference = localStorage.getItem('portfolio-language');
    const isHomeEntry = location.protocol !== 'file:' && !location.hash && !location.search;
    if (document.documentElement.lang === 'id' && preference === 'en' && isHomeEntry) {
        location.replace(document.body.dataset.preferredEdition);
        isRedirecting = true;
    }
} catch {
    // The current edition remains usable without storage.
}

const metric = document.querySelector('[data-start]');
const [year, month] = metric.dataset.start.split('-').map(Number);
const today = new Date();
const months = (today.getFullYear() - year) * 12 + today.getMonth() + 1 - month;
metric.textContent = `${Math.max(0, Math.floor(months / 12))}+`;

if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const observer = new IntersectionObserver((entries) => {
        for (const entry of entries) {
            if (entry.isIntersecting) {
                entry.target.classList.add('in-view');
                observer.unobserve(entry.target);
            }
        }
    }, { threshold: 0.12 });

    document.querySelectorAll('.reveal, .section-head').forEach((element) => observer.observe(element));
}

const motion = matchMedia('(prefers-reduced-motion: no-preference)');
const isReload = performance.getEntriesByType('navigation')[0]?.type === 'reload';

function playWelcome() {
    try {
        if (!isReload && sessionStorage.getItem('portfolio-welcome-seen')) return;
        sessionStorage.setItem('portfolio-welcome-seen', '1');
    } catch {
        // The greeting still works if the browser blocks session storage.
    }

    const welcome = document.querySelector('.welcome');
    const word = welcome.querySelector('.welcome-word');
    const skip = welcome.querySelector('.welcome-skip');
    const hero = document.querySelector('.hero-stage');
    const greetings = document.documentElement.lang === 'id'
        ? ['Halo', 'Hello', 'Bonjour', 'Selamat datang']
        : ['Hello', 'Halo', 'Bonjour', 'Welcome'];
    const handler = new AbortController();
    const options = { signal: handler.signal };
    let current = 0;
    let exitTimer;

    word.textContent = greetings[current];
    welcome.hidden = false;

    const greetingTimer = window.setInterval(() => {
        current += 1;
        word.textContent = greetings[current];
        if (current === greetings.length - 1) {
            window.clearInterval(greetingTimer);
            exitTimer = window.setTimeout(() => {
                welcome.classList.add('is-leaving');
                hero.classList.add('intro-revealed');
                exitTimer = window.setTimeout(close, 420);
            }, 370);
        }
    }, 245);

    function close() {
        const moveFocus = document.activeElement === skip;
        window.clearInterval(greetingTimer);
        window.clearTimeout(exitTimer);
        handler.abort();
        welcome.hidden = true;
        if (moveFocus) document.querySelector('main').focus({ preventScroll: true });
    }

    skip.addEventListener('click', close, options);
    document.addEventListener('keydown', (event) => {
        if (['Escape', 'PageUp', 'PageDown', 'Home', 'End', 'ArrowUp', 'ArrowDown'].includes(event.key)) close();
    }, options);
    document.addEventListener('focusin', (event) => {
        if (event.target !== skip) close();
    }, options);
    document.addEventListener('pointerdown', (event) => {
        if (!skip.contains(event.target)) close();
    }, { ...options, capture: true });
    window.addEventListener('wheel', close, { ...options, passive: true });
    window.addEventListener('touchmove', close, { ...options, passive: true });
    window.addEventListener('pagehide', close, { ...options, once: true });
    motion.addEventListener('change', close, options);
}

if (motion.matches && !isRedirecting && (isReload || !location.hash)) playWelcome();

const pointerMotion = matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)');
document.querySelectorAll('[data-parallax]').forEach((surface) => {
    let frame;
    surface.addEventListener('pointermove', (event) => {
        if (!pointerMotion.matches || event.pointerType !== 'mouse') return;

        const { clientX, clientY } = event;
        cancelAnimationFrame(frame);
        frame = requestAnimationFrame(() => {
            const bounds = surface.getBoundingClientRect();
            const x = (clientX - bounds.left) / bounds.width - 0.5;
            const y = (clientY - bounds.top) / bounds.height - 0.5;
            surface.style.setProperty('--move-x', `${x * 18}px`);
            surface.style.setProperty('--move-y', `${y * 18}px`);
        });
    });

    surface.addEventListener('pointerleave', () => {
        cancelAnimationFrame(frame);
        surface.style.removeProperty('--move-x');
        surface.style.removeProperty('--move-y');
    });
});
