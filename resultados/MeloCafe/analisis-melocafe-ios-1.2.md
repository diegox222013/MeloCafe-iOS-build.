# Resultados — análisis inicial de MeloCafe iOS 1.2

**Objetivo:** evaluar qué aporta MeloCafe como primera mitad de Cemu-Link, cuyo objetivo es que dos dispositivos ejecuten sus propios emuladores y puedan crear o encontrar una sala local para jugar Mario Kart 8 juntos.

## Resultado

La revisión de MeloCafe 1.2 confirma que existe una capa de sockets TCP/UDP que traduce llamadas de red de Wii U a sockets del sistema anfitrión. Esto es una base útil para la conectividad, pero todavía no implementa las salas de Cemu-Link.

## Lo que podemos reutilizar

- La infraestructura existente de sockets para el tráfico de red generado por el juego.
- El proyecto iOS y su flujo de compilación mediante GitHub Actions.
- La estructura de la aplicación para incorporar, más adelante, una pantalla nativa de salas.

## Bloqueos y riesgos técnicos

1. **Descubrimiento LAN:** broadcast y varias opciones multicast no están implementadas en la capa `nsysnet` revisada. No conviene depender de ellas para encontrar salas.
2. **Permisos iOS:** el plist revisado no contiene todavía la descripción de uso de red local. Debemos resolver los permisos según el mecanismo de descubrimiento que elijamos.
3. **Sesión de Mario Kart 8:** tener sockets funcionales no equivale a tener un servidor compatible con los servicios de juego/NEX que necesita Mario Kart 8.
4. **Integración:** el repositorio de Diego es actualmente un repositorio de compilación; no contiene el código fuente completo del emulador.

## Decisión provisional

Separar el trabajo en dos capas:

- **Capa de salas de Cemu-Link (nativa):** crear, anunciar, buscar y unirse a salas en la red local. Así evitamos depender inicialmente del broadcast/multicast incompleto de `nsysnet`.
- **Capa de sesión del juego:** investigar e integrar una solución compatible con los servicios online de Mario Kart 8. Esta parte es la que permitirá que las dos instancias del juego compartan realmente una sesión.

No se debe afirmar que el multijugador ya funciona: hasta ahora solo se ha verificado la base de red y la compilación/ejecución de MeloCafe.

## Próximo paso

Revisar la implementación de Cemu Android 0.5 y compararla con esta misma capa `nsysnet`. Después investigaremos la solución Local Online existente antes de escribir un servidor propio.

## Referencia técnica

- [Ficha de fuente: MeloCafe iOS](../../fuentes/melocafe-ios.md)
- [MeloCafe 1.2 — nsysnet.cpp](https://github.com/stossy11/MeloCafe/blob/1.2/src/Cafe/OS/libs/nsysnet/nsysnet.cpp)
