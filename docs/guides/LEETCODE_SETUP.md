# LeetCode Practice Environment Setup

This is a simple devcontainer environment for practicing LeetCode problems in Python.

## Getting Started

### 1. Open in DevContainer

1. Make sure you have Docker Desktop running
2. Open this folder in VS Code
3. When prompted, click "Reopen in Container" (or use Command Palette: `Dev Containers: Reopen in Container`)
4. Wait for the container to build (first time only)

### 2. Create a New Problem

**Option A: Copy the template**
```bash
cd python/coding_practice_best_practices/practice_problems/problems/
cp problem_template.py your_problem_name.py
```

**Option B: Use the existing examples**
- See `two_sum.py` for a complete example
- See `sample_problem.py` for the original format

### 3. Write Your Solution

Edit your problem file:
```python
class YourProblem:
    def solution(self, input_param):
        # Your solution here
        pass

# Add test cases at the bottom
if __name__ == "__main__":
    problem = YourProblem()
    # Test cases here
```

### 4. Run Your Tests

**Method 1: Using Launch Configurations (Recommended)**
1. Open your problem file
2. Press `F5` or click the Run icon
3. Select one of these configurations:
   - **Run Current Python File** - Runs the currently open file
   - **Debug Current Python File** - Runs with full debugging support
   - **Run All Tests (pytest)** - Runs all pytest tests
   - **Run Sample Fibonacci Problem** - Example configuration

**Method 2: Using Terminal**
```bash
# Run a specific problem
python python/coding_practice_best_practices/practice_problems/problems/your_problem.py

# Or use pytest
pytest python/coding_practice_best_practices/test/ -v
```

**Method 3: Click the Play Button**
- Just click the ▶️ play button at the top right when you have a problem file open

## Adding Custom Launch Configurations

To add a launch config for a specific problem, edit `.vscode/launch.json`:

```json
{
  "name": "Run Your Problem Name",
  "type": "python",
  "request": "launch",
  "program": "${workspaceFolder}/python/coding_practice_best_practices/practice_problems/problems/your_problem.py",
  "console": "integratedTerminal",
  "cwd": "${workspaceFolder}",
  "justMyCode": true,
  "env": {
    "PYTHONPATH": "${workspaceFolder}"
  }
}
```

## Tips

- **Auto-formatting**: Files auto-format on save using Black (88 char line length)
- **Type checking**: Basic type checking is enabled with Pylance
- **Linting**: Flake8 is enabled to catch common issues
- **Debugging**: Set breakpoints and use F5 to debug your solutions
- **Testing**: Write tests directly in your problem file or create separate test files

## File Structure

```
practice-problems/
├── .devcontainer/
│   ├── devcontainer.json       # Container configuration
│   └── Dockerfile              # Python environment setup
├── .vscode/
│   ├── launch.json             # Run/debug configurations
│   └── settings.json           # Editor settings
└── python/
    └── coding_practice_best_practices/
        └── practice_problems/
            └── problems/
                ├── problem_template.py   # Template for new problems
                ├── two_sum.py           # Example problem
                └── sample_problem.py     # Original example
```

## Common Issues

**Q: Python interpreter not found**
A: The devcontainer sets Python to `/usr/local/bin/python`. If you're not in the container, reopen in container.

**Q: Tests aren't running**
A: Make sure you have the `if __name__ == "__main__"` block in your problem file.

**Q: Import errors**
A: The `PYTHONPATH` is set to the workspace folder. Use absolute imports from the workspace root.

## Happy Coding! 🚀

