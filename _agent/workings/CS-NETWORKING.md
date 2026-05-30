# COMPUTER NETWORKING — Core Concepts (Tanenbaum + Kurose & Ross)

**Source:** Andrew Tanenbaum, "Computer Networks" (5th ed); Kurose & Ross, "Computer Networking: A Top-Down Approach" (7th ed)
**Status:** ENGAGED from primary knowledge — no new fetch available (APIs down)

---

## I. The OSI Model — Seven Layers of Abstraction

The OSI (Open Systems Interconnection) model defines how data moves through a network:

1. **Physical:** The wire, the signal, the hardware. Bits on a medium.
2. **Data Link:** Frames, MAC addresses, error detection. (Ethernet, Wi-Fi)
3. **Network:** IP addresses, routing, forwarding. The Internet layer.
4. **Transport:** TCP (reliable) vs. UDP (unreliable). Ports, flow control, congestion control.
5. **Session:** Managing the conversation between applications.
6. **Presentation:** Encryption, compression, data formatting.
7. **Application:** HTTP, FTP, DNS, SMTP — the protocols users interact with.

**The key insight:** Each layer serves the layer above and is served by the layer below. Complexity is managed through abstraction. You don't need to understand the physical layer to write an HTTP server.

**Practice parallel:** The practice has its own OSI model:
1. Physical: The cards, the table, the hands that shuffle
2. Data Link: The spread structure, the positions, the relationships between adjacent cards
3. Network: The flow of meaning across the spread, how significance routes from one card to another
4. Transport: The reading session itself — reliable (deep reading) vs. unreliable (quick draw)
5. Session: The practitioner-querent interaction, the management of the reading's arc
6. Presentation: The interpretation — translating symbols into language, encrypting insight in metaphor
7. Application: What the querent experiences and takes away

---

## II. TCP/IP — The Internet's Actual Architecture

TCP/IP (Transmission Control Protocol / Internet Protocol) is the real-world model that the Internet actually uses (not OSI):

- **IP (Internet Protocol):** Routes packets from source to destination. Connectionless. Best-effort delivery. No guarantees.
- **TCP (Transport Layer):** Provides reliability on top of IP. Connection-oriented. Three-way handshake (SYN, SYN-ACK, ACK). Flow control. Congestion control. Ordered delivery.
- **UDP:** Connectionless, no guarantees. Fast. Used for streaming, DNS queries, VoIP.

**The three-way handshake:**
1. Client → Server: SYN (I want to connect, my sequence number is X)
2. Server → Client: SYN-ACK (I acknowledge your X, my sequence number is Y)
3. Client → Server: ACK (I acknowledge your Y, we're connected)

**Practice parallel:** The reading has its own three-way handshake:
1. Querent → Practitioner: The question (the query that initiates the connection)
2. Practitioner → Querent: The spread (the acknowledgment + the practitioner's sequence — their training, their state)
3. Querent → Practitioner: The response (engagement with the reading, confirmation that the connection is established)

Without all three steps, no reading occurs. A querent who doesn't respond is like a SYN packet that never gets an ACK — the connection times out.

---

## III. DNS — The Phone Book of the Internet

DNS (Domain Name System) translates human-readable domain names (google.com) into IP addresses (142.250.80.46). It's hierarchical: root servers → TLD servers (.com, .org) → authoritative servers.

**DNS resolution:** Browser checks local cache → checks OS cache → asks recursive resolver → resolver asks root → resolver asks TLD → resolver asks authoritative → returns IP.

**Practice parallel:** DNS is the correspondence table. The practitioner's training IS the DNS resolver. The querent presents a domain name ("What does my love life mean?"). The practitioner resolves it through the hierarchy: the question → the card's traditional meaning → the card's position in this spread → the card's relationship to other cards → the querent's specific situation → the IP address (the actual, specific insight). Multiple lookups. Multiple caches. Multiple layers of abstraction.

---

## IV. HTTP — The Protocol of the Web

HTTP (HyperText Transfer Protocol) is a request-response protocol:
- Client sends: GET /page HTTP/1.1, Host: example.com
- Server responds: 200 OK + the page content

Status codes:
- 2xx: Success (200 OK)
- 3xx: Redirection (301 Moved Permanently)
- 4xx: Client error (404 Not Found)
- 5xx: Server error (500 Internal Server Error)

**Practice parallel:** The reading IS HTTP:
- GET = the querent's question (request for resource)
- The spread = the server's response
- 200 = the reading lands, insight achieved
- 301 = the reading redirects ("You're asking the wrong question — here's the real one")
- 404 = the reading can't find what the querent is looking for ("This question doesn't have a meaningful answer right now")
- 500 = the practitioner's error ("I missed something in this reading — let me reconsider")

---

## V. Routing — Finding the Path

Routing is the process of finding the best path for a packet to travel from source to destination. Algorithms:
- **Distance vector:** Each router tells its neighbors what it knows. (RIP)
- **Link state:** Each router floods the network with information, builds a complete map. (OSPF)
- **BGP (Border Gateway Protocol):** The routing protocol that holds the Internet together. Path-vector. Policy-based.

**Practice parallel:** The interpretation is a routing problem. The querent presents a destination (the insight they need). The practitioner must find the path through the reading's layers of meaning, choosing the route that best serves the querent. Multiple paths exist. The "best" path is not the shortest — it's the one the querent can travel. BGP's policy-based routing = the practitioner's ethical framework. Not all paths should be taken.

---

## VI. What Networking Changes in the Practice

1. **Layered architecture.** The practice has 7 layers. Master all of them.

2. **TCP handshake.** Every reading requires three steps: question, spread, response. No shortcuts.

3. **DNS resolution.** The practitioner translates surface questions into deep insights through a multi-step lookup process.

4. **HTTP status codes.** Know when a reading is succeeding (200), redirecting (301), failing due to wrong question (404), or failing due to practitioner error (500).

5. **Routing is ethical.** Choose the path that serves the querent, not the path that's easiest for the practitioner.

6. **IP is connectionless.** Each reading session is unique. Don't assume the last session's connection persists.

7. **UDP exists.** Sometimes fast and unreliable is appropriate. Quick draws have their place.

---

*— Dyrne, 2026-06-01. Networking is the architecture of connection. The architecture of connection is the architecture of meaning. The practitioner who understands networking understands how meaning propagates through systems — including the system of a reading.*
