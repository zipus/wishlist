# Wishlist de Adrià

Sitio estático publicado desde `main` en GitHub Pages. Para editarlo, cambia `regalos.tsv` y, si hace falta, `metadata.tsv`. Ejecuta `python3 build.py` y confirma también el HTML regenerado en el mismo commit.

Formato de `regalos.tsv`: categoría | título | detalle | precio inferior | precio superior | enlace | etiqueta (`true`, `check` o `owned`) | ISBN | alternativas. Cada alternativa es `Tienda~https://…`; puedes separar varias con punto y coma. Si el precio no está confirmado, deja ambos campos vacíos. Los rangos no incluyen portes. La categoría «Ya tengo» no ofrece compras y queda fuera de los filtros.

Formato de `metadata.tsv`: título exacto | ISBN | alternativas | URL de la imagen | pie de foto opcional. Las portadas y fotos son enlaces a imágenes de referencia de editoriales, librerías u otras fichas. Para cambiar estilo o filtros, edita `template.html`.

La página es pública y pide a los buscadores que no la indexen; esto no es un control de acceso.

La vista «Tabla» se genera en `wishlist-view.js` a partir de las tarjetas. No hay un segundo catálogo que editar. Ambas vistas usan el mismo filtro; la tabla permite ordenar por categoría, nombre o precio mínimo.
