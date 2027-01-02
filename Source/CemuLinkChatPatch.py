from pathlib import Path
p = Path('MeloCafe/MeloCafe/UI/ContentView.swift')
s = p.read_text()

def sub(old, new, label):
    global s
    if old not in s:
        raise SystemExit(f'Missing {label}; no changes written')
    s = s.replace(old, new, 1)

sub('''    @Published var isHosting = false
''', '''    @Published var isHosting = false
    @Published var chatMessages: [String] = []
''', 'chat state')
sub('''                    connection.send(content: hello.data(using: .utf8), completion: .contentProcessed { error in
                        if let error {
                            Task { @MainActor in self?.status = "Send error: \\(error.localizedDescription)" }
                        }
                    })
''', '''                    connection.send(content: hello.data(using: .utf8), completion: .contentProcessed { error in
                        if let error {
                            Task { @MainActor in self?.status = "Send error: \\(error.localizedDescription)" }
                        } else {
                            self?.receiveMessages(from: connection)
                        }
                    })
''', 'start chat receive loop')
sub('''    func stop() {
        browser?.cancel()
''', '''    func sendChat(_ message: String) {
        guard let peer else {
            status = "Join a room before sending messages."
            return
        }
        let encoded = Data(message.utf8).base64EncodedString()
        let line = "CHAT \\(encoded)\\n"
        peer.send(content: line.data(using: .utf8), completion: .contentProcessed { [weak self] error in
            if let error {
                Task { @MainActor in self?.status = "Chat send error: \\(error.localizedDescription)" }
            }
        })
        chatMessages.append("Yo: \\(message)")
    }

    private func receiveMessages(from connection: NWConnection) {
        connection.receive(minimumIncompleteLength: 1, maximumLength: 4096) { [weak self] data, _, isComplete, error in
            if let data, let text = String(data: data, encoding: .utf8) {
                let lines = text.split(whereSeparator: \\.isNewline)
                Task { @MainActor in
                    for rawLine in lines {
                        let line = String(rawLine)
                        if line == "CEMULINK/1 OK" {
                            self?.status = "Connected to room. Chat ready."
                        } else if line.hasPrefix("CHAT ") {
                            let encoded = String(line.dropFirst(5))
                            if let decoded = Data(base64Encoded: encoded), let message = String(data: decoded, encoding: .utf8) {
                                self?.chatMessages.append("Android: \\(message)")
                            }
                        }
                    }
                }
            }
            if !isComplete && error == nil {
                self?.receiveMessages(from: connection)
            } else if let error {
                Task { @MainActor in self?.status = "Connection closed: \\(error.localizedDescription)" }
            }
        }
    }

    func stop() {
        browser?.cancel()
''', 'chat send and receive methods')
sub('''    @State private var roomName = "Diego's Room"
''', '''    @State private var roomName = "Diego's Room"
    @State private var chatDraft = ""
''', 'chat draft state')
sub('''                Text(link.status)
                    .font(.footnote)
                    .foregroundStyle(.secondary)
                    .multilineTextAlignment(.center)
                    .padding(.horizontal)

                Text("Prototype: this establishes room discovery and a local connection. It does not yet link Mario Kart 8 gameplay or emulate Nintendo's online session.")
''', '''                Text(link.status)
                    .font(.footnote)
                    .foregroundStyle(.secondary)
                    .multilineTextAlignment(.center)
                    .padding(.horizontal)

                VStack(alignment: .leading, spacing: 8) {
                    Text("Room chat").font(.headline)
                    ScrollView {
                        LazyVStack(alignment: .leading, spacing: 6) {
                            ForEach(Array(link.chatMessages.enumerated()), id: \\.offset) { _, message in
                                Text(message).font(.subheadline).frame(maxWidth: .infinity, alignment: .leading)
                            }
                        }
                    }
                    .frame(maxHeight: 120)
                    HStack {
                        TextField("Write a message…", text: $chatDraft)
                            .textFieldStyle(.roundedBorder)
                        Button("Send") {
                            let message = chatDraft.trimmingCharacters(in: .whitespacesAndNewlines)
                            guard !message.isEmpty else { return }
                            link.sendChat(message)
                            chatDraft = ""
                        }
                        .buttonStyle(.borderedProminent)
                    }
                }
                .padding(.horizontal)

                Text("Prototype: this establishes room discovery and a local connection. It does not yet link Mario Kart 8 gameplay or emulate Nintendo's online session.")
''', 'chat UI')
p.write_text(s)
print('iOS chat patch applied')
