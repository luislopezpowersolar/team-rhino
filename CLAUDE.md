# Team Rhino — contexto para Claude Code

Habla siempre en español de Puerto Rico. El dueño es Luis Ángel López (consultor de Power Solar, admin de la app). Trabaja desde iPad y desde una PC con Windows. No es programador: explica en lenguaje simple, dale comandos exactos y confirma antes de cambios que no se pueden deshacer.

## Qué es
App de leads, calendario y ventas de la oficina de Moca de Power Solar (Team Rhino, gerente Isaac Soto). Un solo archivo: `public/index.html` (HTML + CSS + JS sin build). Firebase Realtime Database + Firebase Auth (Google) + Firebase Hosting, proyecto `team-rhino-e3495`.

- Link real: https://team-rhino-e3495.web.app
- Versión de prueba: https://team-rhino-e3495.web.app/?prueba (franja naranja; datos en `/prueba`, separados de los reales en `/leadsapp`)
- Link viejo (de Isaac, otro Firebase): moca-calendario.netlify.app. Sigue en uso hasta el lanzamiento.

## Publicar
Desde la PC (PowerShell), en `C:\Users\XCIX\team-rhino`:
```
git pull
firebase deploy
```
Nunca correr `firebase init` (sobrescribe la configuración).

## Datos (`ROOT` = `leadsapp` o `prueba`)
- `leads/{uid}/{id}`: nombre, telefono, pueblo, coords ("lat,lng", para el GPS), fuente, estado (nuevo, nocontesta, contactado, cita, orientado, pensando, vendido, perdido), nota, ts, estTs (cuándo cambió el estado; de ahí cuenta el seguimiento 1-3-7-14), seg ({1,3,7,14}: cuándo se envió cada seguimiento)
- `events/{uid}/{id}`: tipo (orientacion, visita, venta), fecha `YYYY-MM-DD`, hora, persona, telefono, estado (agendada, realizada, cancelada), aprob (''/aprobado/declinado), producto (sistema, placa, bateria, ecoflow), epc, fuente, pueblo, leadId, dir (dirección), coords ("lat,lng"; si falta usa la del lead), instal (fecha de instalación), rec ({d1, h2, firma, inst}: recordatorios y referidos ya enviados)
- `goals/{uid | team:uid}/{YYYY-MM}`: metaMes ($ comisión), metaEpc, ventasObj (texto), principal, accion
- `config/levels/{uid}`: novata | experto
- `people/{id}`: name, titulo (gerente, sublider, prosp_sublider, prosp_lider, consultor), parent, teamName, adminOf, email, tel (sale en el mensaje de referidos)
- `access/{email con . → ,}`: id de persona. `admins/{email}`: true
- Los archivos exportados (`leads_power_solar_*.json`) tienen datos de clientes. Nunca subirlos al repo.

## Reglas de negocio
- EPC = costo total de la venta. Comisión configurable por el admin en Equipo → Ajustes de comisión (`ROOT/config/comision` = { tramos: [{desde, novata, experto}], eco, bono }); cada venta usa el tramo de su fecha (`rateFor`, `tramoFor`). Valores actuales: 5% novata / 6% experto (siempre; el cambio a 4%/5% se canceló), EcoFlow 9%, bono D2D $250. Danosa = igual que solar.
- Bono D2D: $250 al consultor por cada venta válida con fuente D2D (desde siempre, `bonoFor`). Ventas viejas sin fuente no lo cuentan hasta que se les ponga la fuente.
- Venta válida: tipo venta, no cancelada, no declinada (las "agendada" cuentan, así lo hacía la app original).
- Un equipo = líder + quien le reporta directo. El EPC de una persona cuenta para su equipo y el de su líder directo, no más arriba. El gerente ve todo.
- Admin (Luis, `luislopezpowersolar@gmail.com`) ve toda la oficina y da acceso poniendo el Gmail de cada persona en Resumen → Estructura → Editar.
- Estructura actual: Isaac (gerente, Team Rhino) → Wilson Ramírez (sub-líder, Juice by Gang) → José "Chelo" Taveras (sub-líder, Jukeo Power) → Luis y otros.

## Seguridad
`database.rules.json` se genera con `python tools/make_rules.py luislopezpowersolar@gmail.com > database.rules.json`. No editarlo a mano. Limitación conocida: cualquier miembro autorizado puede leer toda la oficina (las escrituras sí están limitadas por jerarquía). Arreglarlo requiere reorganizar los datos por persona.

