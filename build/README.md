# Panel de propiedades

- Las propiedades viven en `content/properties/*.json` y se editan desde Pages CMS (https://app.pagescms.org), configurado en `.pages.yml`.
- Las fotos subidas desde el panel van a `img/uploads/`.
- En cada cambio, `.github/workflows/deploy.yml` ejecuta `build/build_site.py` (genera `/v2/` y sus fichas), optimiza las fotos subidas (`build/optimize.py`) y publica en GitHub Pages.
- Zonas del mapa: diccionario `ZONES` en `build/props.py`.
- Para probar en local: `python3 build/build_site.py`.
