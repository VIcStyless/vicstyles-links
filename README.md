# vicstyles · enlaces

Mi página de enlaces: **https://vicstyles-links.fly.dev**

Recreación de mi antigua página de guns.lol, hecha a mano: «click to enter», fondo animado, tarjeta de cristal con
inclinación 3D, nombre con glitch, bio escrita a máquina, todas mis redes y un reproductor de música.

```
template.html  la página (los iconos se escriben como {{icon:nombre}})
build.py       genera site/index.html insertando los iconos de icons/
icons/         iconos de Simple Icons (CC0)
site/          lo que se publica: index.html, imágenes y música
extra/         recursos que no se publican (avatar antiguo)
nginx.conf     servidor y cabeceras de seguridad
Dockerfile     imagen nginx:alpine
fly.toml       app de Fly (se apaga sola cuando nadie la visita)
```

Para publicar cambios: edita `template.html`, ejecuta `python3 build.py` y luego `fly deploy`.

Créditos: música «FAVELA» de MXZI y Deno [NCS Release] (https://ncs.io), usada con atribución. Iconos de
[Simple Icons](https://simpleicons.org) (CC0). Fuente Satoshi de [Fontshare](https://www.fontshare.com).
