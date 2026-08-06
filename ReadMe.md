# Retro Game Programming — a learn-by-building course

A hands-on tour of how classic arcade games are built, in Python + Pygame.
Each lesson is a complete, playable game that introduces a small set of new
concepts on top of the previous one. The code is written to be read: comments
explain the *game programming* ideas, not Python syntax.

## Setup

```bash
pip install -r requirements.txt
```

## Lessons

| # | Game | New concepts |
|---|------|--------------|
| 1 | [Pong](lesson01_pong/) | the game loop, drawing, input, AABB collision, scoring, game states |
| 2 | Snake *(coming)* | grid-based movement, game state as data, self-collision |
| 3 | Breakout *(coming)* | angle-based bouncing, levels, particles & "juice" |
| 4 | Space Invaders *(coming)* | enemy formations, projectiles, sprite animation |
| 5 | Platformer *(coming)* | gravity, jump physics, tile maps, camera scrolling |

## How to use each lesson

1. **Play it first**: `python lesson01_pong/pong.py`
2. Read `NOTES.md` in the lesson folder — it explains the concepts in prose.
3. Read the code top to bottom; it's ordered to be readable.
4. Break it. Change constants, invert a sign, delete a line, see what happens.
   That's where the learning is.
