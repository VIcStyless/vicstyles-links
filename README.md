# VicStyles · enlaces

Mi página de enlaces: **https://vicstyles-links.fly.dev**

Una página estática (HTML + CSS, sin dependencias) servida con nginx en [Fly.io](https://fly.io).

```
site/        la página (index.html, avatar.png, nebulix.png)
nginx.conf   servidor y cabeceras de seguridad
Dockerfile   imagen nginx:alpine
fly.toml     app de Fly (se apaga sola cuando nadie la visita)
```

Para publicar cambios: `fly deploy`.
