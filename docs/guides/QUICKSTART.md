# LeetCode Practice - Quick Start Guide

## 🚀 Setup (One Time)

1. **Open in DevContainer**
   - Make sure Docker Desktop is running
   - Open this folder in VS Code
   - Click "Reopen in Container" when prompted
   - Wait for the build to complete (~2-3 minutes first time)

## 📝 Solving a New Problem

### Step 1: Create Your Problem File

```bash
cd python/coding_practice_best_practices/practice_problems/problems/
cp problem_template.py reverse_string.py
```

### Step 2: Write Your Solution

Open `reverse_string.py` and implement your solution:

```python
class ReverseString:
    def solution(self, s: str) -> str:
        # Your solution here
        return s[::-1]

# Add test cases
if __name__ == "__main__":
    problem = ReverseString()
    
    result = problem.solution("hello")
    expected = "olleh"
    assert result == expected
    print("✓ Test passed!")
```

### Step 3: Run Your Tests

**Choose any method:**

1. **Press F5** → Select "Run Current Python File"
2. **Click the ▶️ button** at the top right
3. **Use the terminal**: `python python/coding_practice_best_practices/practice_problems/problems/reverse_string.py`

## 🎯 Available Launch Configurations

When you press `F5` or click Run & Debug, you'll see:

- **Run Current Python File** ⭐ - Most used, runs whatever file is open
- **Debug Current Python File** - Same but with debugging
- **Run Sample Fibonacci Problem** - Example to test setup
- **Run Two Sum Problem** - Another example
- **Run All Tests (pytest)** - Runs all tests in the test directory

## 💡 Tips & Tricks

### 1. Add Your Own Launch Config

Edit `.vscode/launch.json` to add a permanent config for your problem:

```json
{
  "name": "Run Reverse String",
  "type": "python",
  "request": "launch",
  "program": "${workspaceFolder}/python/coding_practice_best_practices/practice_problems/problems/reverse_string.py",
  "console": "integratedTerminal",
  "cwd": "${workspaceFolder}",
  "justMyCode": true,
  "env": {
    "PYTHONPATH": "${workspaceFolder}"
  }
}
```

### 2. Use Debugging

- Set breakpoints by clicking left of line numbers
- Press F5 and select "Debug Current Python File"
- Use F10 (step over), F11 (step into), F5 (continue)

### 3. Multiple Test Cases

```python
if __name__ == "__main__":
    problem = YourProblem()
    
    test_cases = [
        (input1, expected1),
        (input2, expected2),
        (input3, expected3),
    ]
    
    for i, (input_data, expected) in enumerate(test_cases, 1):
        result = problem.solution(input_data)
        assert result == expected, f"Test {i} failed!"
        print(f"✓ Test {i} passed")
    
    print(f"\nAll {len(test_cases)} tests passed! 🎉")
```

## 📚 Examples

Check these files for complete examples:
- `sample_problem.py` - Fibonacci with multiple test cases
- `two_sum.py` - Classic LeetCode problem with detailed tests
- `problem_template.py` - Empty template to copy

## 🔧 Troubleshooting

**Problem: "No Python interpreter found"**
- Solution: Make sure you're inside the devcontainer (bottom-left should say "Dev Container: LeetCode Practice Environment")

**Problem: "Module not found"**
- Solution: The PYTHONPATH is set in launch configs. Always run via F5 or the launch configurations.

**Problem: "Container won't start"**
- Solution: Check Docker Desktop is running and you have internet connection for the first build.

## 🎓 Workflow Summary

1. Copy template → Name it after your problem
2. Implement solution in the `solution()` method
3. Add test cases in `if __name__ == "__main__"` block
4. Press F5 → Select "Run Current Python File"
5. See results in terminal
6. Repeat until all tests pass! ✅

Happy coding! 🚀

