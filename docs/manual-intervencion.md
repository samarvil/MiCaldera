# Manual de intervención — Ecoforest Cantina Nova 24 kW

Guía provisional para electrónica original de 2015. No sustituye el manual de la revisión concreta ni la puesta en marcha por un técnico autorizado. La instalación combina radiadores, ACS de pellets y calentador de gas alternativo mediante llave manual.

## 1. Preparación
- [ ] Portátil, móvil Android, repetidor TL-WA860RE, cable RJ45 y manual correspondiente.
- [ ] Disponer de acceso autorizado al router y a la interfaz de la caldera.
- [ ] Preparar registro privado de fotografías, valores originales y alarmas. No subir credenciales, números de serie, HAR ni fotografías identificativas al repositorio público.
- [ ] Preguntar qué problemas han observado, cuándo comenzaron y cuándo fue el último mantenimiento.

## 2. Inspección inicial (15–30 min)
Con la máquina fría y sin desmontar carcasas:
- [ ] Identificar radiadores, termostato, depósitos y sus etiquetas, tuberías visibles, bombas y llave de selección de ACS.
- [ ] Fotografiar posiciones habituales de la llave sin accionarla para investigar.
- [ ] Registrar presión indicada, fugas visibles, ventilación, mantenimiento de chimenea y existencia de detector de CO.
- [ ] Solicitar documentación de puesta en marcha y revisiones.
Si hay olor a gas, humo, alarma de CO, fuga importante o indicios de sobrecalentamiento, suspender la intervención y solicitar asistencia. Ante alarma de CO o gas, salir y llamar desde el exterior a emergencias si procede.

## 3. Inventario de configuración (20–30 min)
- [ ] Apagar por el procedimiento normal y esperar a que finalice el ciclo de apagado; no cortar la alimentación durante dicho ciclo.
- [ ] Conectar al AP original. Consultar puerta de enlace mediante ipconfig en Windows. 192.168.3.1 es una dirección candidata, no confirmada.
- [ ] Acceder con las credenciales de la etiqueta según el manual de la revisión concreta.
- [ ] Registrar versión de firmware y teclado, pantallas y menús de usuario.
- [ ] Consultar alarmas activas e históricas antes de reconocerlas o borrarlas.

| Dato | Valor original | Observaciones |
|---|---|---|
| Firmware / teclado | | |
| Esquema hidráulico visible | | |
| Modo de funcionamiento | | |
| Consigna calefacción / ACS | | |
| Temperaturas disponibles | | |
| Presión indicada | | |
| Termostato y demanda | | |
| Estado de bombas | | |
| Fecha, hora y horarios | | |
| Alarmas y horas de servicio | | |
| Modo de red | | |

No entrar en menús protegidos ni restaurar valores de fábrica. No actualizar firmware.

## 4. Diagnóstico de las paradas
- [ ] Anotar código exacto, mensaje, frecuencia y circunstancias de cada parada.
- [ ] Distinguir parada normal por consigna, aviso de mantenimiento y bloqueo por alarma.
- [ ] Consultar significado en el manual correspondiente al firmware.
- [ ] Revisar únicamente elementos de limpieza accesibles al usuario, con la máquina fría y siguiendo el manual.
- [ ] Registrar pellet empleado y fecha de limpieza profesional.
No provocar una parada, forzar mecanismos ni anular alarmas. Si las paradas son recurrentes, solicitar revisión de combustión, tiro, juntas y limpieza automática al SAT.

## 5. Validación térmica e hidráulica
Comparar el inventario con docs/instalacion-hidraulica.md. El técnico debe validar esquema, sondas, bombas, válvulas, expansión, protecciones, retorno, combustión y configuración de ACS, incluida la compatibilidad con el calentador de gas. No modificar estos parámetros ni la llave para experimentar. No reducir temperaturas sanitarias ni alterar ciclos higiénicos.

## 6. Red doméstica (30–45 min)
- [ ] Configurar el repetidor en la red de 2,4 GHz siguiendo su manual. Colocarlo donde reciba señal suficiente del router y alcance la caldera.
- [ ] Comprobar desde el portátil que el repetidor permite acceder a la red local; evitar red de invitados aislada.
- [ ] Antes de cambiar la red de la caldera, identificar el procedimiento documentado para recuperar su AP sin restablecer toda la máquina.
- [ ] Con la caldera apagada normalmente, comprobar si existe RJ45 accesible al usuario. Si existe y el manual lo permite, probar conexión Ethernet al repetidor; en caso contrario, utilizar WiFi.
- [ ] Seleccionar el modo de red que documente el firmware. Para WiFi introducir SSID y contraseña, probar antes de guardar si existe esa opción. WPA2-AES es una opción candidata si es compatible; no degradar la seguridad de toda la red.
- [ ] Localizar la IP en la lista DHCP del router y comprobar acceso web desde la red doméstica.
- [ ] Reservar IP por DHCP si el router lo permite.
- [ ] Comprobar reconexión reiniciando únicamente el repetidor cuando la caldera esté en situación segura.
No abrir puertos a Internet ni desactivar protecciones TLS globalmente. Si falla, recuperar el AP por el procedimiento confirmado y dejar el equipo en su estado previo.

## 7. Configuración de usuario
- [ ] Acordar horarios y preferencias con los propietarios.
- [ ] Revisar fecha, hora y programación existente.
- [ ] Modificar solo opciones de usuario documentadas, una cada vez, anotando valor anterior y nuevo.
- [ ] Mantener consignas térmicas existentes hasta validar la instalación.
- [ ] No activar modo visitas, verano o solo calefacción hasta confirmar que son compatibles con la hidráulica y el uso de gas.

## 8. Captura para MiCaldera
- [ ] Abrir herramientas de desarrollador del navegador, pestaña Network.
- [ ] Registrar peticiones de lectura al consultar estado, temperaturas, alarmas, modos y horarios.
- [ ] Identificar URL, método, autenticación, formato de respuesta y versión; separar hechos de hipótesis.
- [ ] Guardar capturas originales localmente y preparar muestras anonimizadas.
- [ ] Solo registrar escrituras derivadas de cambios normales de usuario acordados y documentados; no enviar comandos experimentales.
- [ ] No automatizar arranques, reintentos ni reconocimiento de alarmas.

## 9. Verificación y entrega
- [ ] Acceso desde Android y portátil por red doméstica.
- [ ] Reconexión del repetidor y reserva DHCP comprobadas.
- [ ] Horarios y valores originales/nuevos registrados.
- [ ] Si no hay indicios de avería y procede según el manual, observar un ciclo normal supervisado de calefacción y apagado; no forzar demanda ni encendido.
- [ ] Explicar a propietarios el acceso habitual y recuperación de red.
- [ ] Entregar lista de incidencias pendientes al SAT.

| Cambio | Antes | Después | Prueba / resultado |
|---|---|---|---|
| | | | |

Duración orientativa: 2–4 horas, sin incluir revisión profesional ni reparaciones. Prioridad: seguridad, diagnóstico, red y finalmente captura de protocolo. Si no se identifica el firmware o la recuperación de red, aplazar los cambios correspondientes.
