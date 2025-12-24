# 🎯 LeetCode Study Plan System

A structured, progressive approach to mastering coding interviews through deliberate practice.

## 📚 Quick Start

1. **Read the guide**: Start with [STUDY_PLAN.md](docs/study_plan/STUDY_PLAN.md) for tips and strategies
2. **Browse problems**: Check [PROBLEMS.md](docs/study_plan/PROBLEMS.md) for the complete list
3. **Prepare a problem**: Ask Cursor AI to prepare any problem (e.g., "Prepare Two Sum")
4. **Solve it**: Write your solution and run tests
5. **Track progress**: Mark complete in [TRACKER.md](docs/study_plan/TRACKER.md)
6. **View stats**: Run `python generate_stats.py` and check [PROGRESS.md](docs/study_plan/PROGRESS.md)

## 📁 File Structure

```
.
├── README.md              # This file
├── generate_stats.py      # Statistics generator script
├── docs/
│   ├── study_plan/        # Study plan system
│   │   ├── STUDY_PLAN.md  # Study guide with tips and strategies
│   │   ├── PROBLEMS.md    # Complete list of 192 problems with details
│   │   ├── TRACKER.md     # Simple checklist (mark [X] when done)
│   │   └── PROGRESS.md    # Auto-generated progress dashboard
│   ├── guides/            # Setup and usage guides
│   └── reference/         # Reference materials
└── python/
    └── coding_practice_best_practices/
        └── practice_problems/
            └── two_sum/           # Generated problem folders
                ├── solution.py     # Your solution code
                ├── test.py         # Test cases
                ├── problem.md      # Problem details
                └── __init__.py     # Package init
```

## 🔄 Workflow

```mermaid
graph TD
    A[Browse docs/study_plan/PROBLEMS.md] --> B[Pick a problem]
    B --> C[Ask AI to prepare it]
    C --> D[Write solution in solution.py]
    D --> E[Run tests: pytest]
    E --> F{Tests pass?}
    F -->|No| D
    F -->|Yes| G[Mark complete in docs/study_plan/TRACKER.md]
    G --> H[Run: python generate_stats.py]
    H --> I[Check docs/study_plan/PROGRESS.md]
    I --> A
```

## 🎯 Study Plan Overview

**Total: 192 problems** organized into 4 phases:

- **Phase 1 (Easy)**: 60 problems - Foundation across all topics
- **Phase 2 (Medium)**: 70 problems - Deeper understanding
- **Phase 3 (Hard)**: 30 problems - Advanced mastery
- **Phase 4 (Mixed)**: 20 problems - Interview simulation

### Key Benefits

✅ **Early exposure** - Touch all major topics (Arrays, Trees, Graphs, DP) in Phase 1  
✅ **Progressive difficulty** - Build from fundamentals to mastery  
✅ **No gaps** - Won't miss important concepts even with slow progress  
✅ **Flexible pacing** - Work at your own speed (3-4 problems/week recommended)

## 🚀 Getting Started

### 1. Choose Your First Problem

Open [PROBLEMS.md](docs/study_plan/PROBLEMS.md) and start with Phase 1, Problem #1: Two Sum

### 2. Prepare the Problem

Ask Cursor AI:
```
"Prepare Two Sum"
```
or
```
"Prepare problem 1"
```

This generates:
- `solution.py` - Template with function signature
- `test.py` - Test cases ready to run
- `problem.md` - Full problem description
- `__init__.py` - Package setup

### 3. Solve the Problem

Edit `solution.py` and implement your solution:

```python
class TwoSum:
    def solution(self, nums: List[int], target: int) -> List[int]:
        # Your solution here
        pass
```

### 4. Run Tests

```bash
pytest python/coding_practice_best_practices/practice_problems/0001_two_sum/test.py -v
```

### 5. Track Your Progress

Open [TRACKER.md](docs/study_plan/TRACKER.md) and change:
```markdown
- [ ] 1. Two Sum
```
to:
```markdown
- [X] 1. Two Sum
```

### 6. Update Statistics

```bash
python generate_stats.py
```

### 7. View Your Progress

Open [PROGRESS.md](docs/study_plan/PROGRESS.md) to see:
- Overall completion percentage
- Progress by phase, difficulty, and category
- Milestones achieved
- Time estimates
- Personalized insights and recommendations

## 📊 Progress Dashboard Features

The auto-generated dashboard includes:

- 📈 **Visual progress bars** for each phase and category
- 🎯 **Completion statistics** by difficulty level
- 🔥 **Streaks and milestones** tracking
- ⏱️ **Time estimates** for completion
- 💡 **Personalized insights** on what to focus on next
- 📊 **Category breakdown** showing strengths and weaknesses

## 🎓 Study Tips

### For Beginners
- Start with Phase 1 and work sequentially
- Don't skip problems - each teaches important patterns
- Spend 20-30 minutes trying before looking at hints
- Review problems you found challenging after 1 week

### Time Commitment
At 3-4 problems per week:
- **Phase 1**: 4-5 months
- **Phase 2**: 5-6 months  
- **Phase 3**: 2-3 months
- **Phase 4**: 1-2 months
- **Total**: 12-15 months to interview-ready

### When Stuck
1. Work through examples manually
2. Review the problem tags for hints
3. Try solving a simpler version first
4. Read the problem description in `problem.md`
5. Ask for hints (not full solutions)

## 🏆 Milestones

- ⬜ First 10 problems
- ⬜ Quarter century (25)
- ⬜ Half century (50)
- ⬜ Complete Phase 1 (60 easy)
- ⬜ Century! (100)
- ⬜ Complete Phase 2 (130 total)
- ⬜ 150 problems strong
- ⬜ Complete Phase 3 (160 total)
- ⬜ All problems completed! (192)

## 📝 Notes

- This is a learning journey, not a race
- Consistency beats intensity
- Every problem solved makes you stronger
- Don't memorize solutions - understand patterns
- Practice explaining your approach out loud

## 🤝 Contributing

This is your personal study plan. Feel free to:
- Add notes in the files
- Adjust the pace to fit your schedule
- Revisit challenging problems
- Track additional metrics

## 📚 Documentation

### Study Plan System
- [STUDY_PLAN.md](docs/study_plan/STUDY_PLAN.md) - Study guide with tips and strategies
- [PROBLEMS.md](docs/study_plan/PROBLEMS.md) - Complete list of 192 problems
- [TRACKER.md](docs/study_plan/TRACKER.md) - Progress checklist (mark [X] when done)
- [PROGRESS.md](docs/study_plan/PROGRESS.md) - Auto-generated progress dashboard

### Guides
- [QUICKSTART.md](docs/guides/QUICKSTART.md) - Quick start guide
- [DEVCONTAINER_GUIDE.md](docs/guides/DEVCONTAINER_GUIDE.md) - Development container setup
- [LEETCODE_SETUP.md](docs/guides/LEETCODE_SETUP.md) - LeetCode integration setup
- [TEST_CONTAINER.md](docs/guides/TEST_CONTAINER.md) - Testing container guide

### Reference
- [CHEATSHEET.md](docs/reference/CHEATSHEET.md) - Algorithm and data structure cheat sheet

## 📖 Additional Resources

- **LeetCode**: https://leetcode.com
- **NeetCode**: Video explanations for common patterns
- **Visualgo**: Algorithm visualizations
- **Big-O Cheat Sheet**: Complexity reference

---

**Ready to start?** Open [STUDY_PLAN.md](docs/study_plan/STUDY_PLAN.md) and begin your journey! 🚀
