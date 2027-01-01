# Stop and restart (open; one implementation runs it)

What is kept when a machine or a harness goes down, on purpose or not.

Requirements:

1. A run survives a stop. On restart the run record says where every seat stood: stage, what it had
   submitted, what it was waiting on.
2. Work in flight at a stop is either finished and recorded, or recorded as not done and resumable. It is
   never half-recorded.
3. A harness with no memory between invocations resumes from the order, the brief and the run record alone.
   A harness that keeps a mind's state across a stop may use it; the spec never requires it.
4. A stop is a recorded act with a time and a reason. So is the restart. The gap between them is dark time
   and is reported (see time accounting).
5. Claims held by a seat across a stop stay its own for a stated grace, then return to the board. The grace
   is in the recipe or the board's policy, not in the harness.
6. A stop that loses something says what it lost, in the run record, at restart.
7. Nothing is accepted across a stop without the accepting identity seeing the submission as it stands after
   restart.

Measured on one implementation, as a reference for what to report: time to stop, time dark, what came back,
what did not.
