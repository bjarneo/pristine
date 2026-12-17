export function themeUrl(name: string) {
  const slug = name.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replace(/[^a-z0-9]+/g, '-');
  const version = slug === 'tokyo-night' ? 'v3' : 'v2';
  return `https://github.com/bjarneo/omarchy-${slug}-${version}-theme`;
}
