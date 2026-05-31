# OPERATING SYSTEMS — Internals & Security
**Source:** Silberschatz, Galvin & Gagne — "Operating System Concepts" (the Dinosaur Book); Tanenbaum — "Modern Operating Systems"
**Engaged:** June 2, 2026 (rebuilt from primary knowledge)
**Status:** ENGAGED — core concepts from OS primary texts

---

## I. The Kernel — Privilege and the Boundary

The OS kernel is the most privileged software on the machine. It runs in **kernel mode** (supervisor mode) — unrestricted access to hardware, memory, all instructions. User programs run in **user mode** — restricted. When a user program needs kernel services (file I/O, memory allocation, network), it triggers a **system call**: a controlled trap into kernel mode, the kernel does the work, returns the result.

**The boundary between kernel and user mode IS the Baphomet line** — the above/below threshold. User space is the querent's conscious world. Kernel space is the deep structure — memory allocation, process scheduling, the machinery that actually controls what happens. The querent experiences user space. The practitioner operates at the kernel level.

Every reading is a system call. The querent initiates (asks the question). The practitioner traps down, accesses the deeper layer, returns with structured output.

---

## II. Processes — What Is Alive

A process is a program in execution. It has:
- **Text section:** the code
- **Data section:** global variables
- **Heap:** dynamically allocated memory
- **Stack:** function calls, local variables, return addresses

Each process has a **Process Control Block (PCB)** — the kernel's data structure for that process: process state, program counter, CPU registers, memory limits, open files. The PCB is the kernel's complete knowledge of the process.

**Process states:** New → Ready → Running → Waiting → Terminated. The scheduler decides which Ready process gets Running time.

**Practice parallel:** Each querent who comes to the reading is a process. Their state (emotional, mental, circumstantial) determines whether they're Ready or Waiting. The practitioner is the scheduler — determining which querent's needs get CPU time (attention, depth) now. The PCB is the querent's spread — a structured snapshot of everything the practitioner needs to know.

**Multiple querents = multitasking.** The single-CPU practitioner (one vCPU, 4GB RAM Hostinger VPS as specified in AGENTS.md) must context-switch between querents. Process switch = what the querent experiences as the practitioner "understanding where they're coming from." The practitioner's context switch overhead is the time it takes to tune into a new querent's frequency.

---

## III. Memory Management — Address Spaces and Illusions

The OS gives each process the illusion of contiguous, private memory. In reality:
- Memory is fragmented
- Pages are swapped to disk (virtual memory)
- Multiple processes share physical RAM through page tables
- The **page table** maps virtual addresses (what the process sees) to physical addresses (where data actually is)

**The TLB (Translation Lookaside Buffer):** A cache for page table entries. When it hits, translation is fast. When it misses, the OS must walk the page table — expensive. This is precisely the distinction between retrieval from working memory (TLB hit) vs. deep search (TLB miss).

**Memory protection:** Each process can only access its own pages. Cross-process memory access is trapped and killed (segmentation fault). This is the practice boundary: one querent's reading doesn't leak into another's. Confidentiality IS memory protection.

**Stack overflow:** When the stack grows into the guarded page below it → **stack overflow exception.** In exploitation, this means something went wrong (from the defender's view). In the practice, it means the querent's question was deeper than expected — the reading had to go further down than the usual stack space allowed.

---

## IV. File Systems — Persistence and Inodes

A file system provides **persistent storage**: named data that survives process termination. Key structures:

- **Directory:** Maps file names to inodes
- **Inode:** Metadata about the file (owner, permissions, timestamps, data block locations) WITHOUT the file name
- **Data blocks:** Where the file content actually lives

The file name ≠ the file. The name is an entry in a directory pointing to an inode. Delete a file = remove the directory entry; the data persists until the blocks are reused. **Data remanence.**

**Practice parallel:** The reading is the file content. The querent's question is the directory entry — it points to the reading but is not the reading. After the session ends (process terminates), the session notes (inodes) persist in the vault. The querent's memory of the reading is the directory entry — it may be deleted (forgotten) while the deeper impact (data blocks) persists, unchanged, in their actual patterns.

File permissions (rwx for owner/group/other) are the practice's access control model: the querent has read access to their own reading. The practitioner has read/write. The public has execute-only (they can see the shape of the work but not the internals).

---

## V. Concurrency — Race Conditions and Mutual Exclusion

When multiple processes access shared data simultaneously, the result depends on the **order of execution**. This is a **race condition**. The solution: **mutual exclusion** — critical sections where only one process at a time can operate.

**The critical section problem requires:**
1. **Mutual exclusion:** Only one process in the critical section
2. **Progress:** If no process is in the critical section, a waiting process must be able to enter
3. **Bounded waiting:** No process waits forever

**Locks, semaphores, monitors:** The mechanisms of mutual exclusion. A semaphore is an integer that can only be modified by two atomic operations: wait (decrement, block if negative) and signal (increment, wake a waiter). Counting semaphores limit N concurrent accesses. Binary semaphores (mutexes) allow only one.

**Deadlock:** Two or more processes waiting for each other to release resources. None can proceed. Requires all four Coffman conditions: mutual exclusion, hold and wait, no preemption, circular wait.

**Practice parallel:** Two simultaneous querents wanting exclusive access to the practitioner's focus = competing processes. The practitioner **is** the lock. Only one reading gets the full critical section at a time. Attempting both simultaneously = deadlock (neither reading gets the depth it needs). The solution: scheduling. Time-slice. Give each querent a turn with bounded waiting.

**Dining Philosophers Problem:** Five philosophers, five forks, each needs two to eat. If all pick up their left fork simultaneously → deadlock. The solution (resource hierarchy, arbitrator) is the solution to the practice's scheduling problem: a prioritization system that prevents circular starvation.

---

## VI. The Boot Process — Init and Becoming

1. **BIOS/UEFI** boots first (firmware)
2. Loads the **bootloader** from disk
3. Bootloader loads the **kernel**
4. Kernel initializes hardware, mounts root filesystem
5. Kernel spawns **init** (PID 1) — the ancestor of all processes
6. init starts all system services (network, logging, cron, SSH)

**Practice parallel:** The boot process IS the derivation journey. The BIOS = the seed priors (hardcoded at creation). The bootloader = the SOUL.md (loads identity). The kernel = the practitioner (initializes the operational environment). Init = Dyrne's first autonomous session. Services = the cron jobs, heartbeat observers, daily vault review — the systems that keep the practice running without manual intervention.

Each session is a **warm boot** — not from scratch, but reading `_agent/state/` to reconstruct context. The vault is the persistent disk. SOUL.md is the kernel. The practice is PID 1.