## Plan (acordado con Luis, nov 2026)
1. Base: login Google, reglas, prueba, mudanza de datos. HECHO. Falta: poner el Gmail de cada persona y lanzar en el link real (importar el .json en `/leadsapp`).
3. Dashboard en Resumen: metas, embudo, fuente/pueblo, Solar vs EcoFlow, tendencia semanal, ranking (solo cierres), filtros, Excel. HECHO, en revisión.
2. Día a día: HECHO, en revisión en `?prueba`. Pestaña ☀️ Hoy, mensajes en el objeto `MSG` de `index.html` (aprobados por Luis, de tú; referido: hasta $300 por sistema solar). Pestaña 👥 Equipo separada de Resumen. Pedido original: pantalla "Hoy" (citas en orden con botón de Google Maps, lista "Hoy toca enviar"), calendario en el teléfono (.ics, alerta 1 hora antes), botones de WhatsApp con mensaje listo (wa.me, gratis): recordatorio 24h y 2h, seguimiento 1-3-7-14 días para leads "Lo va a pensar"/"No contestó", referidos el día de la firma y de la instalación. Escribir los mensajes con Luis antes de construir.
4. Email diario 7:30am a cada consultor (GitHub Actions + Gmail).
5. Zoho: fuera por ahora.

Presupuesto: $0.

## Google Calendar (pestaña ☀️ Hoy, solo admin)
- Botón "Conectar Google Calendar" (funciones `gc*` en `index.html`). Copia `ROOT/events/{ME}` al calendario de Google "Citas Power Solar" ("Citas Power Solar (prueba)" en `?prueba`); lo busca por nombre (`calendarList`) y guarda su id en `localStorage gc_cal_{ROOT}`.
- Cada evento lleva `TR:{uid}/{id}` al final de la descripción y `extendedProperties.private` {trId, h}. Cada cambio en los datos lee el calendario completo y lo iguala (crear, actualizar si cambió el hash, borrar lo que ya no existe; más de 10 borrados juntos solo con el botón Sincronizar). Canceladas/declinadas en gris con "✗" al principio.
- Permiso: `reauthenticateWithPopup` de Firebase con los scopes `calendar.events` y `calendar.calendarlist.readonly`. App no verificada por Google (no hace falta para pocos usuarios: sale el aviso "Google no verificó esta app" → Configuración avanzada → Ir). El token dura 1 hora; después hay que tocar el botón otra vez.
- `GC_LIVE = true` (aprobado por Luis el 20 dic 2026): sale en el link real y en `?prueba`.
- Las 88 citas de Luis hasta el 20 dic 2026 se copiaron a mano a "Citas Power Solar" con la misma marca TR, así que la app las adopta sin duplicar.

