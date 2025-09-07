#!/usr/bin/env python3
"""
Test runner for snake.py
"""

import subprocess
import sys
import os

def run_test(test_file):
    """Run a test file and return success status"""
    print(f"Running {test_file}...")
    print("=" * 50)
    
    try:
        result = subprocess.run([sys.executable, test_file], 
                              capture_output=True, 
                              text=True, 
                              cwd=os.path.dirname(os.path.abspath(__file__)))
        
        print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        
        return result.returncode == 0
    except Exception as e:
        print(f"Error running {test_file}: {e}")
        return False

def main():
    """Run all tests"""
    print("Snake AI Testing Suite")
    print("=" * 50)
    
    tests = [
        "test_snake_simple.py",
        "test_snake.py"
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if os.path.exists(test):
            success = run_test(test)
            if success:
                passed += 1
                print(f"✅ {test} PASSED")
            else:
                print(f"❌ {test} FAILED")
        else:
            print(f"⚠️  {test} not found")
        print()
    
    print("=" * 50)
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed!")
        return 0
    else:
        print("❌ Some tests failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())
