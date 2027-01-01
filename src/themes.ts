const releases = 'https://github.com/bjarneo/pristine/releases/download';

// One release holds the wide files of all collections.
export function downloadUrl(scheme: { release?: string }, id: string, format: '6k' | 'mobile' | '21x9' | '32x9') {
  const release = format.includes('x') ? 'ultrawide' : scheme.release;
  const base = release ? `${releases}/${release}` : './wallpapers';
  return `${base}/${id}-${format}.jpg`;
}

function themeSlug(name: string) {
  // One repository holds the night mode and the day mode of Dunes.
  if (name.startsWith('Dunes')) return 'dunes';
  const slug = name.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replace(/[^a-z0-9]+/g, '-');
  const unversioned = slug === 'gruvbox-v3' || slug === 'geiger' || slug === 'gameboy' || slug === 'trollsk' || slug === 'romance' || slug === 'sakura' || slug === 'aura' || slug === 'kaiju' || slug === 'medusa' || slug === 'elysian' || slug.startsWith('coffee') || slug.startsWith('romakase') || slug.startsWith('fire-goat-');
  return `${slug}${unversioned ? '' : slug === 'tokyo-night' ? '-v3' : '-v2'}`;
}

// These collections have no page on themes.omarchy.org. They link to its start page.
const unlisted = ['Omarchy', 'Gruvbox v3', 'Geiger', 'Gameboy', 'Dunes', 'Dunes Day'];

export function themePage(name: string) {
  return unlisted.includes(name)
    ? { href: 'https://themes.omarchy.org/', label: 'Omarchy themes', detail: 'themes.omarchy.org' }
    : { href: `https://themes.omarchy.org/themes/${themeSlug(name)}`, label: 'Omarchy theme', detail: 'themes.omarchy.org' };
}

// The Omarchy collection has no theme repository. It links to the Omarchy site.
export function themeSource(name: string) {
  return name === 'Omarchy'
    ? { href: 'https://omarchy.org/', label: 'Omarchy', detail: 'omarchy.org' }
    : { href: `https://github.com/bjarneo/omarchy-${themeSlug(name)}-theme`, label: 'GitHub', detail: 'Theme repository' };
}
