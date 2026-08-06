# Lesson 1: Pong

**Play it:** `python pong.py` — W/S or arrow keys to move, SPACE to serve.
First to 5 wins.

Pong (1972) was one of the first commercially successful video games, and it
still contains, in miniature, almost everything a game is. Here are the five
ideas this lesson introduces. After reading this, read `pong.py` top to
bottom — it's ~200 lines and heavily commented.

## 1. The game loop

The single most important idea in game programming. A game is not
event-driven like a web app ("wait until the user does something"); it's a
loop that runs typically 60 times per second, forever:

```
while running:
    handle input        # what does the player want?
    update the world    # move things, check collisions, apply rules
    draw the world      # paint every object at its current position
    wait                # hold steady at 60 frames per second
```

Each pass through the loop produces one **frame**. Nothing on screen ever
"moves" — objects are simply drawn a few pixels away from where they were
last frame, and at 60 frames per second your brain fills in the motion, the
same trick film uses.

## 2. Movement is `position += velocity`

The ball has a position (`ball.x`, `ball.y`) and a velocity (`ball_vx`,
`ball_vy`) — how many pixels it moves per frame. Every update we just add
velocity to position. Bouncing is flipping the sign of one velocity
component. That one idea, repeated, is most of 2D game "physics".

## 3. Two kinds of input

- **Events** — "the space bar *was pressed* this frame". One-shot actions:
  serving, jumping, pausing. Consumed from a queue via `pygame.event.get()`.
- **Held state** — "is W down *right now*?" — checked fresh every frame via
  `pygame.key.get_pressed()`. Continuous actions: steering a paddle.

Using the wrong kind is a classic beginner bug (e.g. a jump that repeats
every frame while the key is held).

## 4. AABB collision detection

"Axis-Aligned Bounding Box" — do two non-rotated rectangles overlap? It's
the cheapest useful collision test, and `pygame.Rect.colliderect()` does it
for us. Two subtleties in the code worth noticing:

- After a hit we **push the ball outside the paddle**, otherwise it's still
  overlapping next frame, collides again, flips direction again, and buzzes
  around inside the paddle forever. "Resolving" a collision (separating the
  objects) matters as much as detecting it.
- The bounce angle depends on **where** the ball hits the paddle. That rule
  is not physics — it's game design, and it's what makes Pong a game of
  skill instead of a coin flip.

## 5. Game states

One variable, `state`, tells the loop which "screen" we're on: `"serve"`,
`"playing"`, or `"game_over"`. Input and updates behave differently in each.
This is a baby **state machine**, and every real game is organized this way
(menu → level → pause → cutscene → credits...).

## Experiments to try

Learning happens when you break things. In rough order of difficulty:

1. Make the game faster or slower (`BALL_SPEED`, `PADDLE_SPEED`, `FPS` —
   which of these changes *game speed* vs *smoothness*?).
2. Delete `clock.tick(FPS)`. What happens and why?
3. Delete the `ball.left = player.right` line, then hit the ball with the
   edge of a moving paddle. Watch it get stuck. Now you understand collision
   *resolution*.
4. Make the computer unbeatable. Now make it comically bad. Which constant
   is the whole difficulty system?
5. Two-player mode: make the right paddle keyboard-controlled too
   (up/down arrows for player 2, W/S for player 1).
6. Add a rally counter that shows how many paddle hits the current rally
   has survived.
7. Harder: give the ball spin — if the paddle is moving when it hits the
   ball, add some of the paddle's velocity to `ball_vy`.

## What's next

Lesson 2 is **Snake**: instead of pixel-by-pixel movement, the world becomes
a grid, and the snake's body is a Python list you push to and pop from —
game state as a data structure.
