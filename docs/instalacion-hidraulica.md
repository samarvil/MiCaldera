# Instalación hidráulica — Cantina Nova 24 kW

## 1. Información comunicada por los propietarios
- Caldera Ecoforest Cantina Nova 24 kW, de 2015, electrónica original según información familiar.
- Calefacción por radiadores.
- Producción de ACS mediante pellets en uso habitual.
- Calentador de gas alternativo cuando aumenta la demanda de agua caliente.
- Selección de la fuente de ACS mediante una llave de paso manual.
- Caldera situada en una estancia tipo garaje en planta inferior.
- Problemas de funcionamiento desde la instalación y paradas asociadas por la familia a la falta de limpieza diaria; causa no diagnosticada.

Datos comunicados, pendientes de inspección física. No se conoce el esquema de tuberías ni la configuración exacta.

## 2. Esquema funcional hipotético
```
Ecoforest ── circuito de calefacción ── radiadores
    │
    └── producción ACS (sistema por identificar) ──┐
                                                  ├── selección manual (?) ── grifos
Calentador de gas ────────────────────────────────┘
```
Representación conceptual, NO plano de montaje. No confirma la ubicación ni tipo de válvula, conexiones, retornos o dispositivos antirretorno.

## 3. Identificación de elementos
| Elemento | Estado | Dato a recoger |
|---|---|---|
| Radiadores | Comunicados | Zonas, válvulas, termostato |
| Acumulador ACS | Desconocido | Modelo, litros, sonda |
| Depósito de inercia | Desconocido | Modelo, litros, conexiones |
| Depósito combinado | Desconocido | Etiqueta y función |
| Calentador de gas | Comunicado | Modelo y tipo |
| Llave manual | Comunicada | Ubicación y función documentada |
| Bombas / válvulas motorizadas | Desconocido | Identificación visual |
| Termostato ambiente | Desconocido | Modelo y conexión |
| Esquema electrónico | Desconocido | Valor visible y firmware |
| Protecciones hidráulicas | Pendiente SAT | Validación profesional |

Un depósito de inercia almacena calor en agua del circuito cerrado de calefacción; un acumulador ACS almacena agua sanitaria. Pueden parecer similares. Identificar por etiqueta, documentación y conexiones visibles, sin desmontar ni accionar válvulas.

## 4. Situaciones de uso
| Situación | Calefacción | Fuente ACS | Estado |
|---|---|---|---|
| Invierno habitual | Pellets | Pellets | Uso general comunicado |
| Invierno con visitas | Pellets si hay demanda | Gas | Fuente ACS comunicada |
| Verano habitual | Sin demanda de calefacción | Por confirmar | Hipótesis |
| Verano con visitas | Sin demanda de calefacción | Por confirmar | Hipótesis |

La llave podría cambiar únicamente la fuente de agua sanitaria, sin informar a la electrónica. Es posible que la caldera siga calentando el acumulador, pero no está demostrado.

## 5. Preguntas para la visita
- ¿Dónde está la llave y cuáles son sus posiciones habituales?
- ¿El cambio a gas exige alguna otra acción?
- ¿Qué depósitos existen y qué capacidad tienen?
- ¿El agua caliente se agota, sale templada o tarda en recuperarse?
- ¿Coincide el problema con demanda de radiadores?
- ¿Qué alarmas aparecen y cómo recuperan el funcionamiento?
- ¿Hay termostato independiente y qué controla?
- ¿Existe documentación de instalación y puesta en marcha?

## 6. Hipótesis que debe valorar el técnico
Capacidad o recuperación insuficiente de ACS, prioridad sanitaria, sondas, válvulas, demanda simultánea, esquema hidráulico incorrecto o problemas de mantenimiento. La potencia nominal de 24 kW no demuestra por sí sola que la instalación pueda cubrir la demanda de visitas.

El SAT debe comprobar la compatibilidad hidráulica de ambas fuentes de ACS, prevención de retornos, seguridad sanitaria, protecciones, circulación y parámetros de combustión. No cambiar válvulas, consignas sanitarias, parámetros de instalador ni protecciones para comprobar hipótesis.

## 7. Implicaciones para MiCaldera
Propuesta de interfaz, no capacidades confirmadas:
| Modo | Calefacción | ACS pellets |
|---|---|---|
| Invierno | Según demanda | Según demanda |
| Verano | Sin demanda | Según demanda |
| Visitas | Según demanda | Solo desactivar si está expresamente validado |
| Apagado | Apagado normal | Según comportamiento documentado |

La aplicación no controla la llave manual ni puede confirmar su posición sin un sensor validado. El modo visitas debe quedar deshabilitado hasta verificar soporte de firmware y aprobación técnica; inicialmente puede ser solo un recordatorio informativo. No sustituir protecciones, ciclos higiénicos ni lógica interna de la caldera.

## 8. Registro de validación
| Elemento o hipótesis | Evidencia | Confirmado por | Fecha |
|---|---|---|---|
| | | | |

Guardar fotografías y datos identificativos fuera del repositorio público. Relacionado: [manual de intervención](manual-intervencion.md).
