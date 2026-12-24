const labels = {
  hu: {
    title: 'Önéletrajz',
    language: ['Nyelv', 'Magyar', 'Angol'],
    size: ['Betűméret', 'Kisebb betűméret', 'Normál betűméret', 'Nagyobb betűméret'],
    font: ['Betűtípus', 'Talpas', 'Talpatlan'],
    theme: ['Téma', 'Világos', 'Sötét'],
  },
  en: {
    title: 'CV',
    language: ['Language', 'Hungarian', 'English'],
    size: ['Text size', 'Smaller text', 'Default text size', 'Larger text'],
    font: ['Typeface', 'Serif', 'Sans serif'],
    theme: ['Theme', 'Light', 'Dark'],
  },
};

const root = document.documentElement;
const controls = document.querySelector('.controls');
const url = new URL(location.href);
let lang = url.searchParams.get('lang') === 'en' ? 'en' : 'hu';
const preferences = { size: 'normal', font: 'serif', theme: 'light' };
try {
  for (const id of Object.keys(preferences)) {
    const saved = localStorage.getItem(`cv-${id}`);
    const buttons = document.querySelectorAll(`#${id} button`);
    if ([...buttons].some(button => button.value === saved)) preferences[id] = saved;
  }
} catch { /* Storage is optional. */ }

function updateGroup(id, value) {
  const group = document.getElementById(id);
  const [label, ...options] = labels[lang][id];
  group.setAttribute('aria-label', label);
  group.querySelectorAll('button').forEach((button, index) => {
    const option = options[index];
    if (id === 'theme') button.textContent = option;
    if (button.textContent !== option) {
      button.setAttribute('aria-label', `${button.textContent}: ${option}`);
    } else {
      button.removeAttribute('aria-label');
    }
    button.setAttribute('aria-pressed', button.value === value);
  });
}

function render() {
  root.lang = lang;
  for (const article of document.querySelectorAll('article')) {
    article.hidden = article.lang !== lang;
    if (!article.hidden) {
      document.title = `${article.querySelector('h1').textContent} – ${labels[lang].title}`;
    }
  }
  updateGroup('language', lang);
  for (const [id, value] of Object.entries(preferences)) {
    root.dataset[id] = value;
    updateGroup(id, value);
  }
}

controls.addEventListener('click', event => {
  const button = event.target.closest('button');
  if (!button) return;
  const id = button.parentElement.id;
  if (id === 'language') {
    lang = button.value;
    url.searchParams.set('lang', lang);
    history.replaceState(null, '', url);
  } else {
    preferences[id] = button.value;
    try { localStorage.setItem(`cv-${id}`, button.value); } catch { /* Storage is optional. */ }
  }
  render();
});

render();
controls.hidden = false;
