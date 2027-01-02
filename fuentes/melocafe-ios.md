# MeloCafe iOS 1.2 — ficha de fuente

## Identificación

- Proyecto: [MeloCafe](https://github.com/stossy11/MeloCafe/tree/1.2)
- Versión de referencia: tag `1.2`
- Repositorio de compilación de este proyecto: [diegox222013/MeloCafe-iOS-build.](https://github.com/diegox222013/MeloCafe-iOS-build.)
- Rama de trabajo: `main`
- Bundle Identifier usado en la compilación de Diego: `info.cemu.Cemu-iOS`

## Qué contiene nuestro repositorio

El repositorio `MeloCafe-iOS-build.` es una base de compilación de iOS: contiene el workflow de GitHub Actions y no el código fuente completo del emulador. El árbol revisado contiene:

- `.github/workflows/build-ios.yml`
- `Source/Temp`

Por tanto, los cambios al emulador deben prepararse contra el código fuente de MeloCafe y después integrarse en el proceso de compilación. No debemos confundir este repositorio de build con el upstream.

## Hallazgos de red relevantes

Archivo revisado en el código fuente upstream:

- [`src/Cafe/OS/libs/nsysnet/nsysnet.cpp`](https://github.com/stossy11/MeloCafe/blob/1.2/src/Cafe/OS/libs/nsysnet/nsysnet.cpp)

La capa `nsysnet` implementa la traducción de llamadas de sockets de Wii U a sockets del sistema anfitrión. En la versión revisada aparecen operaciones básicas TCP/UDP, entre ellas creación, enlace, envío y recepción de datos, consulta de dirección local y resolución de nombres.

Limitaciones observadas en ese archivo:

- La opción de socket Wii U `WU_SO_BROADCAST` no aparece implementada.
- Las opciones multicast (`WU_IP_MULTICAST_IF`, `WU_IP_MULTICAST_TTL`, `WU_IP_MULTICAST_LOOP`, `WU_IP_ADD_MEMBERSHIP` y `WU_IP_DROP_MEMBERSHIP`) están marcadas como pendientes o registradas como TODO.
- Esto no demuestra que toda la conectividad LAN sea imposible; sí significa que no debemos dar por disponible el descubrimiento LAN mediante broadcast/multicast dentro del emulador.

## Permisos de red local en iOS

En el `Info.plist` revisado para MeloCafe 1.2 no se encontraron las claves:

- `NSLocalNetworkUsageDescription`
- `NSBonjourServices`

La primera es relevante para explicar el uso de la red local a iOS. La segunda solo será necesaria si la implementación utiliza Bonjour. Antes de añadirlas hay que definir el mecanismo real de descubrimiento y comprobar cómo se genera el plist final en el proyecto Xcode.

## Estado para Cemu-Link

**Confirmado:** MeloCafe dispone de una capa de sockets TCP/UDP para las llamadas de red de Wii U.

**Pendiente de implementar o verificar:** descubrimiento de salas, transporte de mensajes de sala, compatibilidad de la sesión de Mario Kart 8 y permisos/configuración finales de iOS.

**Conclusión provisional:** la capa existente es un punto de partida, pero no constituye por sí sola un sistema de salas LAN ni un servidor de juego. Conviene mantener inicialmente el descubrimiento de salas como una función nativa de la aplicación, separada de la emulación de sockets, y estudiar por separado cómo conectar las sesiones del juego.

## Fuentes

- [MeloCafe 1.2 — código fuente](https://github.com/stossy11/MeloCafe/tree/1.2)
- [nsysnet.cpp — MeloCafe 1.2](https://github.com/stossy11/MeloCafe/blob/1.2/src/Cafe/OS/libs/nsysnet/nsysnet.cpp)
- [Repositorio de compilación iOS](https://github.com/diegox222013/MeloCafe-iOS-build.)
