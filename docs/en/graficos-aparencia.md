# Appearance, pages, layout and TV mode

> 📘 **Read on the website:** [Appearance, pages, layout and TV mode](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-aparencia.html) · [🇧🇷 Português](../pt/graficos-aparencia.md)

*Customize each card and the whole dashboard: format, palette, pages, free layout, theme, logo, Figma background, navigation, schedule and presentation mode.*

## Card appearance

Open **Appearance and format** on the card:

| Option | What it does |
|---|---|
| Card page | Which page it appears on |
| Subtitle | Small line below the title (e.g. "July: analyzer down") |
| Palette | Ocean, Forest, Sunset or Executive |
| Accent color | Color of the card's top border |
| Format | Number, Currency (R$) or Percentage |
| Decimal places | 0 to 6 |
| No background / Background opacity | Makes the card transparent (useful with a background image) |
| Width | Half page or full page (in the grid layout) |
| Data labels | Writes the value on each bar or point |
| Show legend | Turns the legend on or off |

## Pages

Under **Pages and cover**: **+ Page** (up to 12), rename, and **Remove page** (its cards move to the first remaining page). Only the open page runs its queries, which keeps large dashboards light.

## Free layout

Under **Branding, layout, time zone and schedule**:

- **Arrange free layout** replaces the grid with a 16:9 board where you **drag** and **resize** each card (the bottom-right corner resizes).
- **Undo layout** reverts the previous change; **Use responsive grid** goes back to the automatic grid.
- On a phone, the free layout becomes a single column so it stays readable.

![Free layout editor with the first page's cards](../../site/src/assets/img/pt/lab-layout.jpg)

## Theme and branding

| Option | Detail |
|---|---|
| Colors | Background, panel (cards), text and main color |
| Font | Arial, Segoe UI, Georgia or Verdana |
| Corners and shadow | Radius from 0 to 40 px; shadow on/off |
| Company logo | PNG, JPEG or WebP up to 8 MB, at the top |
| Time zone | Used for the last-updated time and the schedule (default `America/Sao_Paulo`) |
| Last-updated position | Where "Updated at…" appears |

## Background and navigation (cover)

- Each page accepts a **background image** (PNG, JPEG or WebP, up to 8 MB), for example exported from **Figma**. Cards sit on top and stay editable.
- **Page navigation**: **+ Clickable area** draws an invisible rectangle over a button drawn in the background; clicking it takes the dashboard to another page. Good for covers and menus.

## Refresh schedule

| Type | How |
|---|---|
| Manual | Only with the **Refresh dashboard** button |
| By interval | Every N minutes (minimum 30) |
| Daily | At a set time |
| Weekly | At a set time, on the ticked days |
| Monthly | On a day of the month (days the month doesn't have are skipped) |

The schedule runs **while the screen is open** and uses the latest analytics publication (batch every 20 s). Coming back to the screen does not recover missed runs.

## Presentation / TV mode

The **Presentation / TV mode** button opens the dashboard full screen, without menus, with the page buttons at the top. Ideal for a TV in operations. **Exit presentation** (or **Esc**) goes back.

> [!TIP]
> For a TV, design the free layout for 16:9 and prefer a few large cards per page. On short screens (below ~900 px high), keep at most two rows of charts per page so the axes are not cramped.

---

← Previous: [Cards, measures and filters](graficos-cartoes.md) · [Docs contents](README.md) · Next: [Complete example: clinical lab](graficos-exemplo-laboratorio.md) →
