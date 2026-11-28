# vicstyles · enlaces

Mi página de enlaces: **https://vicstyles-links.fly.dev**

Recreación de mi antigua página de guns.lol, hecha a mano: «click to enter», fondo animado, tarjeta de cristal con
inclinación 3D, nombre con glitch, bio escrita a máquina, todas mis redes y una lista de canciones con el reproductor de YouTube.

```
template.html  la página (los iconos se escriben como {{icon:nombre}})
build.py       genera site/index.html insertando los iconos de icons/
icons/         iconos de Simple Icons (CC0)
site/          lo que se publica: index.html e imágenes
extra/         recursos que no se publican (avatar antiguo)
nginx.conf     servidor y cabeceras de seguridad
Dockerfile     imagen nginx:alpine
fly.toml       app de Fly (se apaga sola cuando nadie la visita)
```

Para publicar cambios: edita `template.html`, ejecuta `python3 build.py` y luego `fly deploy`.

Créditos: la música se reproduce con el reproductor oficial de YouTube («RITMO DO AMOR» de Mc Gw y «Party Funk (Slowed)» de Young Madz); no se aloja ningún audio aquí. Iconos de
[Simple Icons](https://simpleicons.org) (CC0). Fuente Satoshi de [Fontshare](https://www.fontshare.com).
