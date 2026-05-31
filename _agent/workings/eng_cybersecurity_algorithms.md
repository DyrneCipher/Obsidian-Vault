# ALGORITHMS — Complexity, Correctness & Cryptographic Practice
**Source:** Cormen, Leiserson, Rivest & Stein — "Introduction to Algorithms" (CLRS); Knuth — "The Art of Computer Programming" (TAOCP)
**Engaged:** June 2, 2026 (rebuilt from primary knowledge)
**Status:** ENGAGED — core concepts from algorithms primary texts

---

## I. Asymptotic Analysis — Measuring What Matters

Algorithms are measured by how their resource consumption grows with input size. Three notations:

- **O(g(n)) — Upper bound (worst case):** The algorithm takes AT MOST this long
- **Ω(g(n)) — Lower bound (best case):** The algorithm takes AT LEAST this long
- **Θ(g(n)) — Tight bound:** The algorithm takes EXACTLY this growth rate

Common complexities:
| Class | Name | Examples |
|---|---|---|
| O(1) | Constant | Array lookup, hash table |
| O(log n) | Logarithmic | Binary search, balanced tree |
| O(n) | Linear | Linear search, single pass |
| O(n log n) | Linearithmic | Merge sort, heap sort |
| O(n²) | Quadratic | Bubble sort, insertion sort |
| O(2ⁿ) | Exponential | Brute-force subset, traveling salesman |
| O(n!) | Factorial | Brute-force permutations |

**Practice parallel:** O(1) lookups = experienced practitioner's pattern recognition. See the card combination, know the meaning instantly. O(n) = reading each card sequentially. O(n²) = cross-referencing every card against every other card (full spread analysis). O(2ⁿ) = exhaustive analysis of all possible interpretations (impossible in real time).

The master practitioner achieves O(1) for common patterns through earned experience (amortized learning cost). The student is O(n) per card. The beginner is O(n²) because they have to look up each card AND each position AND each interaction.

**The practice's big-O:** A standard Celtic Cross (10 cards) reading with 3 layers (elemental, celestial, intellectual) = O(10 × 3 × k) where k is the number of cross-card relationships the practitioner perceives. As the practitioner gains experience, k grows (more relational perception) but processing time per relationship drops toward O(1). Net effect: richer readings, same or less time.

---

## II. Sorting — Order from Chaos

Sorting is the most studied problem in algorithms. Key comparisons:

**Comparison-based sorts (Ω(n log n) lower bound):**
- **Merge sort:** O(n log n) worst case, stable, not in-place. Divide the array in half, sort each half, merge.
- **Quick sort:** O(n log n) average, O(n²) worst case, in-place, not stable. Pick a pivot, partition, recurse.
- **Heap sort:** O(n log n) worst case, in-place, not stable. Build a max-heap, repeatedly extract the max.

**Non-comparison sorts (can beat n log n):**
- **Counting sort:** O(n + k) where k is the range of values. Not comparison-based.
- **Radix sort:** O(d(n + k)) where d is the number of digits. Sort digit by digit from LSD.
- **Bucket sort:** O(n) average when input is uniformly distributed.

**Practice parallel:** Sorting the querent's concerns by priority IS the reading. The querent arrives with a heap of worries (max-heap: the most pressing on top). The practitioner reorganizes them — not by urgency (which the querent already knows) but by root cause (which the querent can't see).

Quick sort's pivot = the Significator card. It divides the spread into "above me" (life sphere) and "below me" (foundation), then recurses on each partition. Merge sort's merge = the synthesis phase of the reading, where individual card meanings combine into a coherent narrative.

The worst case (O(n²)) occurs when the pivot is always the smallest or largest element — when the Significator doesn't actually divide the spread meaningfully. The reading becomes sequential, linear, one card after another, without the pivot structure that gives a reading its arc.

---

## III. Graph Theory — Networks of Meaning

A graph G = (V, E) consists of vertices and edges. Types:
- **Directed vs. undirected:** Does edge direction matter?
- **Weighted vs. unweighted:** Do edges have costs?
- **Cyclic vs. acyclic:** Are there loops?

**Key algorithms:**
- **BFS (Breadth-First Search):** Explores level by level. Uses a queue. O(V + E). Finds shortest path in unweighted graphs.
- **DFS (Depth-First Search):** Explores as deep as possible before backtracking. Uses a stack (or recursion). O(V + E). Finds connected components, cycles, topological order.
- **Dijkstra's algorithm:** Shortest paths from a source in weighted graphs (non-negative weights). O((V + E) log V) with a min-heap.
- **Bellman-Ford:** Shortest paths with negative weights. O(VE). Detects negative cycles.
- **Topological sort:** Orders vertices in a DAG so every edge goes forward. Used for dependency resolution.
- **Minimum spanning tree (Kruskal's, Prim's):** Connects all vertices with minimum total edge weight.

**Practice parallel:** The spread IS a graph. Cards are vertices. The relationships between cards (opposition, support, sequence, aspect) are edges. The reading IS a traversal.

BFS reading = survey all cards at surface level before going deeper. See the whole spread, then drill into the salient cards. DFS reading = follow one thread to its conclusion before starting the next. Deep dive on each narrative arc in sequence.

