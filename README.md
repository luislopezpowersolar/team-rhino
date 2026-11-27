# Team Rhino — Leads y Calendario

App de leads, calendario y ventas de la oficina de Moca (Power Solar).

- `public/index.html`: la app completa (un solo archivo)
- `database.rules.json`: reglas de seguridad de la base de datos
- `firebase.json` / `.firebaserc`: hosting en Firebase (proyecto `team-rhino-e3495`)

## Entrar
Login con Google. Solo entran los correos que el admin añade en **Resumen → Estructura del equipo → Editar persona → Correo de Google**.

## Versión de prueba
Los links de vista previa de Firebase (llevan `--` en la dirección) o la dirección con `?prueba` al final usan datos separados (`/prueba`). La app muestra una franja naranja cuando estás en prueba.

## Publicar (desde la PC)
```
npx firebase-tools login
npx firebase-tools deploy --only database          # reglas
npx firebase-tools hosting:channel:deploy prueba   # versión de prueba
npx firebase-tools deploy --only hosting           # versión real
```

## Nunca subir al repo
Los archivos exportados con datos de clientes (`leads_power_solar_*.json`). Ya están en `.gitignore`.
