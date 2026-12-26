const labels = {
  hu: {
    title: 'Önéletrajz',
    language: ['Nyelv', 'Magyar', 'Angol'],
    size: ['Betűméret', 'Kisebb betűméret', 'Normál betűméret', 'Nagyobb betűméret'],
    font: ['Betűtípus', 'Talpas', 'Talpatlan'],
    appearance: 'Megjelenés', close: 'Bezárás', dark: 'Sötét mód', light: 'Világos mód',
  },
  en: {
    title: 'CV',
    language: ['Language', 'Hungarian', 'English'],
    size: ['Text size', 'Smaller text', 'Default text size', 'Larger text'],
    font: ['Typeface', 'Serif', 'Sans serif'],
    appearance: 'Appearance', close: 'Close', dark: 'Dark mode', light: 'Light mode',
  },
};

const root = document.documentElement;
const controls = document.querySelector('.controls');
const typography = document.querySelector('.typography');
const appearance = document.getElementById('appearance');
const theme = document.getElementById('theme');
const pdfLinks = document.querySelectorAll('a.pdf');
for (const link of pdfLinks) link.dataset.serif = link.getAttribute('href');
const url = new URL(location.href);
let lang = url.searchParams.get('lang') === 'en' ? 'en' : 'hu';
const preferences = { size: 'normal', font: 'serif', theme: 'light' };
try {
  for (const id of Object.keys(preferences)) {
    const saved = localStorage.getItem(`cv-${id}`);
    const valid = id === 'theme' ? ['light', 'dark'] :
      [...document.querySelectorAll(`#${id} button`)].map(button => button.value);
    if (valid.includes(saved)) preferences[id] = saved;
  }
} catch { /* Storage is optional. */ }

function updateGroup(id, value) {
  const group = document.getElementById(id);
  const [label, ...options] = labels[lang][id];
  if (id === 'language') group.setAttribute('aria-label', label);
  else document.getElementById(`${id}-label`).textContent = label;
  group.querySelectorAll('button').forEach((button, index) => {
    const option = options[index];
    const text = button.textContent;
    button.setAttribute('aria-label', option.startsWith(text) ? option : `${text}: ${option}`);
    button.setAttribute('aria-pressed', button.value === value);
  });
}

function render() {
  const text = labels[lang];
  root.lang = lang;
  Object.assign(root.dataset, preferences);
  for (const link of pdfLinks) link.href = link.dataset[preferences.font];
  for (const article of document.querySelectorAll('article')) {
    article.hidden = article.lang !== lang;
    if (!article.hidden) document.title = `${article.querySelector('h1').textContent} – ${text.title}`;
  }
  updateGroup('language', lang);
  updateGroup('size', preferences.size);
  updateGroup('font', preferences.font);
  appearance.setAttribute('aria-label', `Aa: ${text.appearance}`);
  document.querySelector('.settings-title strong').textContent = text.appearance;
  document.getElementById('close').setAttribute('aria-label', text.close);
  theme.setAttribute('aria-label', text.dark);
  theme.setAttribute('aria-pressed', preferences.theme === 'dark');
  theme.title = preferences.theme === 'dark' ? text.light : text.dark;
}

function closeSettings() {
  appearance.setAttribute('aria-expanded', 'false');
}

appearance.addEventListener('click', () => {
  appearance.setAttribute('aria-expanded', appearance.getAttribute('aria-expanded') !== 'true');
});
document.getElementById('close').addEventListener('click', () => {
  closeSettings();
  appearance.focus();
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && appearance.getAttribute('aria-expanded') === 'true') {
    closeSettings();
    appearance.focus();
  }
});
for (const event of ['pointerdown', 'focusin']) {
  document.addEventListener(event, e => {
    if (!typography.contains(e.target)) closeSettings();
  });
}

controls.addEventListener('click', event => {
  const button = event.target.closest('button');
  if (!button) return;
  const id = button === theme ? 'theme' : button.parentElement.id;
  if (id === 'language') {
    lang = button.value;
    url.searchParams.set('lang', lang);
    history.replaceState(null, '', url);
  } else {
    if (!Object.hasOwn(preferences, id)) return;
    if (button === theme) {
      preferences.theme = preferences.theme === 'dark' ? 'light' : 'dark';
    } else {
      preferences[id] = button.value;
    }
    try { localStorage.setItem(`cv-${id}`, preferences[id]); } catch { /* Storage is optional. */ }
  }
  render();
});

render();
controls.hidden = false;