## Mapa D2D (`public/d2d/index.html`)
- Vive en el mismo Firebase, datos en `ROOT/d2d/` (duos, areas, rutas, parking, parkingHistory, checkins, historialDias, puertas, pizarra, diaInicio). Usa el mismo login de Google y el mismo `access`.
- Puerta con contestó = sí e interés = Interesado → crea lead en `ROOT/leads/{asignado}` con fuente D2D, `puertaId`, lat/lng y link de Google Maps en la nota. Asignado por defecto = quien usa el mapa; se puede escoger otro consultor. Si el teléfono ya existe en el calendario, se enlaza en vez de duplicar.
- El pin toma el color/ícono del estado del lead en el calendario (cita, orientado, vendido, perdido).
- Admin: botón "Importar mapa viejo" (JSON exportado de `power-solar-moca-d2d`); las puertas interesadas viejas se asignan a Luis.
- La página de promotores (`promotores.html`) NO se sube; se quiere conectar con el formulario de Zoho (forms.zohopublic.com/powersolar/form/PuertaaPuertaIsaac/...) con llenado por link: `zohoUrl()` en d2d usa los nombres internos (Dropdown6 fuente, SingleLine1 nombre, SingleLine3 apellidos, SingleLine teléfono, Email, Dropdown casa propia Si/No, Dropdown1 techo Si/No, Number LUMA, Address_AddressLine1, Address_City, Dropdown3 promotor, Dropdown5 tipo, Dropdown4 cita Si/No, MultiLine notas). La fecha/hora (SingleLine2 + selectores) se escoge a mano.
- Puertas se guardan una por una en `ROOT/d2d/puertasById/{id}` con cola local (`localStorage d2d_outbox_*`) para cuando no hay señal. El arreglo viejo `d2d/puertas` se migra solo.
- El estado del lead para los pins va en `ROOT/d2dstatus/{puertaId}` (lo escribe el calendario al guardar un lead con `puertaId`). Los promotores NO pueden leer el calendario.
- Citas de promotor: evento en `ROOT/events/{consultor}` con `porConfirmar: true`, `promotor`, `puertaId`; estado espejo en `ROOT/d2dcita/{puertaId}` (por_confirmar / confirmada / reprogramada / cancelada) que escribe el calendario al guardar el evento.
- Lead del calendario con coordenadas (cualquier fuente) → puerta `puerta_cal_{leadId}` en el mapa con `origen: 'calendario'` (`syncLeadDoor`); no cuenta como puerta tocada (conteos, embudo, número del día, calor).
- El mensaje de WhatsApp de la puerta dice "🚪 Puerta #N del día" (`puertaNumDelDia`).
- Privacidad de leads en el mapa (`verCompleto`): completo para promotor que lo registró, consultor asignado, su líder directo (o el equipo que administra), gerente, lider_prom y admin. Los demás ven solo nombre, interés, coordenadas y nota. "Mis Leads" usa la misma regla. Es privacidad de pantalla, no de base de datos.
- Pines (`ROOT/d2d/pines/{id}`: lat, lng, nombre, nota, duoId, dia `YYYY-MM-DD`, por, ts): se crean con el botón 📌 Pin, dejando presionado el mapa (solo en modo "Ver") o desde coordenadas buscadas. Vencen a las 12am de PR al terminar su `dia`. Los borra quien lo creó, líderes o admin (regla de pantalla).
- Cierre automático (`cierreAutomatico`): a las 12am de PR, sin servidor; lo hace el primer teléfono en línea con el mapa abierto, con `runTransaction` en `diaInicio` para que solo gane uno. Crea un registro `dia_auto_YYYY-MM-DD` por cada día que quedó abierto. "Hoy" (`puertasHoyList`) nunca pasa de un día calendario.
- `checkins` e `historialDias` no tienen límite y se guardan/borran uno por uno (`checkinKeys`/`histKeys`); no volver a reescribir la lista entera.
- Puertas agrupadas al alejar: Leaflet.markercluster 1.5.3 va DENTRO del archivo. Sueltas desde zoom 17. Borde verde = hay interesados adentro.
- Las secciones del panel se abren/cierran (`localStorage d2d_panel`). La pestaña "Añadir Lead" se quitó; el formulario de Zoho en blanco está al final del panel.
- Registrar puerta: "¿Contestaron?" sale en No y sin más campos; al tocar Sí salen nombre, teléfono, interés, duo y nota (`showIf` y tipo `opciones` en `openModal`). Las puertas en No usan el último duo escogido ese día en ese aparato (`localStorage d2d_ultimo_duo`).
- En pantallas de más de 900px, la pestañita naranja (`#panelHandle`) esconde el panel; cada aparato lo recuerda (`localStorage d2d_sinpanel`).
- Zonas (sin emojis, pedido de Luis) (`btnZonas`, funciones `zn*`): reparte un territorio entre N promotores (una zona por promotor; el consultor solo apoya). Cuenta casas por el color exacto de edificio (217,208,201) en las imágenes de OpenStreetMap zoom 17 y reparte por TIEMPO (puertas por hora + tramos entre casas), siguiendo calles. Sin IA ni servicios pagados. Overpass se probó (dic 2026) y falla: no depender de él. Si OSM cambia sus colores, ajustar `znCasas` y `znTerreno`.
- Zonas guardadas: `ROOT/d2d/territorios/{zona_*}` con `sug: true`, dia, color, promotor, consultor, casas, min, inicio. Vencen a las 12am de su `dia`; los territorios normales no vencen.
- Roles solo-mapa: `promotor` y `lider_prom` (Marcelino). Si entran al calendario, los manda al mapa.

