# Testing the DevContainer Setup

## Prerequisites

1. **Start Docker Desktop**
   - Open Docker Desktop application
   - Wait until it shows "Docker Desktop is running" (green icon in menu bar)

## Method 1: Using VS Code (Recommended)

1. **Open in DevContainer**
   ```
   - Open VS Code
   - File → Open Folder → Select this folder
   - Click "Reopen in Container" when prompted
   - Or: Cmd+Shift+P → "Dev Containers: Reopen in Container"
   ```

2. **Wait for Build**
   - First time: ~2-3 minutes
   - You'll see build progress in the terminal
   - Wait for "Devcontainer environment ready!" message

3. **Run Verification**
   ```bash
   # Inside the container terminal
   ./verify_setup.sh
   ```

4. **Test the Launch Configurations**
   ```
   - Open: python/coding_practice_best_practices/practice_problems/problems/sample_problem.py
   - Press F5
   - Select "Run Current Python File"
   - Should see all tests pass! ✅
   ```

## Method 2: Manual Docker Build (For Testing)

If you want to test the Docker build manually:

```bash
# Build the image
cd /Users/vidya/codebase/practice-problems
docker build -t leetcode-practice:test -f .devcontainer/Dockerfile .

# Run the container
docker run -it --rm \
  -v "$(pwd)":/workspace \
  -w /workspace \
  leetcode-practice:test \
  bash

# Inside the container, run:
python --version
pip list
python /workspace/python/coding_practice_best_practices/practice_problems/problems/sample_problem.py
```

## Expected Results

### ✅ Success Indicators

1. **Container builds without errors**
2. **Python 3.12 is installed**
3. **All packages installed**: pytest, black, flake8, isort
4. **Sample problem runs and passes all tests**
5. **F5 launches correctly** and runs the code

### ❌ Common Issues

**Issue: "Cannot connect to Docker daemon"**
- Solution: Start Docker Desktop

**Issue: "Build fails with network error"**
- Solution: Check internet connection, try again

**Issue: "Extensions not loading"**
- Solution: Reload window (Cmd+Shift+P → "Developer: Reload Window")

**Issue: "Python interpreter not found"**
- Solution: Make sure you're inside the devcontainer (check bottom-left corner)

## Verification Checklist

After opening in devcontainer, verify:

- [ ] Bottom-left shows "Dev Container: LeetCode Practice Environment"
- [ ] Python version shows 3.12.x
- [ ] Terminal opens to `/workspace`
- [ ] Can run: `python --version`
- [ ] Can run: `pytest --version`
- [ ] Sample problem runs successfully
- [ ] F5 shows launch configurations
- [ ] Code formats on save (Shift+Alt+F)

## Quick Test Commands

```bash
# Check Python
python --version

# Check packages
pip list | grep pytest

# Run sample problem
python python/coding_practice_best_practices/practice_problems/problems/sample_problem.py

# Run tests
pytest python/coding_practice_best_practices/test/ -v

# Format a file
black python/coding_practice_best_practices/practice_problems/problems/sample_problem.py

# Lint a file
flake8 python/coding_practice_best_practices/practice_problems/problems/sample_problem.py
```

## What to Do After Verification

1. **Copy the template**
   ```bash
   cd python/coding_practice_best_practices/practice_problems/problems/
   cp problem_template.py my_first_problem.py
   ```

2. **Write your solution**

3. **Press F5 → "Run Current Python File"**

4. **Start practicing!** 🚀

---

If everything works, you're all set! Check `QUICKSTART.md` for your next steps.

