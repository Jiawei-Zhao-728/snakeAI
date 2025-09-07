#!/usr/bin/env python3
"""
Debug collision detection
"""

import sys
import os
from collections import deque

# Mock snake_ai constants for testing
class MockSnakeAI:
    GRID_COLS = 28
    GRID_ROWS = 20
    CELL_SIZE = 24
    RIGHT = (1, 0)
    LEFT = (-1, 0)
    UP = (0, -1)
    DOWN = (0, 1)
    HEAD_COLOR = (0, 240, 160)
    SNAKE_COLOR = (28, 28, 28)

# Replace snake_ai module with mock
sys.modules['snake_ai'] = MockSnakeAI

from snake import snake

def debug_collision():
    s = snake()
    
    print("Debugging collision detection...")
    print(f"Grid size: {MockSnakeAI.GRID_COLS} x {MockSnakeAI.GRID_ROWS}")
    print(f"Initial head: {s.body[0]}")
    print(f"Initial collision: {s.check_collision()}")
    
    # Test wall collision
    print("\nTesting wall collision at (0, 0)...")
    s.body = deque([(0, 0)])
    head_x, head_y = s.body[0]
    print(f"Head position: ({head_x}, {head_y})")
    print(f"Boundary check: x<0={head_x < 0}, x>={MockSnakeAI.GRID_COLS}={head_x >= MockSnakeAI.GRID_COLS}")
    print(f"Boundary check: y<0={head_y < 0}, y>={MockSnakeAI.GRID_ROWS}={head_y >= MockSnakeAI.GRID_ROWS}")
    print(f"Collision result: {s.check_collision()}")
    
    # Test safe position
    print("\nTesting safe position at (5, 5)...")
    s.body = deque([(5, 5)])
    head_x, head_y = s.body[0]
    print(f"Head position: ({head_x}, {head_y})")
    print(f"Boundary check: x<0={head_x < 0}, x>={MockSnakeAI.GRID_COLS}={head_x >= MockSnakeAI.GRID_COLS}")
    print(f"Boundary check: y<0={head_y < 0}, y>={MockSnakeAI.GRID_ROWS}={head_y >= MockSnakeAI.GRID_ROWS}")
    print(f"Collision result: {s.check_collision()}")

if __name__ == "__main__":
    debug_collision()
