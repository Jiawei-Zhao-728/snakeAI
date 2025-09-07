# Snake AI

A Snake game with AI-powered pathfinding using BFS (Breadth-First Search) algorithm.

## Features

- **Intelligent AI**: Uses BFS pathfinding to find optimal routes to food
- **Collision Avoidance**: AI avoids walls and self-collision
- **Safe Movement**: AI checks for safe moves to prevent trapping itself
- **Interactive Controls**: Toggle AI on/off, restart game
- **Visual Feedback**: Different colors for snake head and body

## File Structure

```
snake_ai/
├── snake_ai.py   # Main game file with pygame integration
├── snake.py      # Snake class with movement and collision logic
├── food.py       # Food placement and collision detection
├── ai.py         # BFS pathfinding algorithm
├── requirements.txt  # Dependencies
└── README.md     # This file
```

## Installation

1. Install Python 3.7 or higher
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Quick Start

```bash
# Clone or download the project
# Navigate to the project directory
cd snake_AI

# Install dependencies
pip install -r requirements.txt

# Run the game
python snake_ai.py
```

That's it! The AI will start playing Snake automatically.

## How to Run

### Prerequisites

Make sure you have Python 3.7+ installed on your system.

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the Game

```bash
python snake_ai.py
```

### Step 3: Play the Game

- The game will start automatically with AI enabled
- Watch the AI play Snake using intelligent pathfinding
- Use the controls below to interact with the game

### Alternative: Run with Manual Control

If you want to play manually first:

1. Start the game: `python snake_ai.py`
2. Press **SPACE** to disable AI
3. Use arrow keys to control the snake manually
4. Press **SPACE** again to re-enable AI

## Controls

- **ESC**: Quit the game
- **R**: Restart game (when game over)
- **SPACE**: Toggle AI on/off

## How the AI Works

The AI uses a sophisticated strategy combining BFS pathfinding and intelligent decision-making:

### Primary Strategy: BFS Pathfinding

1. **Find Optimal Path**: Uses BFS to calculate the shortest path from snake head to food
2. **Avoid Obstacles**: Considers walls and snake body as obstacles
3. **Safe Movement**: Only takes paths that don't lead to immediate danger

### Fallback Strategy: Smart Decision Making

When no direct path to food exists, the AI uses a scoring system that considers:

- **Distance to Food**: Prioritizes moves that get closer to food
- **Available Space**: Prefers areas with more free space
- **Corner Avoidance**: Avoids corners that might lead to dead ends
- **Dead End Detection**: Prevents moves that would trap the snake (when snake is long)
- **Anti-Looping**: Avoids repeating the same direction too frequently
- **Randomness**: Adds slight randomness to prevent predictable patterns

### Adaptive Behavior

- **Short Snake**: More aggressive pursuit of food, takes calculated risks
- **Long Snake**: More cautious, prioritizes safety and space over immediate food pursuit

## Game Mechanics

- Snake grows by 1 segment when eating food
- Food respawns at random locations (avoiding snake body)
- Game ends when snake hits walls or itself
- Score increases by 10 points per food eaten

## Customization

You can modify the game by changing these parameters in `snake_ai.py`:

- `width` and `height`: Game area size in cells
- `cell_size`: Size of each cell in pixels
- `ai_speed`: AI movement speed (FPS)

## Troubleshooting

### Common Issues

**"ModuleNotFoundError: No module named 'pygame'"**

```bash
pip install pygame
```

**"python: command not found"**

- Make sure Python is installed and added to your PATH
- Try using `python3` instead of `python`

**Game window doesn't appear**

- Check if pygame is properly installed: `python -c "import pygame; print(pygame.version.ver)"`
- Make sure you're running the command from the correct directory

**AI seems stuck or not moving**

- Press **SPACE** to toggle AI off and on
- Press **R** to restart the game

## Requirements

- Python 3.7+
- pygame 2.1.0+
