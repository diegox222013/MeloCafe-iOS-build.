# Cemu-Link — Changelog

Los cambios se agrupan por versión. Las funciones se marcan como implementadas solo después de validarlas.

## [0.2.0] — En desarrollo

**Nombre:** Room Chat

### En trabajo
- Chat de sala entre Android Host e iOS Client.
- Handshake de perfil: nombre visible y lista de TitleID compartida por el cliente.
- Comparación de juegos compatibles en la sala.
- Preparación del estado de sala para una futura acción «Iniciar juego».
- Preservación del scope ID de IPv6 Link-Local al pasar direcciones al código nativo.
- Revisión del framing TCP y del manejo de mensajes fragmentados o agrupados.

### Validación pendiente
- Compilación Android con el parche de chat.
- Compilación iOS con el parche de chat.
- Prueba real de envío y recepción de mensajes en ambos sentidos.
- Prueba de reconexión, desconexión y mensajes malformados.
- Confirmación de que el handshake no confunde el dispositivo Host con un dispositivo que ejecuta juegos.

### Fuera de alcance
- Ejecutar juegos entre dispositivos.
- Túnel de tráfico de juego UDP/TCP.
- Emulación de servicios online.
- Streaming de vídeo/audio o control remoto de una instancia compartida.

## [0.1.0] — Base LAN Rooms

**Estado:** hito de desarrollo reportado; no etiquetado como Release pública.

### Alcance
- Descubrimiento de salas en la red local.
- Creación de sala en Android Host.
- Conexión desde iOS Client.
- Intercambio inicial de mensajes de control Cemu-Link.

### Nota
La conexión básica de sala no demuestra por sí sola que un juego sea compatible ni que exista transporte de tráfico de juego.

## [0.3.0] — Planificada

**Nombre provisional:** Network Bridge

### Investigación prevista
- Arquitectura para encaminar tráfico de red del emulador.
- Separación entre control de sala y transporte de datos de juego.
- Evaluación de UDP y TCP, direccionamiento, puertos y ciclo de vida de sockets.
- Integración opcional con Cemu, aislada para no afectar el funcionamiento normal cuando Cemu-Link esté desactivado.

No se considera implementada ninguna de estas funciones hasta disponer de pruebas reproducibles.