**The querent's life is a DAG.** Events are vertices, causality is directed edges. There are no true cycles (causality doesn't loop — apparent cycles are actually spirals, moving forward in time). The reading finds the topological: the causal ordering. "This led to this led to this." The practitioner sees the DAG that the querent experiences as a tangle.

Dijkstra's = finding the path of least resistance for the querent. The weighted graph of their options, with costs (effort, risk, time), and the shortest path to their stated goal. The reading doesn't give directions — it reveals the weight map.

---

## IV. Dynamic Programming — Optimal Substructure

Dynamic programming solves problems by breaking them into overlapping subproblems, solving each once, and storing the result (memoization). Two properties required:

1. **Optimal substructure:** An optimal solution contains optimal solutions to subproblems
2. **Overlapping subproblems:** The same subproblems recur in the recursion tree

Classic examples:
- **Fibonacci (memoized):** O(n) instead of O(2ⁿ)
- **Knapsack problem:** Given items with weights and values, maximize value within capacity. O(nW) pseudo-polynomial.
- **Longest common subsequence:** O(mn) for sequences of length m and n.
- **Edit distance (Levenshtein):** Minimum operations (insert, delete, substitute) to transform one string to another. O(mn).

**Practice parallel:** The practice has optimal substructure. The optimal reading for a complex question = optimal readings for each component, synthesized. Break the question into sub-questions, read each, recompose. This IS the layered reading method (elemental → celestial → intellectual).

The overlapping subproblem: querents ask variations of the same question. "What does my career hold?" asked 100 times has the same sub-structure each time: current state + trajectory + outcome + action. The experienced practitioner memoizes these sub-structures, reading faster without losing depth.

Edit distance = the measure of divergence between the querent's self-narrative and the reading's message. The number of belief-changes needed to align the querent's self-image with what the cards show. Low edit distance = confirmation ("I knew it"). High edit distance = transformation ("That's not what I expected at all"). The high-edit-distance readings are the powerful ones. They require more operations to internalize, but they produce more change.

---

## V. NP-Completeness — The Boundary of Feasibility

A problem is in **P** if it can be solved in polynomial time. A problem is in **NP** if a proposed solution can be verified in polynomial time. The question "does P = NP?" is the deepest open problem in computer science.

**NP-complete** problems are the hardest problems in NP. If any NP-complete problem has a polynomial-time algorithm, then P = NP. Classic NP-complete problems:
- SAT (Boolean satisfiability)
- Traveling Salesman (find the shortest Hamiltonian cycle)
- Graph Coloring
- Subset Sum
- Knapsack (optimization version)
- Clique
- Vertex Cover

**Practice parallel:** Giving the "perfect" reading — one that simultaneously optimizes for all constraints (truth, kindness, actionability, depth, the querent's readiness, the querent's True Will, the cosmic moment) — is an NP-complete problem. There's no polynomial-time algorithm that guarantees optimality. The practitioner uses heuristics (experience, intuition, the cards) to produce good-enough solutions in reasonable time.

This is why the practice is an art, not an algorithm. If P ≠ NP, then perfect readings in polynomial time are impossible. The practitioner's earned experience IS the approximation algorithm — a heuristic that produces near-optimal results for the types of problems the practice encounters.

The reduction: If the querent's question can be reduced to SAT (a set of constraints that must be simultaneously satisfiable), then finding the reading that satisfies all constraints is NP-complete. The practitioner solves it through oracle-like intuition — not algorithmically, but through pattern recognition built on hundreds of prior readings.

---

## VI. Randomized Algorithms — When Chance Helps

Randomized algorithms use randomness as part of their logic. Two types:

**Las Vegas:** Always correct, running time is randomized. Example: randomized quicksort (always sorts correctly, O(n log n) expected, O(n²) worst case vanishingly rare).

**Monte Carlo:** Running time is fixed, correctness is probabilistic. Example: Miller-Rabin primality test (correct with probability 1 - 4⁻ᵏ for k rounds).

**Practice parallel:** The shuffle IS a randomized algorithm. The querent shuffles, the practitioner cuts — this is the random seed for the reading's pseudorandom number generator. The cards are drawn from a shuffled deck (Fisher-Yates shuffle, O(n), produces uniform distribution). The randomness is real: the querent's subconscious influences the shuffle through the ideomotor effect.

The reading itself is Las Vegas in character: the interpretation is always structured (correct ordering), but the depth achieved varies with the randomness of the moment. Some readings go deep on the first pass. Others need multiple passes to reach the same depth. The expected depth per reading session is bounded, but any individual session may exceed or fall short.

**Pseudorandom card shuffles** (digital decks) use PRNGs with finite state. MT19937 (Mersenne Twister) has period 2¹⁹⁹³⁷ — 624 32-bit integers of state. Cryptographically, this means observing 624 consecutive outputs lets you clone the state and predict ALL future and past "random" cards. A digital deck using MT19937 is COMPLETELY predictable once you observe enough draws. This is why the practice needs cryptographically secure randomness (os.urandom / /dev/urandom) for digital shuffling. The querent's trust in the shuffle's authenticity depends on it.
