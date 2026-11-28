# vicstyles · enlaces

Mi página de enlaces: **https://vicstyles-links.fly.dev**

Recreación de mi antigua página de guns.lol, hecha a mano: «click to enter», fondo animado, tarjeta de cristal con
inclinación 3D, nombre con glitch, bio escrita a máquina, todas mis redes y un reproductor de música propio.
En inglés por defecto, con botón (o tecla L) para pasar a español.

```
template.html  la página (los iconos se escriben como {{icon:nombre}})
build.py       genera site/index.html insertando los iconos de icons/
icons/         iconos de Simple Icons (CC0)
site/          lo que se publica: index.html e imágenes (avatar.webp/nebulix.webp en la página; los .png para
               la vista previa al compartir, el favicon y el icono de iPhone)
extra/         recursos que no se publican (avatar antiguo, versión anterior de la plantilla)
nginx.conf     servidor y cabeceras de seguridad
Dockerfile     imagen nginx:alpine
fly.toml       app de Fly (se apaga sola cuando nadie la visita)
```

Para publicar cambios: edita `template.html`, ejecuta `python3 build.py` y luego `fly deploy`.

Créditos: la música suena desde los vídeos oficiales de YouTube (la portada cuadrada del reproductor es el vídeo) («RITMO DO AMOR» de Mc Gw y «Party Funk (Slowed)» de Young Madz); no se aloja ningún audio aquí. Iconos de
[Simple Icons](https://simpleicons.org) (CC0). Fuente Satoshi de [Fontshare](https://www.fontshare.com).
