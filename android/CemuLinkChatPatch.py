from pathlib import Path

p = Path('cemu-src/src/android/app/src/main/java/info/cemu/cemu/cemulink/CemuLinkScreen.kt')
s = p.read_text()

def sub(old, new, label):
    global s
    if old not in s:
        raise SystemExit(f'Missing {label}; no changes written')
    s = s.replace(old, new, 1)

sub('import android.os.Looper\n', 'import android.os.Looper\nimport android.util.Base64\n', 'Base64 import')
sub('import java.util.concurrent.ConcurrentHashMap\n', 'import java.util.concurrent.ConcurrentHashMap\nimport java.util.concurrent.CopyOnWriteArrayList\n', 'socket collection import')
sub('''    val rooms = remember { mutableStateListOf<CemuLinkRoom>() }
    val manager = remember(context) {
        CemuLinkManager(context) { message ->
            Handler(Looper.getMainLooper()).post { status = message }
        }
    }
''', '''    val rooms = remember { mutableStateListOf<CemuLinkRoom>() }
    val chatMessages = remember { mutableStateListOf<String>() }
    var chatDraft by remember { mutableStateOf("") }
    val manager = remember(context) {
        CemuLinkManager(
            context,
            report = { message -> Handler(Looper.getMainLooper()).post { status = message } },
            onChatMessage = { message -> Handler(Looper.getMainLooper()).post { chatMessages.add(message) } }
        )
    }
''', 'manager state')
sub('''        Text("Estado: $status", style = MaterialTheme.typography.bodyMedium)
        Text("Salas encontradas", style = MaterialTheme.typography.titleMedium)
''', '''        Text("Estado: $status", style = MaterialTheme.typography.bodyMedium)
        Text("Chat de sala", style = MaterialTheme.typography.titleMedium)
        LazyColumn(modifier = Modifier.weight(1f), verticalArrangement = Arrangement.spacedBy(4.dp)) {
            items(chatMessages) { message -> Text(message, style = MaterialTheme.typography.bodyMedium) }
        }
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp), modifier = Modifier.fillMaxWidth()) {
            OutlinedTextField(value = chatDraft, onValueChange = { chatDraft = it }, label = { Text("Mensaje") }, singleLine = true, modifier = Modifier.weight(1f))
            Button(onClick = {
                val message = chatDraft.trim()
                if (message.isNotEmpty()) {
                    manager.sendChat(message)
                    chatMessages.add("Yo: $message")
                    chatDraft = ""
                }
            }) { Text("Enviar") }
        }
        Text("Salas encontradas", style = MaterialTheme.typography.titleMedium)
''', 'chat UI')
sub('''private class CemuLinkManager(
    context: Context,
    private val report: (String) -> Unit
) {
''', '''private class CemuLinkManager(
    context: Context,
    private val report: (String) -> Unit,
    private val onChatMessage: (String) -> Unit
) {
''', 'manager constructor')
sub('''    private val stopped = AtomicBoolean(false)
''', '''    private val stopped = AtomicBoolean(false)
    private val activeClients = CopyOnWriteArrayList<Socket>()
    @Volatile private var activePeer: Socket? = null
''', 'active socket fields')
sub('''                val request = client.getInputStream().bufferedReader(Charsets.UTF_8).readLine()
                if (request?.startsWith("$CEMU_LINK_PROTOCOL JOIN") == true) {
                    client.getOutputStream().write("$CEMU_LINK_PROTOCOL OK\\n".toByteArray(Charsets.UTF_8))
                    postStatus("Dispositivo conectado: ${client.inetAddress.hostAddress}")
                } else {
                    client.getOutputStream().write("$CEMU_LINK_PROTOCOL REJECT\\n".toByteArray(Charsets.UTF_8))
                }
''', '''                val reader = client.getInputStream().bufferedReader(Charsets.UTF_8)
                val request = reader.readLine()
                if (request?.startsWith("$CEMU_LINK_PROTOCOL JOIN") == true) {
                    client.getOutputStream().write("$CEMU_LINK_PROTOCOL OK\\n".toByteArray(Charsets.UTF_8))
                    client.getOutputStream().flush()
                    activeClients.add(client)
                    postStatus("Dispositivo conectado: ${client.inetAddress.hostAddress}")
                    while (true) {
                        val line = reader.readLine() ?: break
                        if (line.startsWith("CHAT ")) {
                            val decoded = try {
                                String(Base64.decode(line.removePrefix("CHAT "), Base64.DEFAULT), Charsets.UTF_8)
                            } catch (_: Exception) { continue }
                            onChatMessage("Invitado: $decoded")
                        }
                    }
                    activeClients.remove(client)
                    postStatus("Participante desconectado")
                } else {
                    client.getOutputStream().write("$CEMU_LINK_PROTOCOL REJECT\\n".toByteArray(Charsets.UTF_8))
                }
''', 'host receive loop')
sub('''    fun stop() {
        stopped.set(true)
''', '''    fun sendChat(message: String) {
        val encoded = Base64.encodeToString(message.toByteArray(Charsets.UTF_8), Base64.NO_WRAP)
        val line = "CHAT $encoded\\n".toByteArray(Charsets.UTF_8)
        var sent = false
        activeClients.forEach { client ->
            try {
                synchronized(client) { client.getOutputStream().write(line); client.getOutputStream().flush() }
                sent = true
            } catch (_: Exception) { }
        }
        activePeer?.let { client ->
            try {
                synchronized(client) { client.getOutputStream().write(line); client.getOutputStream().flush() }
                sent = true
            } catch (_: Exception) { }
        }
        if (!sent) postStatus("No hay un participante conectado para recibir el mensaje")
    }

    fun stop() {
        stopped.set(true)
        activeClients.forEach { try { it.close() } catch (_: Exception) { } }
        activeClients.clear()
        try { activePeer?.close() } catch (_: Exception) { }
        activePeer = null
''', 'send and cleanup')
p.write_text(s)
print('Android chat patch applied')
