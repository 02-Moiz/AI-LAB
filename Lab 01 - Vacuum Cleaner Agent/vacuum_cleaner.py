"""
LAB 1: Vacuum-Cleaner Agent in Two Rooms (A and B)
Course: IE475 - Artificial Intelligence (IIEE, PCSIR Karachi)
Objective: Design a rational vacuum-cleaner agent that perceives the
           environment and cleans two rooms (Room A and Room B).
"""

import random

# ----------------------------------------------------------------------
# 1. Environment Setup: Two rooms, each a list of cells.
#    Cell value True  -> dirty
#    Cell value False -> clean
# ----------------------------------------------------------------------
class VacuumEnvironment:
    def __init__(self, room_a_cells=4, room_b_cells=4, dirt_prob=0.5):
        self.rooms = {
            "A": [random.random() < dirt_prob for _ in range(room_a_cells)],
            "B": [random.random() < dirt_prob for _ in range(room_b_cells)],
        }
        # Agent starts at Room A, cell 0
        self.location = ("A", 0)
        self.actions_taken = []
        self.cleaned_cells = 0

    # ---------------------- 3. Sensing -------------------------------
    def sense(self):
        """Returns (room, cell_index, is_dirty) for the current location."""
        room, cell = self.location
        return room, cell, self.rooms[room][cell]

    # ---------------------- Acting -----------------------------------
    def move_left(self):
        room, cell = self.location
        if cell > 0:
            self.location = (room, cell - 1)
        elif room == "B":          # wrap from B into A
            self.location = ("A", len(self.rooms["A"]) - 1)
        self.actions_taken.append("LEFT")

    def move_right(self):
        room, cell = self.location
        if cell < len(self.rooms[room]) - 1:
            self.location = (room, cell + 1)
        elif room == "A":          # wrap from A into B
            self.location = ("B", 0)
        self.actions_taken.append("RIGHT")

    def suck(self):
        room, cell = self.location
        if self.rooms[room][cell]:
            self.rooms[room][cell] = False
            self.cleaned_cells += 1
        self.actions_taken.append("SUCK")

    def stay_idle(self):
        self.actions_taken.append("IDLE")

    # ---------------------- Environment status -----------------------
    def is_all_clean(self):
        return not any(self.rooms["A"]) and not any(self.rooms["B"])

    def total_dirt(self):
        return sum(self.rooms["A"]) + sum(self.rooms["B"])

    def display(self):
        """6. Visualization - textual graphical representation."""
        room, cell = self.location
        for name in ("A", "B"):
            cells = []
            for i, dirty in enumerate(self.rooms[name]):
                marker = "D" if dirty else "_"
                if name == room and i == cell:
                    marker = "V"          # Vacuum (agent) position
                cells.append(f"[{marker}]")
            print(f" Room {name}: " + "".join(cells))
        print(f" Position: Room {room}, cell {cell} | "
              f"Dirt left: {self.total_dirt()}\n")


# ----------------------------------------------------------------------
# 4. Decision-Making: Rule-based rational agent
# ----------------------------------------------------------------------
def rule_based_agent(env):
    """Rules:
       R1: If current location is dirty  -> SUCK
       R2: Else if there is dirt to the LEFT  -> MOVE LEFT
       R3: Else if there is dirt to the RIGHT -> MOVE RIGHT
       R4: Else -> IDLE (environment is clean)
    """
    room, cell = env.location

    # R1 - dirty here?
    if env.rooms[room][cell]:
        return "SUCK"

    # R2 / R3 - any dirt anywhere?
    for i in range(cell - 1, -1, -1):            # search left in same room
        if env.rooms[room][i]:
            return "LEFT"
    if room == "A" and any(env.rooms["B"]):      # dirt in room B
        return "RIGHT"
    if room == "B":
        if any(env.rooms["A"]):
            return "LEFT"
        for i in range(cell + 1, len(env.rooms[room])):   # search right
            if env.rooms[room][i]:
                return "RIGHT"
    return "IDLE"


def run_agent(max_steps=100):
    env = VacuumEnvironment()
    print("=" * 60)
    print(" INITIAL ENVIRONMENT")
    print("=" * 60)
    env.display()

    for step in range(1, max_steps + 1):
        if env.is_all_clean():
            break
        action = rule_based_agent(env)
        print(f"Step {step}: perception={env.sense()} -> action={action}")
        if action == "SUCK":
            env.suck()
        elif action == "LEFT":
            env.move_left()
        elif action == "RIGHT":
            env.move_right()
        else:
            env.stay_idle()
        env.display()

    print("=" * 60)
    print(" RESULT")
    print("=" * 60)
    print(f"Cells cleaned : {env.cleaned_cells}")
    print(f"Dirt remaining: {env.total_dirt()}")
    print(f"Total actions : {len(env.actions_taken)}")
    print(f"Action trace  : {env.actions_taken}")
    print("Both rooms are CLEAN. Agent finished its job."
          if env.is_all_clean() else "Agent failed to clean everything.")


if __name__ == "__main__":
    random.seed(42)          # remove for random environments each run
    run_agent()
