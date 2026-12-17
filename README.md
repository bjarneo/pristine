# Pristine

Explore 116 wallpapers in 29 color schemes. Each scene has a 6144 × 3456 desktop image and a 1620 × 3456 phone image.

Choose a scheme or open **Grid**. Use the arrow keys or swipe to change scenes. Press `F` for a clean preview. Open **Download** to save a wallpaper or visit its Omarchy theme on GitHub.

## Local development

Use Node.js 24 and npm.

```sh
npm ci
npm run dev
```

## Build

```sh
npm run check
npm run build
```

Astro builds the static site in `dist/`. The Pages workflow uses the repository base path and publishes pushes to `main`.

## Collection

`src/collection.json` defines each palette, scene, description and portrait focus. The gallery loads WebP previews from `public/previews/`. The full JPEG files are in `public/wallpapers/`.

The desktop exports use 3× super-resolution. Dot Hands uses the original Omarchy Vantablack artwork with a separate portrait composition.
