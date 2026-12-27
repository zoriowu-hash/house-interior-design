---
name: interior-notes
description: How to work in this house-interior-design repo. Use for ANY request here - adding a picture or link (kitchen, color combination, old wood / log walls), recording a kitchen requirement, company or countertop decision, marking something as "not for me", reading a color code from a picture, searching FINN.no for old houses, or reorganising notes. Says what goes where, the note formats, how to download pictures, and to commit and push after every change.
---

# Interior design notes: how this repo works

## Concept

This is the owner's personal notebook for decorating and renovating **their old wooden house in Norway**. It collects:

- **Inspiration pictures**, grouped by theme (kitchen by color, color combinations, exposed old log walls).
- **Decisions** (kitchen requirements, countertop verdicts, companies).
- **Know-how** (how to treat old log walls).

The owner sends short messages, often just a link, a pasted picture and one line ("add this pic", "another kitchen picture, pink and red", "mark this as not good"). Work out where it belongs from the table below, do it, **commit and push**, then reply briefly saying what was added and where.

Their English is informal and sometimes misspelled ("kitcken", "coutertop", "woot" = wood, "tommansbolig" = tomannsbolig). Read for meaning.

## Where things go

| The owner asks for… | Put it in |
|---|---|
| A kitchen picture, with a color ("warm yellow", "pink and red", "grey and retro pink") | `notes/kitchen/<color>.md`, image in `notes/kitchen/images/`. **One note per color, never one file per picture.** New color = new note + new row in `notes/kitchen/README.md`. |
| "Put this note also in color combination" | A short note in `color-combination/` with palette, color bar and 1–3 pictures linked from `../notes/kitchen/images/` (don't copy the image files), linking both ways (e.g. `color-combination/terracotta-oak-black.md`). |
| A kitchen picture "not good" / "not for me" | Its own color note with **❌ Not for me** in the title and in the index row, with a **"Why it's not good:"** list using the owner's reasons (e.g. `wood-white.md`). Still worth keeping as an example of what to avoid. |
| All pictures from one project page ("put the pictures in this project into a note") | One section for the project inside the color note, with the project's materials and paints if the page lists them (e.g. `warm-orange-wood-color.md`, Pluck Wandsworth kitchen, 15 pictures). |
| A color combination ("pink, orange, green, red") | `color-combination/<colors-joined-by-dashes>.md`, images in `color-combination/images/`, row in `color-combination/README.md`. Include a **Palette** list and a **color bar** (see below). |
| "Download all the pictures in this page and extract the color combinations" | One note in `color-combination/` for the whole page: all pictures grouped by room, a table of the color combination per room with approximate hex codes, a color bar, and a few "lessons" (e.g. `oslo-attic-wood-and-colors.md`). |
| Old exposed wood / log walls / "wood board exposed" picture | Append to `oldwood/README.md` as the next numbered picture (`## N. Title`), image `oldwood/images/oldwood-NN-short-description.ext`. All pictures stay in that one note, newest at the bottom. |
| How to treat, repair or finish old wood | `oldwood/log-wall-treatment.md` (or a new how-to note in `oldwood/`, linked from `oldwood/README.md`). |
| A firm kitchen decision ("add a point to the requirement") | `kitchen-plan/requirements.md`, next `## N.`, with `Decided:` date, the detail and **why**, and example pictures if given. Only decided things go here; ideas go in `notes/kitchen/`. |
| A kitchen company | `kitchen-plan/companies.md` (template is in the file's HTML comment). |
| A countertop material verdict | The **"Fits me? (why)"** column of `kitchen-plan/countertop-materials.md`, e.g. `❌ No — can't stand heat`. Use ✅ / ❌ and the owner's reason. |
| A plain link with no picture (video, article, house tour) | `notes/inspiration-links.md`, next `## N.`, in the order added. |
| A new topic (another room, bathroom, flooring…) | A new folder or note following the same pattern (index README with a table, one note per group, `images/` subfolder), and add it to the **Structure** list in the root `README.md`. |

After adding a note or a picture, **update the counts and rows in the matching index table** (`notes/kitchen/README.md`, `color-combination/README.md`), and add any new folder to the root `README.md`.

## Picture entry format

```markdown
## N. Short descriptive title

- Added: YYYY-MM-DD
- Source: Site name — [page title](page URL) (project / designer if known)

<img src="images/<group>-NN-short-description.jpg" alt="..." width="400">

- 3–6 bullets describing what is in the picture: materials, colors, details
```

- **Width:** `width="400"` for portrait/tall pictures, `width="800"` for wide landscape ones (otherwise they look tiny). Two portrait pictures can sit side by side on one line. The owner checked this on a 27" screen and said "good size now". Don't go bigger.
- **Credit every picture:** the page it came from and/or a link to the original image. If unknown (Pinterest), say "original house / photographer not known".
- **File names:** `<group>-NN-short-description.ext`, numbered within the group, lowercase-hyphenated, keeping the original extension.
- When the owner says *why* they love or dislike something, keep their point in a **"Why I love it:"** or **"Why it's not good:"** line, written plainly. Don't make up opinions in their voice. Your own observations go in the description bullets.
- Use the date the entry is added.

## Downloading pictures

- **Keep originals unchanged**: no compression, resizing, re-encoding or filters. The owner noticed colors looked "strange" once and asked if the picture had been compressed. Always get the **full-quality original**, not a proxy or thumbnail:
  - `wsrv.nl/?url=<real-url>&w=…&output=webp` → download the `<real-url>` itself (e.g. `thedesignfiles.wpenginepowered.com/...jpg`).
  - FINN: `images.finncdn.no/dynamic/1600w/...` (largest size).
  - Pinterest: `i.pinimg.com/1200x/...` (or `originals/` if it exists).
  - WordPress sites: drop the `-1024x768` size suffix and `.webp` (e.g. Pluck `...Kitchen-02.jpg.webp` → `...Kitchen-02.jpg`).
  - `kxcdn.com/.../DataImage.ashx/<id>/473/710` → `/0/0` gives the full size.
- Facebook and Instagram need a login, so the download fails. Ask the owner to save the pictures to `~/Downloads/<folder>` and copy them from there.
- A picture pasted straight into the chat may arrive as a reduced-color PNG. Say so and ask for the original file instead of "fixing" it.
- Download into a scratch/temp folder first, check what it is (`file`, image size), and **look at it** before describing it. Use a smaller preview copy for viewing (`sips -Z 1000 in.jpg --out preview.jpg`); never commit the preview.
- For a whole project page: fetch the HTML, collect the project's image URLs in page order, download the originals, make a contact sheet to look at them (ffmpeg: scale+pad each to the same box, then `tile=4x4`), and skip duplicates or collages.

## Reading a color code from a picture

Use `python3 tools/sample_colors.py PICTURE PREVIEW_W name:x:y:size ...` (prints raw and white-balanced hex; positions are in a PREVIEW_W×400 preview, so make a gridded preview first, see the script's help). Or sample an area's average color by hand, e.g. `ffmpeg -i img -vf "crop=W:H:X:Y" -pix_fmt rgb24 -f rawvideo - | <average bytes>`. PIL is not installed; ffmpeg and sips are. Interior photos usually have a **strong warm color grade**, so raw pixels look browner than what the eye reads. Give the raw value, a value adjusted using white grout or white paint as the reference, and a "likely real-life" estimate. Say it's an estimate and suggest checking against real paint and tile samples. If the source page names the paint (e.g. Farrow & Ball), that beats any sampled value.

## Color bar for color notes

Every note in `color-combination/` gets a **color bar** under its palette or table: a row of swatches with name and hex code (the owner asked for this, like a design-tool palette strip). Make it with

```
python3 tools/color_bar.py color-combination/images/<note>-palette.svg "Name=#RRGGBB" "Name=#RRGGBB" ...
```

and embed it as `<img src="images/<note>-palette.svg" alt="Color bar ..." width="1000">` (use a smaller width for fewer colors, e.g. 800 for about 9 swatches). Put a short line under it that the codes are measured from photos and approximate. Use measured colors (see below), not invented ones. Order: woods/neutrals, then warm colors, then cool colors, darkest accents last. Render it to PNG (`sips -s format png in.svg --out preview.png`) and look at it before committing. When a new picture adds a new color to a note, update its bar.

## Searching FINN.no for old houses with exposed log walls

The owner wants listings with **exposed old log walls (tømmer / laft) inside**, built **before 1930**, **enebolig or tomannsbolig**, in **old town areas** (Gamle Oslo, Drammen, Bergen, Trondheim, Arendal, Kongsberg, Drøbak, Sandefjord, Mosjøen, Skien, Lillehammer, Haugesund, Åsgårdstrand…).

- Search: `https://www.finn.no/realestate/homes/search.html?q=<words>` (e.g. `tømmer`, `laftet`, `tømmervegger`, `sjel`, `sveitserstil` + town). Fetch with curl and a normal browser user agent.
- Keep only cards that say Enebolig or Tomannsbolig. On each ad (`ad.html?finnkode=N`), read `Byggeår` and look for "tømmer"/"laft" in the text.
- **Look at the photos.** The text alone isn't enough: many "tømmerhus" are fully panelled inside. Collect the ad's image URLs, make contact sheets of the thumbnails, and recommend only ads where bare logs are visible.
- Give each result: address, finnkode link, year built, type, price, and which photos show the logs. Sold listings can't be searched.
- When the owner then says "add this one" with a FINN image URL, add it to `oldwood/README.md` with the address and finnkode as the source.

## Commit and push

After **every** change: `git add` the changed files, commit with a short message like `Kitchen: add …` / `Oldwood: add picture N, …` / `Color combination: …`, and `git push`. Remote: `origin`, branch `main`. Don't leave changes uncommitted.

## Reply style

Short. Say what was added, in which note, the picture's number, and anything you had to choose (a new color name, which picture you skipped and why, a picture you upgraded to full size). Ask only when the right place is really unclear, and propose where you'd put it.

## The owner's taste (useful context)

- Loves: warm wood **combined with color** (terracotta, cobalt blue, olive/sage green, dusty retro pink); raw brick; green plants; black accents; vintage and collected things; tiled islands; glossy stacked tiles; old exposed log walls with drev visible; old wallpaper next to bare wood.
- Dislikes: **too much wood** with nothing to rest the eye; a **plain white countertop on wood cabinets**; countertops that can't take heat (laminate, solid laminate, wood).
- Decided: wall shelves in the kitchen line up with the cooker hood.
