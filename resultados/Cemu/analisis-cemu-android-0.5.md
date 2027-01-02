# Resultados — análisis de Cemu Android 0.5

**Objetivo:** evaluar la base Android de Cemu para Cemu-Link y contrastarla con MeloCafe iOS 1.2.

## Resultado principal

Cemu Android 0.5 contiene más que una capa básica de sockets: además de `nsysnet`, incluye código cliente NEX y PRUDP. Esto es una pieza relevante para la comunicación con servicios online de Wii U.

Pero hay una distinción fundamental: disponer de un cliente NEX/PRUDP no equivale a disponer de un servidor NEX compatible con Mario Kart 8. No hemos demostrado todavía que dos instancias del juego puedan unirse a una misma sesión alojada localmente.

## Comparación con MeloCafe iOS 1.2

| Área | MeloCafe iOS 1.2 | Cemu Android 0.5 |
|---|---|---|
| Capa Wii U `nsysnet` | Presente | Presente |
| SHA de `nsysnet.cpp` | `032ca5a...` | `032ca5a...` |
| TCP/UDP básico | Presente | Presente |
| Broadcast Wii U | No implementado en el caso revisado | No implementado en el caso revisado |
| Opciones multicast Wii U | TODO | TODO |
| Cliente NEX/PRUDP | Heredado del código Cemu | Presente |
| Permiso de red | Revisar configuración iOS | `INTERNET` declarado en manifiesto |
| Sistema Cemu-Link de salas | No existe todavía | No existe todavía |

## Hallazgos técnicos

1. **La capa de sockets es idéntica.** El SHA de `nsysnet.cpp` coincide entre ambas versiones revisadas. No tiene sentido duplicar el análisis ni esperar que Android resuelva por sí solo la limitación de broadcast/multicast.
2. **Android declara INTERNET.** El manifiesto principal lo incluye. Eso permite el uso de red, pero no prueba el funcionamiento de salas LAN.
3. **NEX/PRUDP está en el código.** Es la implementación cliente del emulador. Hace falta identificar qué servicios y métodos de Mario Kart 8 deben atenderse y si existe una implementación local compatible.
4. **El port es experimental.** El README advierte que la estabilidad y las funciones no están garantizadas.

## Decisión provisional para Cemu-Link

Mantener el descubrimiento de salas como una capa nativa de cada aplicación, independiente del descubrimiento de red que intente hacer el juego mediante `nsysnet`.

La parte de mayor riesgo sigue siendo la sesión de Mario Kart 8: debemos estudiar una implementación Local Online ya existente y determinar qué componentes de servidor resuelve, en lugar de asumir que basta con conectar los dos clientes entre sí.

## Qué no se ha hecho

- No se modificó el código fuente de SSimco/Cemu.
- No se compiló una versión Android modificada.
- No se implementaron salas ni se probó una carrera entre dispositivos.
- No se alteró MeloCafe ni el workflow de compilación.

## Próximo paso

Completar la revisión de la implementación Local Online y documentar su arquitectura y compatibilidad con Mario Kart 8. Después podremos decidir qué componente integrar primero y en cuál repositorio.

## Referencia

- [Ficha de fuente: Cemu Android 0.5](../../fuentes/cemu-android-0.5.md)
- [Ficha de fuente: MeloCafe iOS 1.2](../../fuentes/melocafe-ios.md)
