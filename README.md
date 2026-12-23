# ryanbourke.github.io

Static site (GitHub Pages, no build on the server). Edit sources, then run the generator:

    python3 src/build.py      # needs Pillow (for cover resizing)

- Copy (EN + FR): `src/content.py`
- Album covers: drop into `src/albums/` named `ARTIST - TITLE [ROLE • ROLE].jpg` — the
  filename is the data (artist, title, Ryan's roles). French role names: `ROLE_FR` in `src/build.py`.
- Film posters: `src/films/NAME_Poster.jpg`
- Photos: `src/photos/studio.jpg` (About page + social preview), `forest.jpg` (footer)
- Styles/behaviour: `assets/css/site.css`, `assets/js/site.js`

Typeface: Distro Bold (Apostrophic Lab, freeware — free redistribution, no sale).