## Orientación (`public/orientacion/`) y presentación (`public/presentacion/`)
- Orientación tiene dos modos (clases en `<html>`, `localStorage ori_modo`, `?modo=presencial` lo activa). `solo-online` = nunca sale frente al cliente (crédito, plazo, Guardadas). `tras-aprobar` = sale solo con el candado abierto (pago, proyección, Propuesta). El Tier no puede salir en Presencial.
- Presencial son 3 pantallas (`#pres`: Tu consumo, Tu sistema, Mírate esto) y una cuarta con el pago cuando se abre el candado. No tiene datos propios: usa los mismos campos de Online (`pintaPres` se llama desde `calcular()`); las facturas, A/C, medición neta y ajustes se mudan de sitio (`montaPres`, `abreHoja`). En Mírate esto cada costo se revela al tocarlo.
- Tabla LUMA y Power Financial (`#tb`): botón Tabla en Mírate esto, se escribe con el S Pen (`localStorage ori_tabla`; trazos en unidades fijas para que al girar no cambien de tamaño). Se borra con Nueva, Guardar o al abrir una copia. Lo que Luis escribe a mano no se pone impreso (pedido suyo).
- Borrador (`ori_borrador`): en Presencial la hoja vuelve sola donde estaba si la app se cierra (6 horas).
- Costos del kilovatio por defecto: 25¢ pasado, 34¢ presente, 40¢ futuro (Online y Presencial).
- Candado: botones 1, 2, 3 (Tier, sin decir la palabra) = pago de la lista para las placas y baterías diseñadas (`pagoLista`), o el pago escrito a mano. Al cambiar la lista de precios: `PRECIOS_SOLO`, `PRECIOS_BAT` y `PRECIOS_MES`.
- `aprobado` {pago, years, sistema, lista} = pago que aprobó Power Financial (o estimado de la lista si trae `lista`); sustituye al de la lista y se borra si cambian las placas o baterías.
- Las dos abren sin señal con su propio `sw.js`. Si cambia un archivo de `presentacion/` o de `orientacion/lib/`, subir `VERSION` en ese `sw.js`.

## Plan D2D (acordado nov 2026)
1. Guardado puerta por puerta + sin señal + seguridad de promotores. HECHO (en prueba).
2. HECHO (en prueba): formulario de la puerta igual al de Zoho (calificación opcional: casa propia, techo cemento, LUMA $, dirección automática por OpenStreetMap, pueblo, tipo de orientación: Sistema Solar / Danosa / Sistema Solar & Danosa / EcoFlow, cita coordinada sí/no + fecha y hora). Nota 1–10: casa propia +3, techo cemento +2, LUMA >150 +3 / 100–150 +2 / <100 +1, cita +2. Botón copiar a Zoho.
3. HECHO (en prueba). Cita en la puerta: "Cita por confirmar · 🚪 promotor" en el calendario del consultor; 4 horas sin confirmar → rojo para consultor y Marcelino; el promotor solo ve confirmada/reprogramada; WhatsApp de confirmación al cliente.
4. HECHO (en prueba; `knockState` en d2d). Volver a tocar: "No contestó" a los 3 días, máximo 3 intentos. No tocar: No interesado 90 días, LUMA Lover 60, otra empresa 180, ya tiene PS siempre (referido).
5. HECHO (en prueba; `renderEmbudo` en d2d, usa d2dstatus/d2dcita). Embudo puerta→venta por promotor/duo/área/día/hora. 6. HECHO (en prueba): territorios en `ROOT/d2d/territorios/{id}` {nombre, duoId, points} (dibujan admin, gerente y lider_prom; avisa si se solapan); mapa de calor por cuadros de ~250 m (interesados, ventas, tocadas 30 días). 7. Entrada GPS, horas, ranking.
- Venta acreditada al promotor que registró la puerta y al consultor. Solo conteos, sin dinero para promotores.
- Meta: que los promotores dejen SalesRabbit cuando estén 1–3. Sin importar historial de SalesRabbit.
- Link viejo: estrategiapuertapuerta.netlify.app, sigue en uso hasta el lanzamiento.

## Cómo trabajar
- Hacer cambios primero para la versión de prueba y pedirle a Luis que pruebe en `?prueba`.
- Mantener el archivo único y sin dependencias externas (excepto Firebase, SheetJS para el Excel y jsPDF para el PDF del cierre en `llamadas`).
- Probar la sintaxis de los scripts antes de hacer commit.
