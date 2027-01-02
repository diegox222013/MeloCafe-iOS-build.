# Cemu-Link

Cemu-Link es una capa experimental para conectar instancias y dispositivos que ejecutan Cemu. El proyecto contempla distintas modalidades de juego, pero **actualmente no implementa juego multijugador**. El objetivo inmediato es estabilizar la comunicación entre dispositivos.

## Plataformas

- **Android:** aplicación independiente; inicialmente actúa como Host de sala.
- **iOS:** aplicación independiente; inicialmente actúa como Client.
- Las aplicaciones se compilan y distribuyen por separado.

## Estado de desarrollo

| Versión | Nombre | Estado | Alcance |
|---|---|---|---|
| 0.1 | LAN Rooms | Base funcional reportada; no publicada como Release | Descubrimiento y conexión a salas |
| 0.2 | Room Chat | En desarrollo; builds pendientes de validación | Chat bidireccional, handshake de perfil y robustez de red |
| 0.3 | Network Bridge | Planificada | Investigación de integración del tráfico de red de Cemu |

Los estados describen el desarrollo; no implican que exista una Release pública ni que todos los componentes estén validados.

## Estructura de versiones

Cada versión tendrá:
- Notas de versión y lista de cambios.
- APK Android y/o IPA iOS, solo cuando sus builds estén validados.
- Requisitos de instalación y compatibilidad.
- Problemas conocidos y limitaciones.

Los artefactos de compilaciones de prueba permanecen en **GitHub Actions**. No se consideran versiones oficiales.

## Convención de nombres

- `CemuLink-Android-vX.Y.Z.apk`
- `CemuLink-iOS-vX.Y.Z.ipa`

Las aplicaciones son independientes y pueden tener pipelines de compilación separados, pero deben implementar versiones compatibles del protocolo Cemu-Link.

## Criterios para publicar una Release

1. Los workflows de las plataformas incluidas terminan correctamente.
2. Se comprueba que los artefactos se descargan y tienen el formato esperado.
3. Se documentan las pruebas realizadas y las limitaciones.
4. No se publica un build fallido ni se presenta una función planificada como implementada.
5. Las versiones de protocolo y aplicación quedan identificadas en las notas.

## Modalidades previstas a futuro

1. **Online:** comunicación entre instancias independientes mediante los servicios/protocolos que requiera el juego.
2. **LAN:** comunicación local entre instancias independientes, cuando el título lo permita.
3. **Compartida/remota:** una instancia Host ejecuta el juego y los clientes transmiten controles y reciben audio/vídeo.

Estas modalidades son objetivos de investigación, no capacidades actuales de Cemu-Link.

## Historial

Consulta [CHANGELOG.md](CHANGELOG.md) para el estado detallado de cada versión.
