#!/usr/bin/env python3
"""
Test file for snake.py
Run this to test all snake functionality
"""

import sys
import os
import pygame

# Add current directory to path to import snake_ai
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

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

def test_snake_initialization():
    """Test snake initialization"""
    print("Testing snake initialization...")
    s = snake()
    
    # Check initial body length
    assert len(s.body) == 3, f"Expected 3 body segments, got {len(s.body)}"
    
    # Check initial position (center of grid)
    expected_x = MockSnakeAI.GRID_COLS // 2
    expected_y = MockSnakeAI.GRID_ROWS // 2
    head = s.body[0]
    assert head == (expected_x, expected_y), f"Expected head at ({expected_x}, {expected_y}), got {head}"
    
    # Check initial direction
    assert s.direction == MockSnakeAI.RIGHT, f"Expected direction RIGHT, got {s.direction}"
    
    # Check grow_pending
    assert s.grow_pending == 0, f"Expected grow_pending 0, got {s.grow_pending}"
    
    print("✅ Snake initialization test passed!")

def test_snake_movement():
    """Test snake movement"""
    print("Testing snake movement...")
    s = snake()
    initial_head = s.body[0]
    
    # Move once
    s.move()
    new_head = s.body[0]
    
    # Check head moved in right direction
    expected_head = (initial_head[0] + 1, initial_head[1])  # RIGHT = (1, 0)
    assert new_head == expected_head, f"Expected head at {expected_head}, got {new_head}"
    
    # Check body length stayed same (no growth)
    assert len(s.body) == 3, f"Expected 3 body segments after move, got {len(s.body)}"
    
    print("✅ Snake movement test passed!")

def test_direction_change():
    """Test direction changing"""
    print("Testing direction change...")
    s = snake()
    
    # Change to UP
    s.set_direction(MockSnakeAI.UP)
    assert s.direction == MockSnakeAI.UP, f"Expected direction UP, got {s.direction}"
    
    # Try to change to opposite direction (should be ignored)
    s.set_direction(MockSnakeAI.DOWN)
    assert s.direction == MockSnakeAI.UP, f"Expected direction to stay UP, got {s.direction}"
    
    # Change to LEFT (valid)
    s.set_direction(MockSnakeAI.LEFT)
    assert s.direction == MockSnakeAI.LEFT, f"Expected direction LEFT, got {s.direction}"
    
    print("✅ Direction change test passed!")

def test_snake_growth():
    """Test snake growth"""
    print("Testing snake growth...")
    s = snake()
    initial_length = len(s.body)
    
    # Grow once
    s.grow()
    assert s.grow_pending == 1, f"Expected grow_pending 1, got {s.grow_pending}"
    
    # Move and check growth
    s.move()
    assert len(s.body) == initial_length + 1, f"Expected length {initial_length + 1}, got {len(s.body)}"
    assert s.grow_pending == 0, f"Expected grow_pending 0 after move, got {s.grow_pending}"
    
    print("✅ Snake growth test passed!")

def test_collision_detection():
    """Test collision detection"""
    print("Testing collision detection...")
    s = snake()
    
    # Test no collision initially
    assert not s.check_collision(), "Snake should not collide initially"
    
    # Test wall collision (move outside boundary)
    from collections import deque
    s.body = deque([(-1, 0)])  # Move outside left boundary
    assert s.check_collision(), "Snake should collide with wall at (-1, 0)"
    
    # Test self collision
    s.body = deque([(5, 5), (5, 4), (5, 3), (5, 5)])  # Head collides with body (last segment)
    assert s.check_collision(), "Snake should collide with itself"
    
    print("✅ Collision detection test passed!")

def test_occupied():
    """Test occupied position checking"""
    print("Testing occupied position...")
    s = snake()
    
    # Test head position
    head = s.body[0]
    assert s.occupied(head), f"Head position {head} should be occupied"
    
    # Test body position
    body_pos = s.body[1]
    assert s.occupied(body_pos), f"Body position {body_pos} should be occupied"
    
    # Test empty position
    empty_pos = (999, 999)
    assert not s.occupied(empty_pos), f"Empty position {empty_pos} should not be occupied"
    
    print("✅ Occupied position test passed!")

def test_draw_function():
    """Test draw function (basic check)"""
    print("Testing draw function...")
    s = snake()
    
    # Initialize pygame for testing
    pygame.init()
    screen = pygame.Surface((MockSnakeAI.GRID_COLS * MockSnakeAI.CELL_SIZE, 
                           MockSnakeAI.GRID_ROWS * MockSnakeAI.CELL_SIZE))
    
    # Test that draw doesn't crash
    try:
        s.draw(screen)
        print("✅ Draw function test passed!")
    except Exception as e:
        print(f"❌ Draw function test failed: {e}")
    finally:
        pygame.quit()

def run_all_tests():
    """Run all tests"""
    print("=" * 50)
    print("Running Snake Tests")
    print("=" * 50)
    
    try:
        test_snake_initialization()
        test_snake_movement()
        test_direction_change()
        test_snake_growth()
        test_collision_detection()
        test_occupied()
        test_draw_function()
        
        print("=" * 50)
        print("🎉 All tests passed!")
        print("=" * 50)
        
    except AssertionError as e:
        print(f"❌ Test failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
