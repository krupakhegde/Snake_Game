# Snake Game (Python + pygame)

A classic Snake game built to practise Python fundamentals.

![Gameplay screenshot](screenshots/gameplay.png)

## Features
- Arrow-key controls snake's movement with protection against 180-degree turns
- Food spawning at random positions (never on the snake)
- Constant Score display, game over screen, and restarts with Space button

## How to run
1. Install Python 3.10 or newer
2. `pip install -r requirements.txt`
3. `python main.py`

## How it works
The snake is a list of (x, y) positions. Each frame, a new head is added in
the direction of travel and the tail is removed, unless the head reaches the
food, in which case the snake grows. The game ends if the head leaves the
window (wall) or hits the body.

## What I learned
- the capitalisation caused error in running, the indentation of pygame.quit()
- A duplicated insert line made the game end on the first frame, because the head was already in the snake

## Known limitations and next steps
- Two quick key presses in one frame can still reverse the snake
- The snake cannot move into the cell its tail is leaving
- Ideas: speed up with each next levels, introduce obstacles, snake can pass through walls and back on another end

## Sources
- pygame documentation: https://www.pygame.org/docs/