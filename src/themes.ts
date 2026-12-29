const releases = 'https://github.com/bjarneo/pristine/releases/download';

// One release holds the wide files of all collections.
export function downloadUrl(scheme: { release?: string }, id: string, format: '6k' | 'mobile' | '21x9' | '32x9') {
  const release = format.includes('x') ? 'ultrawide' : scheme.release;
  const base = release ? `${releases}/${release}` : './wallpapers';
  return `${base}/${id}-${format}.jpg`;
}

function themeUrl(name: string) {
  const slug = name.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replace(/[^a-z0-9]+/g, '-');
  const unversioned = slug === 'trollsk' || slug === 'romance' || slug === 'sakura' || slug === 'aura' || slug === 'kaiju' || slug.startsWith('romakase') || slug.startsWith('fire-goat-');
  const suffix = unversioned ? '' : slug === 'tokyo-night' ? '-v3' : '-v2';
  return `https://github.com/bjarneo/omarchy-${slug}${suffix}-theme`;
}

// The Omarchy collection has no theme repository. It links to the Omarchy site.
export function themeLink(name: string) {
  return name === 'Omarchy'
    ? { href: 'https://omarchy.org/', label: 'Omarchy', detail: 'Visit omarchy.org' }
    : { href: themeUrl(name), label: 'Omarchy theme', detail: 'View on GitHub' };
}
