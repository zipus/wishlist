# Wishlist de Adrià

`index.html` es la página, sin dependencias ni servicios externos. Edita `regalos.tsv`, ejecuta `python3 build.py` y sube el HTML regenerado. También se puede editar el HTML directamente si no se usa el generador.

Formato: categoría | título | detalle | precio inferior | precio superior | URL | etiqueta opcional (`true` = fácil, `check` = consultar antes). Precios orientativos, sin portes. Si no hay rango fiable, dejarlo vacío.

GitHub Pages: Settings → Pages → Build and deployment → Deploy from a branch → main → /(root) → Save. La página es pública y comunica a los buscadores que no la indexen, pero esto no es un control de acceso.
