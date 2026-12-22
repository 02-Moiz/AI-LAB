# Lab 1 — Vacuum-Cleaner Agent in Two Rooms (A and B)

**Course:** IE475: Artificial Intelligence  
**Institute:** Institute of Industrial Electronics Engineering (PCSIR), Karachi  
**Lab Manual:** AI Lab-Manual 2026

## Objective
To design an intelligent vacuum-cleaner agent using AI techniques. The agent cleans two rooms
(Room A and Room B) by perceiving its environment, deciding the next action, and performing
cleaning actions — i.e., to build a **rational agent**.

## Lab Description (as per manual)
1. **Environment Setup** – Two rooms with dirt at random locations.
2. **Agent Characteristics** – Perceive state → decide action → clean.
3. **Sensing and Acting** – sensing functions; actions: move left, move right, suck, stay idle.
4. **Decision-Making** – rule-based system.
5. **Learning (Optional)** – reinforcement learning can be added.
6. **Visualization** – display rooms, agent position and cleanliness status.

## Implementation
File: `vacuum_cleaner.py`

| Component | Class / Function |
|---|---|
| Environment | `VacuumEnvironment` (rooms A & B as cell lists) |
| Sensing | `VacuumEnvironment.sense()` |
| Acting | `move_left()`, `move_right()`, `suck()`, `stay_idle()` |
| Decision Making | `rule_based_agent()` — 4 rules |
| Visualization | `display()` |

### Rules used
- **R1:** If current cell is dirty → SUCK
- **R2:** Else if dirt exists to the left → MOVE LEFT
- **R3:** Else if dirt exists elsewhere → MOVE RIGHT
- **R4:** Else → IDLE (environment clean)

## How to Run
```
python vacuum_cleaner.py
```

## Sample Output
```
 INITIAL ENVIRONMENT
 Room A: [V][D][D][D]
 Room B: [D][_][D][_]
Step 1: perception=('A', 0, False) -> action=RIGHT
Step 2: perception=('A', 1, True)  -> action=SUCK
...
Cells cleaned : 6
Dirt remaining: 0
Both rooms are CLEAN. Agent finished its job.
```

## Conclusion
The rule-based vacuum-cleaner agent acts rationally: it always chooses the action that maximizes
cleanliness, cleans every dirty cell, and terminates with an idle action when both rooms are clean.
