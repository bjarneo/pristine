import schemes from '../collection.json';
import { downloadUrl, themePage, themeSource } from '../themes';

const viewer = document.querySelector('main')!;
const heading = document.querySelector('h1')!;
const library = document.querySelector('dialog')!;
const error = document.querySelector<HTMLElement>('#error')!;
const picker = document.querySelector<HTMLButtonElement>('#scheme')!;
const save = document.querySelector<HTMLButtonElement>('#download')!;
const expand = document.querySelector<HTMLButtonElement>('#expand')!;
const restore = document.querySelector<HTMLButtonElement>('#restore')!;
const options = [...document.querySelectorAll<HTMLButtonElement>('#schemes [data-scheme]')];
const sections = [...library.querySelectorAll('section')];
const filters = [...document.querySelectorAll<HTMLButtonElement>('.mode-filter button')];
const filmstrip = document.querySelector<HTMLElement>('.frames')!;
const frameTemplate = filmstrip.querySelector<HTMLButtonElement>('.frame')!;
const tiles = [...library.querySelectorAll<HTMLButtonElement>('[data-id]')];
const downloads = [...document.querySelectorAll<HTMLAnchorElement>('#downloads a')];
const [desktop, ultrawide, superUltrawide, mobile, page, source] = downloads;
let scene = document.querySelector('picture')!;
let scheme = 0;
let index = 0;
let pending: { picture: HTMLPictureElement; group: number; position: number } | undefined;

function filterSchemes(mode: string) {
  for (const button of filters) button.setAttribute('aria-pressed', String(button.dataset.mode === mode));
  schemes.forEach((group, i) => {
    const hidden = mode !== 'all' && mode !== (group.light ? 'light' : 'dark');
    options[i].hidden = hidden;
    sections[i].hidden = hidden;
  });
  document.getElementById('schemes')!.scrollTop = 0;
  library.scrollTop = 0;
}

for (const button of filters) {
  button.onclick = () => filterSchemes(button.dataset.mode!);
}

function select(group: number, position: number) {
  const work = schemes[group].works[position];
  error.hidden = true;
  pending?.picture.remove();
  const next = document.createElement('picture');
  pending = { picture: next, group, position };
  next.className = 'scene';
  next.style.setProperty('--focus', `${work.focus}%`);
  next.style.visibility = 'hidden';
  const source = document.createElement('source');
  source.media = '(max-aspect-ratio: 3/5)';
  source.srcset = `./previews/${work.id}-mobile.webp`;
  const img = new Image();
  img.draggable = false;
  img.alt = work.alt;
  next.append(source, img);
  scene.after(next);
  img.onload = () => {
    if (pending?.picture !== next) return;
    pending = undefined;
    const previous = scene;
    scene = next;
    next.style.visibility = '';
    next.classList.add('incoming');
    next.addEventListener('animationend', () => previous.remove(), { once: true });
    commitSelection(group, position);
  };
  img.onerror = () => {
    if (pending?.picture !== next && scene !== next) return;
    if (pending?.picture === next) {
      next.remove();
      pending = undefined;
    }
    error.querySelector('button')!.onclick = () => select(group, position);
    error.hidden = false;
  };
  img.src = `./previews/${work.id}.webp`;
}

function commitSelection(group: number, position: number) {
  const { works, name, light } = schemes[group];
  const work = works[position];
  viewer.classList.toggle('light-art', !!light || ('light' in work && !!work.light));
  if (scheme !== group) {
    picker.querySelector('.scheme-name')!.textContent = name;
    picker.setAttribute('aria-label', `Color scheme: ${name}`);
    for (const [row, link] of [[page, themePage(name)], [source, themeSource(name)]] as const) {
      row.href = link.href;
      row.querySelector('span')!.firstChild!.textContent = link.label;
      row.querySelector('small')!.textContent = link.detail;
    }
    picker.querySelector('.palette')!.replaceWith(options[group].querySelector('.palette')!.cloneNode(true));
    options.forEach((button, i) => button.setAttribute('aria-pressed', String(i === group)));
    filmstrip.replaceChildren(...works.map(work => {
      const button = frameTemplate.cloneNode(true) as HTMLButtonElement;
      button.setAttribute('aria-label', work.name);
      button.querySelector('img')!.src = `./previews/${work.id}-small.webp`;
      return button;
    }));
  }
  scheme = group;
  index = position;
  heading.textContent = work.name;
  Array.from(filmstrip.children).forEach((button, i) => button.setAttribute('aria-current', String(i === index)));
  const frame = filmstrip.children[index] as HTMLElement;
  filmstrip.scrollLeft = frame.offsetLeft - (filmstrip.clientWidth - frame.offsetWidth) / 2;
  desktop.href = downloadUrl(schemes[group], work.id, '6k');
  // Hide the wide links of a collection without wide files.
  ultrawide.hidden = superUltrawide.hidden = schemes[group].wide === false;
  ultrawide.href = downloadUrl(schemes[group], work.id, '21x9');
  superUltrawide.href = downloadUrl(schemes[group], work.id, '32x9');
  mobile.href = downloadUrl(schemes[group], work.id, 'mobile');
  history.replaceState(null, '', `#${work.id}`);
  document.title = `${work.name} · ${name} | Pristine`;
}

