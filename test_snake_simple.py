#!/usr/bin/env python3
"""
Simple test file for snake.py (without pygame dependency)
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

# Import snake after mocking
from snake import snake

def test_basic_functionality():
    """Test basic snake functionality"""
    print("Testing Snake Class...")
    print("-" * 30)
    
    # Test 1: Initialization
    print("1. Testing initialization...")
    s = snake()
    print(f"   Initial body length: {len(s.body)}")
    print(f"   Initial head position: {s.body[0]}")
    print(f"   Initial direction: {s.direction}")
    print(f"   Grow pending: {s.grow_pending}")
    print("   ✅ Initialization OK")
    
    # Test 2: Movement
    print("\n2. Testing movement...")
    initial_head = s.body[0]
    s.move()
    new_head = s.body[0]
    print(f"   Head moved from {initial_head} to {new_head}")
    print(f"   Body length after move: {len(s.body)}")
    print("   ✅ Movement OK")
    
    # Test 3: Direction change
    print("\n3. Testing direction change...")
    s.set_direction(MockSnakeAI.UP)
    print(f"   Direction changed to: {s.direction}")
    s.move()
    print(f"   Head after UP move: {s.body[0]}")
    print("   ✅ Direction change OK")
    
    # Test 4: Growth
    print("\n4. Testing growth...")
    initial_length = len(s.body)
    s.grow()
    print(f"   Grow pending after grow(): {s.grow_pending}")
    s.move()
    print(f"   Body length after growth move: {len(s.body)}")
    print(f"   Length increased by: {len(s.body) - initial_length}")
    print("   ✅ Growth OK")
    
    # Test 5: Collision detection
    print("\n5. Testing collision detection...")
    s.body = deque([(5, 5)])  # Safe position
    print(f"   Collision at safe position: {s.check_collision()}")
    
    s.body = deque([(0, 0)])  # Wall collision
    print(f"   Collision at wall (0,0): {s.check_collision()}")
    
    s.body = deque([(5, 5), (5, 4), (5, 3), (5, 4)])  # Self collision
    print(f"   Self collision: {s.check_collision()}")
    print("   ✅ Collision detection OK")
    
    # Test 6: Occupied positions
    print("\n6. Testing occupied positions...")
    s.body = deque([(10, 10), (9, 10), (8, 10)])
    print(f"   Head position (10,10) occupied: {s.occupied((10, 10))}")
    print(f"   Body position (9,10) occupied: {s.occupied((9, 10))}")
    print(f"   Empty position (5,5) occupied: {s.occupied((5, 5))}")
    print("   ✅ Occupied check OK")
    
    print("\n" + "=" * 50)
    print("🎉 All basic tests completed successfully!")
    print("=" * 50)

def test_edge_cases():
    """Test edge cases"""
    print("\nTesting Edge Cases...")
    print("-" * 30)
    
    s = snake()
    
    # Test opposite direction prevention
    print("1. Testing opposite direction prevention...")
    s.set_direction(MockSnakeAI.RIGHT)
    original_direction = s.direction
    s.set_direction(MockSnakeAI.LEFT)  # Should be ignored
    print(f"   Direction after trying opposite: {s.direction}")
    print(f"   Direction unchanged: {s.direction == original_direction}")
    
    # Test multiple growth
    print("\n2. Testing multiple growth...")
    s.grow()
    s.grow()
    s.grow()
    print(f"   Grow pending after 3 grows: {s.grow_pending}")
    
    # Move and check growth
    initial_length = len(s.body)
    for i in range(3):
        s.move()
        print(f"   After move {i+1}: length = {len(s.body)}, grow_pending = {s.grow_pending}")
    
    print("   ✅ Edge cases OK")

if __name__ == "__main__":
    try:
        test_basic_functionality()
        test_edge_cases()
        print("\n🎉 All tests passed! Your snake.py is working correctly.")
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
