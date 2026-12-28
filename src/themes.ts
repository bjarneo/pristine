export function downloadUrl(scheme: { release?: string }, id: string, format: '6k' | 'mobile') {
  const base = scheme.release
    ? `https://github.com/bjarneo/pristine/releases/download/${scheme.release}`
    : './wallpapers';
  return `${base}/${id}-${format}.jpg`;
}

export function themeUrl(name: string) {
  const slug = name.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replace(/[^a-z0-9]+/g, '-');
  const unversioned = slug === 'trollsk' || slug === 'romance' || slug === 'sakura' || slug === 'aura' || slug.startsWith('romakase') || slug.startsWith('fire-goat-');
  const suffix = unversioned ? '' : slug === 'tokyo-night' ? '-v3' : '-v2';
  return `https://github.com/bjarneo/omarchy-${slug}${suffix}-theme`;
}