function selectById(id: string) {
  if (id === 'obsidian') id = 'dot-hands';
  if (id === 'pavilion') id = 'lupines';
  const group = schemes.findIndex(s => s.works.some(w => w.id === id));
  if (group !== -1) select(group, schemes[group].works.findIndex(w => w.id === id));
}

function step(delta: number) {
  const target = pending?.position ?? index;
  const group = pending?.group ?? scheme;
  const count = schemes[group].works.length;
  select(group, (target + delta + count) % count);
}

// Each menu stays next to its trigger in the tab order.
const menus = [picker, save];
function toggleMenu(trigger: HTMLButtonElement, open: boolean) {
  const menu = document.getElementById(trigger.getAttribute('aria-controls')!)!;
  menu.hidden = !open;
  trigger.setAttribute('aria-expanded', String(open));
  if (open && trigger === picker && !options[scheme].hidden) {
    options[scheme].scrollIntoView({ block: 'nearest' });
  }
}

function closeMenus() {
  menus.forEach(trigger => toggleMenu(trigger, false));
}

for (const trigger of menus) {
  trigger.onclick = () => {
    const open = trigger.getAttribute('aria-expanded') !== 'true';
    closeMenus();
    toggleMenu(trigger, open);
  };
  trigger.parentElement!.addEventListener('focusout', event => {
    if (!trigger.parentElement!.contains(event.relatedTarget as Node)) toggleMenu(trigger, false);
  });
}

options.forEach((button, i) => {
  button.onclick = () => {
    if (scheme !== i || pending) select(i, 0);
    closeMenus();
    picker.focus();
  };
});
for (const link of downloads) link.onclick = () => { closeMenus(); save.focus(); };
filmstrip.onclick = event => {
  const frame = (event.target as Element).closest('.frame');
  if (frame) select(scheme, Array.from(filmstrip.children).indexOf(frame));
};
document.getElementById('previous')!.onclick = () => step(-1);
document.getElementById('next')!.onclick = () => step(1);
error.querySelector('button')!.onclick = () => select(scheme, index);
scene.querySelector('img')!.onerror = () => { error.hidden = false; };

document.getElementById('grid')!.onclick = () => {
  tiles.forEach(tile => tile.setAttribute('aria-current', String(tile.dataset.id === schemes[scheme].works[index].id)));
  library.showModal();
  library.scrollTop = 0;
};
library.querySelector<HTMLButtonElement>('.library-bar > button')!.onclick = () => library.close();
tiles.forEach(tile => {
  tile.onclick = () => {
    selectById(tile.dataset.id!);
    library.close();
  };
});

function preview(active: boolean) {
  closeMenus();
  viewer.classList.toggle('clean', active);
  viewer.querySelector('header')!.inert = active;
  viewer.querySelector('footer')!.inert = active;
  restore.hidden = !active;
  if (active) {
    void viewer.requestFullscreen?.().catch(() => {});
  } else {
    if (document.fullscreenElement) void document.exitFullscreen();
    expand.focus();
  }
}

expand.onclick = () => preview(true);
restore.onclick = () => preview(false);
document.onfullscreenchange = () => {
  if (!document.fullscreenElement && !restore.hidden) preview(false);
};
viewer.addEventListener('click', event => {
  if ((event.target as HTMLElement).closest('button, a, .menu')) return;
  closeMenus();
  if (!restore.hidden) preview(false);
});

document.addEventListener('keydown', event => {
  if (library.open || event.altKey || event.ctrlKey || event.metaKey) return;
  const open = menus.find(trigger => trigger.getAttribute('aria-expanded') === 'true');
  if (open) {
    if (event.key === 'Escape') {
      closeMenus();
      open.focus();
    } else if (['ArrowDown', 'ArrowUp'].includes(event.key)) {
      event.preventDefault();
      const items = open === picker ? options.filter(option => !option.hidden) : downloads;
      const current = items.findIndex(item => item === document.activeElement);
      const delta = event.key === 'ArrowDown' ? 1 : -1;
      items[current === -1 ? (delta === 1 ? 0 : items.length - 1) : (current + delta + items.length) % items.length].focus();
    }
    return;
  }
  if (event.key === 'ArrowLeft') step(-1);
  if (event.key === 'ArrowRight') step(1);
  if (event.key === 'Escape' && !restore.hidden) preview(false);
  if (event.key === 'f' && !event.repeat) preview(restore.hidden);
});

let start: Touch | undefined;
viewer.addEventListener('touchstart', event => {
  start = event.touches.length === 1 && !(event.target as HTMLElement).closest('button, a, .menu')
    ? event.touches[0] : undefined;
}, { passive: true });
viewer.addEventListener('touchend', event => {
  if (!start) return;
  const dx = event.changedTouches[0].clientX - start.clientX;
  const dy = event.changedTouches[0].clientY - start.clientY;
  if (Math.abs(dx) > Math.max(45, Math.abs(dy) * 1.4)) step(dx < 0 ? 1 : -1);
  start = undefined;
});

window.onhashchange = () => selectById(location.hash.slice(1));
if (location.hash) selectById(location.hash.slice(1));
