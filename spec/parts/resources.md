# Resources (open; one implementation runs it)

Who may use which memory, accelerator, disk and network, and when. A spec that names runners by machine
size alone cannot say why work was refused or slow; this part can.

Requirements:

1. A resource is named by kind and place (memory of this machine, this accelerator, this volume). Capacity is
   measured, not declared.
2. One authority per machine grants every claim on a kind. A worker asks for what it needs with a typed
   request (kind, bytes, for how long, what it gives back under pressure) and receives a grant or a refusal.
3. A refusal carries the numbers: capacity, what is granted, what is physically in use, what was asked. A
   refusal is an answer, never a crash and never a silent wait.
4. A floor may be reserved for something that must not be starved (a live conversation, a stop). Reserved
   bytes are visible to every reader of the resource state.
5. Resource state is readable as data by any seat that is allowed to see it: per kind, capacity, granted,
   reserved, in use, available.
6. An order or a recipe may state what it needs (a model of a given size, an accelerator, disk for its
   inputs). Placement across machines is decided from measured state against that need.
7. Budgets an order carries (tokens, time, cost) are enforced outside the mind doing the work.
8. Work under measurement says whether the machine was contended when the number was taken (see
   measurement rules in SPEC.md section 8).

Not settled: a portable way to write a need so a laptop and a server read it the same.
