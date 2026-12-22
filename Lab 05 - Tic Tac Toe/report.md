# Lab 5 — Tic-Tac-Toe Game

**Course:** IE475: Artificial Intelligence — IIEE (PCSIR), Karachi

## Objective
To implement the classic Tic-Tac-Toe game, gaining hands-on experience in designing a
simple game with game logic and user interaction.

## Description
A two-player game on a 3×3 grid. Players alternate placing 'X' and 'O', aiming to get
three symbols in a row — horizontally, vertically or diagonally.

## Working Steps (as per manual)
1. **Board representation** — 3×3 2D list (`new_board()`).
2. **Display** — `display()` prints the grid with separators.
3. **Player input** — `get_move()` reads row/column from the player.
4. **Validating moves** — `valid_move()` checks range and empty cell.
5. **Win / Draw check** — `check_winner()` checks 8 lines; `is_draw()` for full board.
6. **Switching players** — alternates `X` ↔ `O` each turn.
7. **Game loop** — `play_game()` runs until win or draw.
8. **User interface (optional)** — console UI with clear formatting.
9. **Testing** — `self_test()` asserts row win, diagonal win, false-win and draw cases.

## How to Run
```
python tic_tac_toe.py
```
Enter moves as `row column` (1–3), e.g. `2 3`.

## Sample Output
```
 X | O | X
---+---+---
 O | X | O
---+---+---
 O | X | O

🎉 Player X wins in 5 moves!
```

## Conclusion
The game correctly identifies all win conditions and draws, rejects invalid moves, and
switches players properly — covering every working step listed in the lab manual.
