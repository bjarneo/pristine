# Pristine

Explore 337 wallpapers in 64 collections. Each scene has a 6144 × 3456 desktop image and a 1620 × 3456 phone image.

Gameboy has seven wallpapers in the four olive shades of an old handheld. Five are pixel scenes, and two show the handheld itself.

Geiger has six green scenes of an original 1950s space age world after the bomb. An old household robot still does its work there.

Gruvbox v3 has four painted scenes in the Gruvbox colors. A giant cat lives in the forest, between small traces of old computers.

Dunes has eight impossible places in a desert at night, and Dunes Day shows the same places in the morning. Both collections belong to one Omarchy theme with a dark and a light mode.

Catppuccin has seven new night scenes in midnight blue with soft pastel light. Rooftops shows a cat as large as a hill behind a small town. Ribbon floats on the solid background color of the theme.

Elysian has six scenes from an old forest that keeps its own light. The scenes look like frames of a hand-drawn animated film.

Coffee and Coffee Day have seven coffee scenes each. Coffee is dark espresso and caramel. Coffee Day is pale milk and cream.

Medusa has seven scenes from the myth of Medusa in near-black green and violet. Each scene has a film version and a version made of terminal characters.

Kaiju has six scenes with one original sea monster in black, bone white and red. The styles are an old monster film, a woodblock print, a cel film, brush ink, pixel art and dark surrealism. Each scene shows the Omarchy wordmark as a column of letters.

Omarchy has 27 scenes for the word omakase. Each scene shows the signs お, ま, か and せ in one column. The styles go from ink, film and anime to surreal waves and retro computers.

Aura has six dark surreal scenes in slate, icy cyan and dusty pink. Moonfall shows a black eclipse that drops a veil of light into a rock valley. Overhead shows a person who climbs a rope ladder to a black ocean in the sky.

Sakura has five night scenes in burgundy, rose, salmon and apricot gold. Elder shows a colossal weeping cherry tree. Raft shows a rowing boat with an oil lamp on a carpet of petals.

Romakase has five scenes in the colors of a sushi counter: nori, salmon, egg, wasabi and soy. Omakase shows a handheld console on a sushi belt. The fifth shows the Omarchy wordmark on salmon stripes. Romakase Light shows the same counter in the morning, on rice white. An egg yolk sun rises over Wasabi Terraces.

Ayu Dark, Ayu Mirage and Ayu Light have 18 new scenes. Each one looks like a photo and shows one thing that cannot be true. Caldera shows a calm volcano that erupts only in its reflection.

GitHub Dark has six night scenes in navy, clear blue, green, orange and violet. GitHub Light has six bright scenes in snow, ice, chalk and fog. Fork shows a track that divides under a green signal.

Rosé Pine has six new scenes in violet, dusty rose, soft gold and pine teal. Boathouse shows one lit window on a misty lake.

Gruvbox has six new scenes with film grain, rust and fog. Firewatch looks across layers of pine forest at sunset.

Tokyo Night has six new scenes in indigo, periwinkle, cyan, lavender and coral. Visitor shows a quiet giant in the fog behind the city. Kitsune shows a white fox under shrine gates.

Romance pairs plum, cherry red and warm gold with four pixel art scenes. Heartfire is a still frame of the Heartfire visualizer of Music.

Trollsk revisits Norwegian folk tales in five original illustrations inspired by Theodor Kittelsen’s art. The fifth shows the Omarchy wordmark carved into a fallen pine.

Ethereal Dark and Ethereal Light pair midnight blue and peach with eight scenes from starlight to sunrise.

Fire Goat Dark and Fire Goat Light celebrate the 2027 Lunar New Year. Each collection includes four scenes inspired by Chinese art and craft.

Choose a scheme or open **Grid**. Use the arrow keys or swipe to change scenes. Press `F` for a clean preview. Open **Download** to save a wallpaper for a desktop, an ultrawide screen or a phone. The same menu links to its Omarchy theme on [themes.omarchy.org](https://themes.omarchy.org/) and to the theme repository on GitHub.

Select **All**, **Light**, or **Dark** in the scheme menu or grid. Both views share the same filter.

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

`src/collection.json` defines each palette, scene, description and portrait focus. The gallery loads WebP previews from `public/previews/`.

The first 29 collections use JPEG files in `public/wallpapers/`. For a collection with a `release` tag, Pristine links directly to the corresponding GitHub release assets. This keeps the site within the GitHub Pages size limit.

Each wallpaper outside Geiger and Gameboy also has two wide files: 5160 × 2160 for 21:9 screens and 7680 × 2160 for 32:9 screens. The original wallpaper stays in the center at full height, and the scene continues on both sides. All wide files are assets of the `ultrawide` release. Their names end with `-21x9.jpg` and `-32x9.jpg`. A collection with `"wide": false` in `src/collection.json` has no wide files, and the site hides the two links.

To generate missing exports, run `uv run scripts/export.py --missing`. The script writes tagged downloads to `.cache/releases/<tag>/`. Attach both JPEGs for each new wallpaper to the matching release before deployment.

The desktop exports use 3× super-resolution. Tokyo Night, Gruvbox, Rosé Pine, both GitHub schemes, the three Ayu schemes, both Romakase schemes, Sakura, Aura, Omarchy, Kaiju, Medusa, both Coffee schemes, Elysian, Catppuccin, both Dunes schemes, Gruvbox v3, Geiger and Gameboy use the 6K masters in the matching folders of `artworks/`, for example `artworks/ayu-dark/`. Dot Hands uses the original Omarchy Vantablack artwork with a separate portrait composition.
