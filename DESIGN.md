---
name: Pristine
description: A full-screen wallpaper gallery with neutral controls and five color samples per scheme.
colors:
  primary: "#fff"
  canvas: "#111110"
  library: "#121211"
  control: "rgb(20 19 18 / 38%)"
  light-art-control: "rgb(20 19 18 / 60%)"
  light-art-control-hover: "rgb(20 19 18 / 75%)"
  light-art-top: "#000b"
  light-art-bottom: "#000e"
  control-edge: "rgb(255 255 255 / 23%)"
  control-hover: "#ffffff2b"
  control-edge-hover: "#ffffff80"
  download-ink: "#151514"
  download-hover: "#e8e7e4"
  dimensions: "#eceae7"
  menu: "rgb(24 24 23 / 96%)"
  menu-hover: "#ffffff15"
  menu-detail: "#c5c3be"
  frame: "#151515"
  frame-edge: "#ffffff40"
  tile: "#222220"
  tile-label: "#e4e3e0"
  scrollbar: "#565551"
typography:
  display:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "clamp(36px, 3.4vw, 60px)"
    fontWeight: 650
    lineHeight: 1.12
    letterSpacing: "-.04em"
  headline:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "clamp(28px, 3vw, 44px)"
    lineHeight: 1.4
    letterSpacing: "-.04em"
  brand:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "24px"
    fontWeight: 800
    lineHeight: 1.4
    letterSpacing: "-.04em"
  title:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "20px"
    lineHeight: 1.4
    letterSpacing: "-.025em"
  body:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "100%"
    fontWeight: 500
    lineHeight: 1.4
  download:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "15px"
    fontWeight: 750
    lineHeight: 1.4
    letterSpacing: "-.015em"
  label:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "14px"
    fontWeight: 650
    lineHeight: 1.4
    letterSpacing: "-.015em"
  menu-item:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "14px"
    fontWeight: 650
    lineHeight: 1.4
  tile-label:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "14px"
    fontWeight: 600
    lineHeight: 1.4
  dimensions:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "14px"
    fontWeight: 550
    lineHeight: 1.4
  detail:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: 1.4
  resolution:
    fontFamily: "Manrope Variable, sans-serif"
    fontSize: "11px"
    fontWeight: 750
    lineHeight: 1.35
rounded:
  resolution: "5px"
  frame-compact: "7px"
  frame: "9px"
  tile: "10px"
  menu-item: "12px"
  current: "13px"
  menu: "18px"
  control: "24px"
  download: "30px"
  swatch: "50%"
spacing:
  gutter: "clamp(24px, 3.5vw, 80px)"
  top: "max(env(safe-area-inset-top), clamp(22px, 4vh, 54px))"
  bottom: "max(env(safe-area-inset-bottom), clamp(34px, 6vh, 80px))"
  filmstrip: "clamp(16px, 1.8vw, 34px)"
  frames: "clamp(10px, .95vw, 16px)"
  menu: "6px"
  icon: "10px"
  navigation: "12px"
  menu-item: "14px"
  grid: "20px"
  section: "40px"
components:
  download:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.download-ink}"
    typography: "{typography.download}"
    rounded: "{rounded.download}"
    height: "52px"
    padding: "0 21px 0 23px"
  download-hover:
    backgroundColor: "{colors.download-hover}"
  control:
    backgroundColor: "{colors.control}"
    textColor: "{colors.primary}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    height: "44px"
    padding: "0 18px"
  control-hover:
    backgroundColor: "{colors.control-hover}"
  control-circle:
    backgroundColor: "{colors.control}"
    textColor: "{colors.primary}"
    rounded: "{rounded.control}"
    width: "44px"
    height: "44px"
    padding: "0"
  scheme:
    backgroundColor: "{colors.control}"
    textColor: "{colors.primary}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    height: "44px"
    padding: "0 16px 0 19px"
  swatch:
    rounded: "{rounded.swatch}"
    size: "15px"
  menu:
    backgroundColor: "{colors.menu}"
    textColor: "{colors.primary}"
    rounded: "{rounded.menu}"
    width: "254px"
    padding: "{spacing.menu}"
  menu-item:
    typography: "{typography.menu-item}"
    rounded: "{rounded.menu-item}"
    padding: "{spacing.menu-item}"
  menu-item-hover:
    backgroundColor: "{colors.menu-hover}"
  frame:
    backgroundColor: "{colors.frame}"
    rounded: "{rounded.frame}"
    width: "clamp(76px, 7vw, 124px)"
  tile:
    textColor: "{colors.tile-label}"
    typography: "{typography.tile-label}"
  tile-image:
    backgroundColor: "{colors.tile}"
    rounded: "{rounded.tile}"
  resolution:
    textColor: "{colors.dimensions}"
    typography: "{typography.resolution}"
    rounded: "{rounded.resolution}"
    padding: "1px 5px"
