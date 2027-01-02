# Cemu Android 0.5 — ficha de fuente

## Identificación

- Proyecto: [SSimco/Cemu](https://github.com/SSimco/Cemu)
- Versión analizada: tag `0.5`
- Commit del tag: `5897c6d3092612ef410137ba2f7c35043b9b3061`
- Release: [Cemu Android 0.5](https://github.com/SSimco/Cemu/releases/tag/0.5)
- Licencia declarada: Mozilla Public License 2.0, con excepciones para dependencias y archivos indicados por sus licencias.

El README del proyecto califica el port como temprano y experimental; advierte que estabilidad, rendimiento y funciones no están garantizados y que algunas funciones pueden faltar respecto de escritorio.

## Archivos revisados

| Archivo | SHA del blob |
|---|---|
| `src/Cafe/OS/libs/nsysnet/nsysnet.cpp` | `032ca5a465828ca3374f1ab424c7d31569514797` |
| `src/Cemu/nex/nex.cpp` | `973a43954e968f51b2ee648bc92e46b242e8d5f2` |
| `src/Cemu/nex/prudp.cpp` | `771fe097be1bcefbe66c8a0ea966b5e9ae1493fb` |
| `src/android/app/src/main/AndroidManifest.xml` | `0cb9fbacfeeefee6e071e6f8c658f7d2f4bfb820` |
| `src/android/app/build.gradle.kts` | `3c1587e7344eb427d5db3909217cef8704bca20d` |
| `CMakeLists.txt` | `3d044d033ccf89c4e91ad4e7b15e8a511ed92d5c` |

## Red y sockets Wii U

El archivo `nsysnet.cpp` implementa la capa de sockets de Wii U sobre sockets del sistema anfitrión. En el código aparecen sockets TCP/UDP y operaciones como `socket`, `bind`, `select`, `sendto` y `recvfrom`.

Limitaciones relevantes observadas:

- `WU_SO_BROADCAST` está definido, pero no tiene un caso de implementación en el `setsockopt` revisado.
- Las opciones `WU_IP_MULTICAST_IF`, `WU_IP_MULTICAST_TTL`, `WU_IP_MULTICAST_LOOP`, `WU_IP_ADD_MEMBERSHIP` y `WU_IP_DROP_MEMBERSHIP` llegan a un bloque marcado como TODO.
- Por tanto, no debemos asumir que el descubrimiento de salas por broadcast o multicast desde el juego funcionará en esta versión.

### Comparación con MeloCafe iOS 1.2

El archivo `nsysnet.cpp` de Cemu Android 0.5 tiene el mismo SHA de blob que el archivo revisado en MeloCafe 1.2:

`032ca5a465828ca3374f1ab424c7d31569514797`

Esto confirma que ambos árboles contienen exactamente el mismo contenido para ese archivo. La limitación de broadcast/multicast observada en MeloCafe también está presente en esta base Android.

## NEX y PRUDP

Cemu Android 0.5 incluye código propio para:

- `src/Cemu/nex/nex.cpp`: serialización y análisis de solicitudes/respuestas NEX, cola de solicitudes y gestión de conexiones de servicio.
- `src/Cemu/nex/prudp.cpp`: implementación del transporte PRUDP, construcción y procesamiento de paquetes, secuencias, checksum y cifrado del flujo.

Esto es importante: la base Android no carece de la implementación cliente de NEX/PRUDP. Sin embargo, estos archivos implementan el lado cliente del emulador para comunicarse con servicios NEX; no constituyen por sí mismos un servidor local que permita que dos instancias de Mario Kart 8 se encuentren y compartan una sesión.

## Configuración Android

El manifiesto principal `src/android/app/src/main/AndroidManifest.xml` declara:

- `android.permission.INTERNET`
- `android.permission.VIBRATE`

No declara un permiso específico de red local en el manifiesto revisado. La configuración Gradle establece `minSdk = 30`, `targetSdk = 35` y limita el ABI a `arm64-v8a`.

El permiso INTERNET habilita el uso de sockets de red; no demuestra que el descubrimiento LAN ni las sesiones de juego estén implementadas o probadas.

## Build Android

El módulo Android compila el código nativo mediante CMake y activa `VCPKG_TARGET_ANDROID`. En esta configuración se desactivan SDL, wxWidgets, OpenGL, BlueZ, Discord RPC, HIDAPI y Wayland. El ABI configurado es `arm64-v8a`.

## Estado para Cemu-Link

**Confirmado:** la versión 0.5 contiene sockets TCP/UDP, cliente NEX/PRUDP y permiso Android INTERNET.

**Confirmado:** su `nsysnet.cpp` es idéntico al de MeloCafe 1.2 y conserva las limitaciones observadas en broadcast/multicast.

**No demostrado:** que Mario Kart 8 pueda crear una sesión LAN directa entre ambas instancias, que el cliente NEX pueda conectarse a un servidor local compatible, o que el port Android haya probado ese escenario.

## Fuentes

- [Repositorio SSimco/Cemu](https://github.com/SSimco/Cemu)
- [Tag 0.5](https://github.com/SSimco/Cemu/tree/0.5)
- [README](https://github.com/SSimco/Cemu/blob/0.5/README.md)
- [nsysnet.cpp](https://github.com/SSimco/Cemu/blob/0.5/src/Cafe/OS/libs/nsysnet/nsysnet.cpp)
- [nex.cpp](https://github.com/SSimco/Cemu/blob/0.5/src/Cemu/nex/nex.cpp)
- [prudp.cpp](https://github.com/SSimco/Cemu/blob/0.5/src/Cemu/nex/prudp.cpp)
- [AndroidManifest.xml](https://github.com/SSimco/Cemu/blob/0.5/src/android/app/src/main/AndroidManifest.xml)
- [app/build.gradle.kts](https://github.com/SSimco/Cemu/blob/0.5/src/android/app/build.gradle.kts)
