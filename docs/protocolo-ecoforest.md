# Protocolo provisional
Hipótesis derivadas de otros modelos, no verificadas en la Cantina Nova objetivo.

- Endpoint candidato: HTTPS puerto 8000, `/recepcion_datos_4.cgi`.
- Autenticación candidata: HTTP Basic.
- POST con `idOperacion`; respuesta posiblemente texto clave=valor.
- 1002: consulta de estado candidata.
- 1079: consulta de alarmas candidata.
- 1013: control on/off candidato; no ejecutar hasta validar documentación y condiciones seguras.

Pendientes: TLS, campos hidráulicos, programación semanal, modos verano/invierno, configuración de red y códigos de error.