---

# Design System: Pristine

## Overview

**Creative North Star: "The Photographic Light Table"**

The wallpaper fills the screen. White controls sit near the edges so the viewer can inspect the light and detail in the center. Each scene has a restrained palette and a distinct point of interest.

Five overlapping samples identify a color scheme wherever it appears. A white outline identifies the current image in both the filmstrip and the grid. These cues stay consistent across bright skies, dark interiors and night scenes.

**Key Characteristics:**

- Full-screen images with a separate portrait crop.
- Translucent controls and one solid white download button.
- Five color samples in a fixed order for each scheme.
- A white frame outside the current image.

## Colors

The artwork supplies the color. The interface uses white, warm grays and translucent black.

### Primary

**White** marks the main action, current image and keyboard focus. It also supplies the wordmark, titles and icon strokes. The download button reverses the contrast with dark ink and a soft gray hover state.

### Neutral

- **Canvas and library:** Near-black backgrounds separate the viewer and the grid from the browser window. Dark image backgrounds occupy the space before each preview loads.
- **Controls:** A translucent charcoal fill and a fine white edge separate each control from the image. Hover replaces the fill with translucent white and brightens the edge.
- **Menus:** Almost opaque charcoal supports white labels and muted file details. The menu border uses the same white tint as the control hover fill.
- **Captions:** Dimensions sit just below white in contrast. Grid labels use a slightly darker gray. Thin gray scrollbars appear in menus and the grid.

**The Palette Rule.** Use the five samples from `src/collection.json` in source order. Keep the controls neutral when the scheme changes.

## Typography

Manrope Variable supplies all text, with a sans-serif fallback. The gallery uses size and weight by role. The two largest titles scale with the viewport.

- **Display:** The wallpaper title has tight letter spacing and a short line height. The grid headline uses the same letter spacing with more space between lines.
- **Brand and title:** The wordmark has the heaviest weight. Each scheme title pairs a smaller bold heading with its samples. The browser supplies the bold weight for both grid heading levels.
- **Body and labels:** Controls and menu rows share a weight. Only the controls tighten the letter spacing. The download label has more weight than either.
- **Details:** Tile labels have more weight than dimensions. File details use the body weight. The small outlined `6K` label uses the download weight.

**The Dimensions Rule.** Use tabular numerals in the viewer caption. Match the device icon and dimensions to the visible crop.

## Layout

The viewer covers the viewport. The image fills its bounds with `object-fit: cover`. Each desktop preview uses its own horizontal focus percentage and a centered vertical position.

The header and footer use equal outer columns around a center column that fits its content. The outer columns align to the larger of the side gutter and the safe area inset. The top and bottom offsets also account for safe areas.

The grid fills a separate scrollable dialog. Its title and close control stay at the top. Each wallpaper occupies one equal column on wide screens. A scheme with six wallpapers uses two rows of three. A label sits below each image. The gap between schemes is twice the gap between tiles on wide screens.

| Condition | Layout changes |
| --- | --- |
| Width up to 1080px | The title drops to 32px. Frames use 6.8vw, or 5.4vw for six wallpapers. Download drops to 46px in height. |
| Width up to 920px | The filmstrip spans a second row with a 32px gap above it. Frames use `min(13vw, 98px)`, or `min(10.5vw, 98px)` for six wallpapers. The grid uses two columns. |
| Width up to 680px | The wordmark uses 19px text. The Grid control shows only its icon. The filmstrip spans the width below the caption. |
| Width up to 450px | The scheme control centers between the wordmark and the two icon buttons. The scheme samples shrink to 11px. |
| Width up to 379px | The side gutter drops to 14px. The scheme selector hides the samples. Download loses its chevron. |
| Aspect ratio at or below 3:5 | The viewer centers the portrait asset and shows the phone dimensions. This condition applies independently of width. |
| Landscape up to 530px high | The footer returns to one row. The title drops to 22px. Frames use 7vw. Download becomes a 44px icon button. |

