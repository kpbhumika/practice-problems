# DevContainer Setup Guide

## What You Get

This devcontainer provides a complete, isolated Python development environment for LeetCode practice. Everything runs inside a Docker container, so your local machine stays clean.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│  Your Computer (macOS)                                      │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  VS Code (Host)                                      │  │
│  │                                                      │  │
│  │  ┌────────────────────────────────────────────────┐ │  │
│  │  │  Docker Container                              │ │  │
│  │  │  ┌──────────────────────────────────────────┐  │ │  │
│  │  │  │  Python 3.12 Environment                 │  │ │  │
│  │  │  │  - pytest (testing)                      │  │ │  │
│  │  │  │  - black (formatting)                    │  │ │  │
│  │  │  │  - flake8 (linting)                      │  │ │  │
│  │  │  │  - isort (import sorting)                │  │ │  │
│  │  │  └──────────────────────────────────────────┘  │ │  │
│  │  │                                                │ │  │
│  │  │  Your Code:                                    │ │  │
│  │  │  /workspace/python/...                        │ │  │
│  │  └────────────────────────────────────────────────┘ │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## File Structure & Purpose

```
practice-problems/
│
├── .devcontainer/
│   ├── devcontainer.json          # VS Code config for container
│   │                               # - Python extensions to install
│   │                               # - Settings for Python development
│   │                               # - Container startup commands
│   │
│   └── Dockerfile                 # Container build instructions
│                                   # - Python 3.12 base image
│                                   # - Install pytest, black, etc.
│                                   # - Create developer user
│
├── .vscode/
│   ├── launch.json                # Run/Debug configurations
│   │                               # Press F5 to use these!
│   │                               # - Run Current File
│   │                               # - Debug Current File
│   │                               # - Run Specific Problems
│   │                               # - Run All Tests
│   │
│   └── settings.json              # Editor settings
│                                   # - Python interpreter path
│                                   # - Format on save
│                                   # - Pytest configuration
│
└── python/
    └── coding_practice_best_practices/
        └── practice_problems/
            ├── problems/
            │   ├── problem_template.py    # Copy this!
            │   ├── two_sum.py            # Example
            │   └── sample_problem.py     # Example
            │
            └── test/
                └── test_sample_problems.py  # Pytest example
```

## How It Works

### 1. Container Lifecycle

```
Start Container → Install Extensions → Setup Python → Ready!
     ↓                    ↓                 ↓            ↓
  Docker Build    VS Code Extensions   pip packages   Code!
```

### 2. Running a Problem

```
Open Problem File → Press F5 → Select Config → Run Tests
     ↓                  ↓            ↓              ↓
your_problem.py    Launch Menu   Which to run?   See results
```

### 3. Code → Test → Debug Loop

```
┌──────────────┐
│ Write Code   │
└──────┬───────┘
       ↓
┌──────────────┐
│ Press F5     │ ← Run Current File
└──────┬───────┘
       ↓
┌──────────────┐
│ Tests Fail?  │
└──────┬───────┘
       ↓ Yes
┌──────────────┐
│ Set Breakpt  │ ← Click left of line number
└──────┬───────┘
       ↓
┌──────────────┐
│ Debug (F5)   │ ← Debug Current File config
└──────┬───────┘
       ↓
┌──────────────┐
│ Step Through │ ← F10 (over), F11 (into)
└──────┬───────┘
       ↓
┌──────────────┐
│ Fix & Retry  │
└──────────────┘
```

## Launch Configurations Explained

### "Run Current Python File" ⭐ MOST USEFUL

```json
{
  "name": "Run Current Python File",
  "program": "${file}",        // Whatever file is open
  "console": "integratedTerminal",
  "env": {
    "PYTHONPATH": "${workspaceFolder}"  // So imports work
  }
}
```

**When to use:** 99% of the time! Just open any problem file and press F5.

### "Debug Current Python File"

Same as above but with `justMyCode: false` - steps into library code too.

**When to use:** When you want to debug deeply and see what's happening inside Python itself.

### "Run All Tests (pytest)"

```json
{
  "module": "pytest",
  "args": ["-v", "--tb=short", "tests/"],
}
```

**When to use:** After solving multiple problems, run all tests at once.

### Custom Problem Configs

```json
{
  "name": "Run Two Sum Problem",
  "program": "${workspaceFolder}/.../two_sum.py",
}
```

**When to use:** For problems you revisit often - quick access from dropdown.

## Testing Patterns

### Pattern 1: Inline Tests (Recommended for LeetCode)

```python
class Solution:
    def solution(self, input_data):
        # Your solution
        pass

if __name__ == "__main__":
    sol = Solution()
    
    # Test 1
    assert sol.solution([1,2,3]) == 6
    print("✓ Test 1 passed")
    
    # Test 2
    assert sol.solution([]) == 0
    print("✓ Test 2 passed")
    
    print("All tests passed! 🎉")
```

