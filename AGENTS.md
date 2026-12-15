# Instrucciones de desarrollo
- Android nativo: Kotlin, Jetpack Compose y cliente HTTP local; arquitectura propuesta, aún no implementada.
- Separar transporte, protocolo, dominio e interfaz. Usar simulador por defecto.
- No ejecutar comandos de escritura no verificados ni modificar combustión, protecciones o alarmas.
- No almacenar credenciales, números de serie, IP privadas reales ni capturas HAR sin anonimizar en Git.
- No desactivar globalmente la validación TLS; estudiar confianza explícita del certificado local.
- Distinguir hipótesis, documentación y pruebas reales. No afirmar compatibilidad sin evidencia.
- Confirmar estado real después de cada orden; no reintentar automáticamente órdenes de encendido.