## Elevation & Depth

The viewer darkens the top and bottom of the image. On wide screens, black fades from 51% opacity to clear at 24% of the height. The gradient stays clear through 61% and reaches 71% opacity at the bottom. At widths up to 920px, the clear interval runs from 22% to 51%.

Light schemes use darker top and bottom shades and stronger control backgrounds to keep the white labels legible.

Translucent controls blur the image beneath them by 14px. A soft text shadow protects the caption over textured scenes. A larger shadow separates menus from the image. Each color sample has a fine inset highlight.

**The Clear Center Rule.** Keep the gradient transparent across the middle of the image. Remove the gradient with the controls in clean preview.

## Shapes

Text controls have fully rounded ends. Icon controls and color samples form circles. Each sample overlaps the previous one by 3px. The menu has a larger corner radius than its rows.

Filmstrip images use a 1.63 aspect ratio. On narrow screens they use 1.25, and in short landscape windows they use 1.4. Grid images retain a 16:9 ratio. The current frame has a larger outer radius so its outline follows the image corners.

Line icons use a 24-unit view box, round caps and round joins. The standard stroke is 1.8 units. The download chevron uses 2.2 units.

## Components

### View controls

Grid pairs an icon with a label. Full screen, close and directional controls use icons alone. At widths up to 680px, Grid also becomes a circle and the controls shrink to 40px. Keep accessible labels on icon buttons.

On devices with hover, open controls retain the hover treatment. Controls and frames scale to 96% on press. Keyboard focus uses a 2px white outline with a 4px offset. Menu rows move the outline 2px inside the row.

### Scheme selector and menus

The scheme control pairs the samples with a label and a chevron. At widths up to 410px, only the menu and grid show the samples.

The scheme menu and grid share one filter with All, Light and Dark options. The selected option uses white with dark text. The filter stays visible as the list scrolls. Changing the filter keeps the current wallpaper in view until the visitor selects another one.

The scheme menu opens 12px below the selector. A check marks the current scheme. The download menu opens 12px above its button and aligns with the right edge. Both chevrons turn 180 degrees when their menus open. The up and down arrow keys cycle through the rows. Escape closes the menu and returns focus to its control.

### Caption and download

The desktop caption shows a monitor, `6144 × 3456` and the `6K` label. The portrait caption shows a phone and `1620 × 3456`. Download offers both JPG formats for either crop. Each file row pairs a device icon with a format label, dimensions and a download icon.

The last two rows link to the selected Omarchy theme on themes.omarchy.org and to its repository on GitHub. An external arrow distinguishes these links from the file downloads. The same two links sit beside each scheme in the grid. At widths up to 450px, the grid links show no arrow.

### Filmstrip and grid

One thumbnail per wallpaper sits between circular arrow buttons. Inactive thumbnails use 82% opacity. The current thumbnail has a 2px white border that extends 5px beyond the image, or 4px on narrow screens. The current grid image has a 2px white outline with a 3px offset.

Hover restores full opacity and increases image brightness by 20% in both views. Only filmstrip frames move up by 3px. The arrow keys and horizontal swipes cycle through the current scheme. A grid selection closes the dialog and opens the chosen image.

### Preview and transitions

The next image fades in over the previous image after it loads. The caption, selected frame and download links update together. If the image fails to load, a dark alert offers an underlined Retry action.

The `F` key toggles clean preview. The header and footer become inert as they fade out. The Exit preview control fades after a short delay and stays visible on hover or keyboard focus. Escape or a click on the image restores the controls.

The reduced motion preference removes transitions and sets animation durations to zero. The exit control retains its 2.6s delay.

## Do's and Don'ts

### Do:

- **Do** preserve the focal point of each desktop image and use the separate portrait asset for tall screens.
- **Do** show the same five samples in the selector, scheme menu and grid heading.
- **Do** place the selection outline outside the image in both views.

### Don't:

- **Don't** tint the controls to match the current wallpaper.
- **Don't** use viewport width alone to choose the portrait image or its dimensions.
- **Don't** update the caption or download links before the next preview loads.