**Pros:**
- Quick and simple
- Everything in one file
- Easy to run: just press F5
- Mirrors LeetCode format

### Pattern 2: Separate pytest Files

```python
# test/test_solution.py
from problems.solution import Solution

def test_case_1():
    sol = Solution()
    assert sol.solution([1,2,3]) == 6

def test_case_2():
    sol = Solution()
    assert sol.solution([]) == 0
```

**Pros:**
- Clean separation
- Better for many test cases
- Can use pytest fixtures
- Better for complex setups

**Run with:** F5 → "Run All Tests (pytest)"

## Keyboard Shortcuts

| Action | Shortcut | What It Does |
|--------|----------|--------------|
| Run/Debug | `F5` | Opens launch config menu |
| Run Without Debugging | `Ctrl+F5` | Runs without breakpoints |
| Toggle Breakpoint | `F9` | Add/remove breakpoint on current line |
| Step Over | `F10` | Execute line, don't enter functions |
| Step Into | `F11` | Execute line, enter into functions |
| Continue | `F5` | Continue to next breakpoint |
| Stop | `Shift+F5` | Stop debugging |

## Environment Details

### What's Installed

```dockerfile
# Base
Python 3.12

# Testing
pytest          # Test runner
pytest-cov      # Coverage reports

# Code Quality
black           # Auto-formatter (88 chars)
flake8          # Linter
isort           # Import sorter

# Build Tools
git             # Version control
build-essential # C/C++ compilers (for packages)
```

### Python Path

The `PYTHONPATH` is set to `/workspace` (the container's workspace root), which maps to your local project folder.

This means imports work like:
```python
from python.coding_practice_best_practices.practice_problems.problems.sample_problem import SampleFibonacciProblem
```

### User

The container runs as user `developer` (UID 1000) for security.

## Tips & Tricks

### 1. Quick Test Multiple Cases

```python
test_cases = [
    ([2,7,11,15], 9, [0,1]),
    ([3,2,4], 6, [1,2]),
    ([3,3], 6, [0,1]),
]

for i, (nums, target, expected) in enumerate(test_cases, 1):
    result = solution(nums, target)
    assert result == expected, f"Test {i} failed: expected {expected}, got {result}"
    print(f"✓ Test {i} passed")
```

### 2. Debug Print Helpers

```python
def debug_print(msg, *args):
    """Print only in debug mode."""
    if __debug__:
        print(f"[DEBUG] {msg}", *args)

# Usage
debug_print("Current value:", my_variable)
```

### 3. Time Your Solution

```python
import time

def solution(self, data):
    start = time.time()
    result = self.solve(data)
    elapsed = time.time() - start
    print(f"Took {elapsed*1000:.2f}ms")
    return result
```

### 4. Add Type Hints

```python
from typing import List, Optional, Dict

def solution(self, nums: List[int], target: int) -> List[int]:
    # Type hints help catch errors early!
    pass
```

## Common Issues & Solutions

### Issue: "No module named 'problems'"

**Cause:** Running file directly instead of through launch config.

**Solution:** Always use F5 → "Run Current Python File" which sets `PYTHONPATH`.

### Issue: Container won't start

**Cause:** Docker not running or connection issues.

**Solution:**
1. Check Docker Desktop is running
2. Try: Command Palette → "Dev Containers: Rebuild Container"
3. Check Docker has internet access for initial build

### Issue: Extensions not installed

**Cause:** Container built but extensions failed to install.

**Solution:**
1. Command Palette → "Developer: Reload Window"
2. Or rebuild: "Dev Containers: Rebuild Container"

### Issue: Tests run but imports fail

**Cause:** `PYTHONPATH` not set correctly.

**Solution:** Make sure you're using the launch configurations, not raw terminal commands.

## Advanced: Customization

### Add More Python Packages

Edit `.devcontainer/Dockerfile`:

```dockerfile
RUN pip install --upgrade pip && \
    pip install pytest black flake8 isort \
    numpy pandas  # Add your packages here
```

Then rebuild: Command Palette → "Dev Containers: Rebuild Container"

### Change Python Version

Edit `.devcontainer/Dockerfile`:

```dockerfile
FROM python:3.11-slim  # Change to 3.11, 3.10, etc.
```

### Add More VS Code Extensions

Edit `.devcontainer/devcontainer.json`:

```json
"extensions": [
  "ms-python.python",
  "your-extension-id-here"
]
```

## Summary

✅ **Do's:**
- Always open folder in devcontainer
- Use F5 to run problems
- Use "Run Current Python File" for quick testing
- Write tests in same file for simplicity
- Set breakpoints for debugging

❌ **Don'ts:**
- Don't run files with `python file.py` directly (PYTHONPATH issues)
- Don't install Python packages on your host machine
- Don't edit files outside the container
- Don't expect localhost to work (you're in a container!)

---

You're all set! Open a problem file and press F5 to get started! 🚀

