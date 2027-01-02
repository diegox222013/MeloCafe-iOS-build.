from pathlib import Path

content = Path("MeloCafe/MeloCafe/UI/ContentView.swift")
s = content.read_text()

if "struct CemuLinkView: View" not in s:
    s = s.replace("import MetalKit\n", "import MetalKit\nimport Combine\nimport Network\n", 1)
    old = """                    SettingsView()
                        .tabItem {
                            Label("Settings", systemImage: "gearshape.fill")
                        }
"""
    new = old + """\n                    CemuLinkView()
                        .tabItem {
                            Label("Cemu-Link", systemImage: "wifi")
                        }
"""
    if old not in s:
        raise SystemExit("Could not find Settings tab insertion point; refusing to patch.")
    s = s.replace(old, new, 1)

    marker = "\nfunc installJITTrapHandler()"
    code = r'''

private struct CemuLinkRoom: Identifiable {
    let id: String
    let name: String
    let endpoint: NWEndpoint
}

@MainActor
private final class CemuLinkManager: ObservableObject {
    @Published var rooms: [CemuLinkRoom] = []
    @Published var status = "Create a room or search on the same Wi-Fi."
    @Published var isHosting = false

    private var listener: NWListener?
    private var browser: NWBrowser?
    private var peer: NWConnection?

    func createRoom(named requestedName: String) {
        stop()
        let cleanName = requestedName.trimmingCharacters(in: .whitespacesAndNewlines)
        let roomName = cleanName.isEmpty ? "MeloCafe Room" : String(cleanName.prefix(24))

        do {
            let newListener = try NWListener(using: .tcp)
            newListener.service = NWListener.Service(name: roomName, type: "_cemulink._tcp")
            newListener.newConnectionHandler = { [weak self] connection in
                Task { @MainActor in
                    self?.peer = connection
                    connection.stateUpdateHandler = { state in
                        if case .ready = state {
                            Task { @MainActor in self?.status = "A device connected to the room." }
                            connection.receive(minimumIncompleteLength: 1, maximumLength: 1024) { data, _, _, _ in
                                if let data, let message = String(data: data, encoding: .utf8) {
                                    Task { @MainActor in self?.status = "Connected: " + message.trimmingCharacters(in: .whitespacesAndNewlines) }
                                }
                            }
                        }
                    }
                    connection.start(queue: .main)
                }
            }
            newListener.stateUpdateHandler = { [weak self] state in
                Task { @MainActor in
                    switch state {
                    case .ready:
                        self?.isHosting = true
                        self?.status = "Room ‘\(roomName)’ is visible on the local network."
                    case .failed(let error):
                        self?.status = "Room error: \(error.localizedDescription)"
                        self?.isHosting = false
                    default:
                        break
                    }
                }
            }
            listener = newListener
            newListener.start(queue: .main)
            status = "Starting room…"
        } catch {
            status = "Could not create room: \(error.localizedDescription)"
        }
    }

    func searchRooms() {
        stop()
        rooms = []
        let newBrowser = NWBrowser(for: .bonjour(type: "_cemulink._tcp", domain: nil), using: .tcp)
        newBrowser.stateUpdateHandler = { [weak self] state in
            Task { @MainActor in
                switch state {
                case .ready:
                    self?.status = "Searching for Cemu-Link rooms on this Wi-Fi…"
                case .failed(let error):
                    self?.status = "Search error: \(error.localizedDescription)"
                default:
                    break
                }
            }
        }
        newBrowser.browseResultsChangedHandler = { [weak self] results, _ in
            let found = results.compactMap { result -> CemuLinkRoom? in
                guard case let .service(name, _, _, _) = result.endpoint else { return nil }
                return CemuLinkRoom(id: result.endpoint.debugDescription, name: name, endpoint: result.endpoint)
            }
            Task { @MainActor in
                self?.rooms = found
                self?.status = found.isEmpty ? "No rooms found yet. Both devices must be on the same Wi-Fi." : "Found \(found.count) room(s)."
            }
        }
        browser = newBrowser
        newBrowser.start(queue: .main)
    }

    func join(_ room: CemuLinkRoom) {
        peer?.cancel()
        let connection = NWConnection(to: room.endpoint, using: .tcp)
        peer = connection
        connection.stateUpdateHandler = { [weak self] state in
            Task { @MainActor in
                switch state {
                case .ready:
                    self?.status = "Connected to ‘\(room.name)’ (local link established)."
                    let hello = "CEMULINK/1 JOIN from MeloCafe iOS\n"
                    connection.send(content: hello.data(using: .utf8), completion: .contentProcessed { error in
                        if let error {
                            Task { @MainActor in self?.status = "Send error: \(error.localizedDescription)" }
                        }
                    })
                case .failed(let error):
                    self?.status = "Could not join: \(error.localizedDescription)"
                default:
                    break
                }
            }
        }
        connection.start(queue: .main)
    }

    func stop() {
        browser?.cancel()
        browser = nil
        listener?.cancel()
        listener = nil
        peer?.cancel()
        peer = nil
        isHosting = false
    }
}

private struct CemuLinkView: View {
    @StateObject private var link = CemuLinkManager()
    @State private var roomName = "Diego's Room"

    var body: some View {
        NavigationStack {
            VStack(spacing: 18) {
                Image(systemName: "wifi")
                    .font(.system(size: 42, weight: .medium))
                    .foregroundStyle(.tint)
                Text("Cemu-Link")
                    .font(.title2.bold())
                Text("Local room discovery")
                    .font(.subheadline)
                    .foregroundStyle(.secondary)

                TextField("Room name", text: $roomName)
                    .textFieldStyle(.roundedBorder)
                    .padding(.horizontal)

                Button {
                    link.createRoom(named: roomName)
                } label: {
                    Label(link.isHosting ? "Room active" : "Create room", systemImage: "plus.circle.fill")
                        .frame(maxWidth: .infinity)
                }
                .buttonStyle(.borderedProminent)
                .padding(.horizontal)

                Button {
                    link.searchRooms()
                } label: {
                    Label("Find rooms", systemImage: "magnifyingglass")
                        .frame(maxWidth: .infinity)
                }
                .buttonStyle(.bordered)
                .padding(.horizontal)

                List(link.rooms) { room in
                    Button {
                        link.join(room)
                    } label: {
                        HStack {
                            VStack(alignment: .leading) {
                                Text(room.name).foregroundStyle(.primary)
                                Text("Local network room").font(.caption).foregroundStyle(.secondary)
                            }
                            Spacer()
                            Text("Join").font(.subheadline.weight(.semibold))
                        }
                    }
                }
                .listStyle(.insetGrouped)

                Text(link.status)
                    .font(.footnote)
                    .foregroundStyle(.secondary)
                    .multilineTextAlignment(.center)
                    .padding(.horizontal)

                Text("Prototype: this establishes room discovery and a local connection. It does not yet link Mario Kart 8 gameplay or emulate Nintendo's online session.")
                    .font(.caption2)
                    .foregroundStyle(.secondary)
                    .multilineTextAlignment(.center)
                    .padding(.horizontal)
            }
            .padding(.top)
            .navigationTitle("Cemu-Link")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .topBarTrailing) {
                    Button("Stop") { link.stop() }
                        .disabled(!link.isHosting && link.rooms.isEmpty)
                }
            }
        }
    }
}
'''
    if marker not in s:
        raise SystemExit("Could not find ContentView insertion point; refusing to patch.")
    s = s.replace(marker, code + marker, 1)
    content.write_text(s)

plist = Path("MeloCafe/MeloCafe/Assets/Info.plist")
p = plist.read_text()
if "NSLocalNetworkUsageDescription" not in p:
    marker = "\t<key>UIApplicationSceneManifest</key>"
    addition = """\t<key>NSLocalNetworkUsageDescription</key>
\t<string>Cemu-Link uses your local network to discover and connect to rooms on the same Wi-Fi.</string>
\t<key>NSBonjourServices</key>
\t<array>
\t\t<string>_cemulink._tcp</string>
\t</array>
"""
    if marker not in p:
        raise SystemExit("Could not find Info.plist insertion point; refusing to patch.")
    plist.write_text(p.replace(marker, addition + marker, 1))

print("Applied Cemu-Link local room discovery prototype.")
