# Dombroski Geoscience website

Source for dgeosci.com, which runs on GitHub Pages.

- **Contact form:** messages go to the Formspree form set as `FORM_ADDRESS` at the top of `site.js`. If that is ever empty, the form opens the visitor's own email app.
- **Words on the pages:** edit `_build/build.py`, then run `python3 _build/build.py`. It writes every page, so don't edit the `index.html` files by hand. It needs Python 3 with Pillow.
- **Look:** `style.css`. Pictures are in `img/`, fonts and their licenses in `fonts/`.

The `CNAME` file sets the site's address (www.dgeosci.com). Keep it in place.
