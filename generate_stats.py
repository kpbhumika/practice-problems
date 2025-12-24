#!/usr/bin/env python3
"""
Progress Statistics Generator for LeetCode Study Plan

This script reads docs/study_plan/TRACKER.md and generates docs/study_plan/PROGRESS.md with comprehensive statistics.
"""

import re
from collections import defaultdict
from datetime import datetime
from typing import Dict, List, Tuple

# Problem data: number -> (name, difficulty, tags)
PROBLEMS_DATA = {
    # Phase 1: Easy
    1: ("Two Sum", "Easy", ["Array", "Hash Table"]),
    2: ("Remove Duplicates from Sorted Array", "Easy", ["Array", "Two Pointers"]),
    3: ("Remove Element", "Easy", ["Array", "Two Pointers"]),
    4: ("Merge Sorted Array", "Easy", ["Array", "Two Pointers"]),
    5: ("Best Time to Buy and Sell Stock", "Easy", ["Array", "Dynamic Programming"]),
    6: ("Contains Duplicate", "Easy", ["Array", "Hash Table"]),
    7: ("Missing Number", "Easy", ["Array", "Math"]),
    8: ("Move Zeroes", "Easy", ["Array", "Two Pointers"]),
    9: ("Max Consecutive Ones", "Easy", ["Array"]),
    10: ("Maximum Subarray", "Easy", ["Array", "Dynamic Programming"]),
    11: ("Longest Common Prefix", "Easy", ["String"]),
    12: ("Valid Palindrome", "Easy", ["String", "Two Pointers"]),
    13: ("Reverse String", "Easy", ["String", "Two Pointers"]),
    14: ("First Unique Character in a String", "Easy", ["String", "Hash Table"]),
    15: ("Is Subsequence", "Easy", ["String", "Two Pointers"]),
    16: ("Reverse Words in a String III", "Easy", ["String"]),
    17: ("Happy Number", "Easy", ["Hash Table", "Math"]),
    18: ("Valid Anagram", "Easy", ["String", "Hash Table"]),
    19: ("Intersection of Two Arrays", "Easy", ["Array", "Hash Table"]),
    20: ("Intersection of Two Arrays II", "Easy", ["Array", "Hash Table"]),
    21: ("Ransom Note", "Easy", ["String", "Hash Table"]),
    22: ("Single Number", "Easy", ["Array", "Bit Manipulation"]),
    23: ("Merge Two Sorted Lists", "Easy", ["Linked List", "Recursion"]),
    24: ("Remove Duplicates from Sorted List", "Easy", ["Linked List"]),
    25: ("Linked List Cycle", "Easy", ["Linked List", "Two Pointers"]),
    26: ("Intersection of Two Linked Lists", "Easy", ["Linked List", "Two Pointers"]),
    27: ("Reverse Linked List", "Easy", ["Linked List", "Recursion"]),
    28: ("Valid Parentheses", "Easy", ["String", "Stack"]),
    29: ("Implement Queue using Stacks", "Easy", ["Stack", "Queue"]),
    30: ("Implement Stack using Queues", "Easy", ["Stack", "Queue"]),
    31: ("Next Greater Element I", "Easy", ["Array", "Stack"]),
    32: ("Number of Recent Calls", "Easy", ["Queue"]),
    33: ("Binary Tree Inorder Traversal", "Easy", ["Tree", "DFS"]),
    34: ("Same Tree", "Easy", ["Tree", "DFS"]),
    35: ("Symmetric Tree", "Easy", ["Tree", "DFS"]),
    36: ("Maximum Depth of Binary Tree", "Easy", ["Tree", "DFS"]),
    37: ("Convert Sorted Array to BST", "Easy", ["Tree", "BST"]),
    38: ("Balanced Binary Tree", "Easy", ["Tree", "DFS"]),
    39: ("Invert Binary Tree", "Easy", ["Tree", "DFS"]),
    40: ("Flood Fill", "Easy", ["Array", "DFS"]),
    41: ("Find the Town Judge", "Easy", ["Graph"]),
    42: ("Find if Path Exists in Graph", "Easy", ["Graph", "DFS"]),
    43: ("Island Perimeter", "Easy", ["Array", "DFS"]),
    44: ("Search Insert Position", "Easy", ["Array", "Binary Search"]),
    45: ("Sqrt(x)", "Easy", ["Math", "Binary Search"]),
    46: ("Binary Search", "Easy", ["Array", "Binary Search"]),
    47: ("Climbing Stairs", "Easy", ["Dynamic Programming", "Math"]),
    48: ("Pascal's Triangle", "Easy", ["Array", "Dynamic Programming"]),
    49: ("Fibonacci Number", "Easy", ["Dynamic Programming", "Recursion"]),
    50: ("Min Cost Climbing Stairs", "Easy", ["Dynamic Programming"]),
    51: ("N-th Tribonacci Number", "Easy", ["Dynamic Programming"]),
    52: ("Letter Combinations of a Phone Number", "Easy", ["String", "Backtracking"]),
    53: ("Binary Watch", "Easy", ["Backtracking", "Bit Manipulation"]),
    54: ("Plus One", "Easy", ["Array", "Math"]),
    55: ("Number of 1 Bits", "Easy", ["Bit Manipulation"]),
    56: ("Roman to Integer", "Easy", ["String", "Math"]),
    57: ("Majority Element", "Easy", ["Array", "Hash Table"]),
    58: ("Find All Numbers Disappeared in an Array", "Easy", ["Array", "Hash Table"]),
    59: ("Diameter of Binary Tree", "Easy", ["Tree", "DFS"]),
    60: ("Subtree of Another Tree", "Easy", ["Tree", "DFS"]),
    # Phase 2: Medium
    61: (
        "Longest Substring Without Repeating Characters",
        "Medium",
        ["String", "Hash Table", "Sliding Window"],
    ),
    62: ("3Sum", "Medium", ["Array", "Two Pointers"]),
    63: ("Search in Rotated Sorted Array", "Medium", ["Array", "Binary Search"]),
    64: ("Rotate Image", "Medium", ["Array", "Matrix"]),
    65: ("Merge Intervals", "Medium", ["Array", "Sorting"]),
    66: ("Sort Colors", "Medium", ["Array", "Two Pointers"]),
    67: ("Product of Array Except Self", "Medium", ["Array"]),
    68: ("Find the Duplicate Number", "Medium", ["Array", "Two Pointers"]),
    69: ("Find All Duplicates in an Array", "Medium", ["Array", "Hash Table"]),
    70: ("Subarray Sum Equals K", "Medium", ["Array", "Hash Table"]),
    71: ("Longest Palindromic Substring", "Medium", ["String", "Dynamic Programming"]),
    72: ("String to Integer (atoi)", "Medium", ["String"]),
    73: ("Group Anagrams", "Medium", ["String", "Hash Table"]),
    74: ("Reverse Words in a String", "Medium", ["String", "Two Pointers"]),
    75: ("String Compression", "Medium", ["String", "Two Pointers"]),
    76: ("LRU Cache", "Medium", ["Hash Table", "Linked List"]),
    77: ("Longest Consecutive Sequence", "Medium", ["Array", "Hash Table"]),
    78: ("Top K Frequent Elements", "Medium", ["Array", "Hash Table", "Heap"]),
    79: ("Insert Delete GetRandom O(1)", "Medium", ["Array", "Hash Table"]),
    80: ("4Sum II", "Medium", ["Array", "Hash Table"]),
    81: ("Continuous Subarray Sum", "Medium", ["Array", "Hash Table"]),
    82: ("Contiguous Array", "Medium", ["Array", "Hash Table"]),
    83: ("Find Duplicate File in System", "Medium", ["String", "Hash Table"]),
    84: ("Map Sum Pairs", "Medium", ["Hash Table", "Trie"]),
    85: ("Time Based Key-Value Store", "Medium", ["Hash Table", "Binary Search"]),
    86: ("Add Two Numbers", "Medium", ["Linked List", "Math"]),
    87: ("Remove Nth Node From End of List", "Medium", ["Linked List", "Two Pointers"]),
    88: ("Swap Nodes in Pairs", "Medium", ["Linked List", "Recursion"]),
    89: ("Rotate List", "Medium", ["Linked List", "Two Pointers"]),
    90: ("Copy List with Random Pointer", "Medium", ["Linked List", "Hash Table"]),
    91: ("Linked List Cycle II", "Medium", ["Linked List", "Two Pointers"]),
    92: ("Simplify Path", "Medium", ["String", "Stack"]),
    93: ("Evaluate Reverse Polish Notation", "Medium", ["Array", "Stack"]),
    94: ("Basic Calculator II", "Medium", ["String", "Stack"]),
    95: ("Flatten Nested List Iterator", "Medium", ["Stack", "Tree"]),
    96: ("Decode String", "Medium", ["String", "Stack"]),
    97: ("Daily Temperatures", "Medium", ["Array", "Stack"]),
    98: ("Validate Binary Search Tree", "Medium", ["Tree", "BST"]),
    99: ("Binary Tree Level Order Traversal", "Medium", ["Tree", "BFS"]),
    100: (
        "Construct Binary Tree from Preorder and Inorder",
        "Medium",
        ["Tree", "Array"],
    ),
    101: ("Flatten Binary Tree to Linked List", "Medium", ["Tree", "DFS"]),
    102: ("Binary Tree Right Side View", "Medium", ["Tree", "BFS"]),
    103: ("Kth Smallest Element in a BST", "Medium", ["Tree", "BST"]),
    104: ("Lowest Common Ancestor of a Binary Tree", "Medium", ["Tree", "DFS"]),
    105: ("Serialize and Deserialize Binary Tree", "Medium", ["Tree", "DFS"]),
    106: ("Path Sum III", "Medium", ["Tree", "DFS"]),
    107: ("Number of Islands", "Medium", ["Array", "DFS", "Graph"]),
    108: ("Course Schedule", "Medium", ["Graph", "DFS"]),
    109: ("Clone Graph", "Medium", ["Graph", "DFS"]),
    110: ("Coin Change", "Medium", ["Dynamic Programming"]),
    111: ("Pacific Atlantic Water Flow", "Medium", ["Array", "DFS"]),
    112: ("Rotting Oranges", "Medium", ["Array", "BFS"]),
    113: (
        "Find First and Last Position of Element",
        "Medium",
        ["Array", "Binary Search"],
    ),
    114: ("Search a 2D Matrix", "Medium", ["Array", "Binary Search"]),
    115: ("Find Peak Element", "Medium", ["Array", "Binary Search"]),
    116: ("Search a 2D Matrix II", "Medium", ["Array", "Binary Search"]),
    117: (
        "Kth Smallest Element in a Sorted Matrix",
        "Medium",
        ["Array", "Binary Search"],
    ),
    118: ("Unique Paths", "Medium", ["Dynamic Programming", "Math"]),
    119: ("Minimum Path Sum", "Medium", ["Array", "Dynamic Programming"]),
    120: ("Decode Ways", "Medium", ["String", "Dynamic Programming"]),
    121: ("Word Break", "Medium", ["String", "Dynamic Programming"]),
    122: ("House Robber", "Medium", ["Array", "Dynamic Programming"]),
    123: ("House Robber II", "Medium", ["Array", "Dynamic Programming"]),
    124: ("Longest Increasing Subsequence", "Medium", ["Array", "Dynamic Programming"]),
    125: ("Coin Change", "Medium", ["Array", "Dynamic Programming"]),
    126: ("Partition Equal Subset Sum", "Medium", ["Array", "Dynamic Programming"]),
    127: ("Generate Parentheses", "Medium", ["String", "Backtracking"]),
    128: ("Combination Sum", "Medium", ["Array", "Backtracking"]),
    129: ("Combination Sum II", "Medium", ["Array", "Backtracking"]),
    130: ("Permutations", "Medium", ["Array", "Backtracking"]),
    131: ("Subsets", "Medium", ["Array", "Backtracking"]),
    132: ("Word Search", "Medium", ["Array", "Backtracking"]),
    133: ("Subsets II", "Medium", ["Array", "Backtracking"]),
    134: ("Kth Largest Element in an Array", "Medium", ["Array", "Heap"]),
    135: ("Meeting Rooms II", "Medium", ["Array", "Heap"]),
    136: ("Find Median from Data Stream", "Medium", ["Heap"]),
    137: ("Find K Pairs with Smallest Sums", "Medium", ["Array", "Heap"]),
    138: ("Next Permutation", "Medium", ["Array"]),
    139: ("Game of Life", "Medium", ["Array", "Matrix"]),
    140: ("Water and Jug Problem", "Medium", ["Math", "DFS"]),
    141: ("Shuffle an Array", "Medium", ["Array", "Math"]),
    142: ("Task Scheduler", "Medium", ["Array", "Greedy"]),
    # Phase 3: Hard
    143: ("Median of Two Sorted Arrays", "Hard", ["Array", "Binary Search"]),
    144: ("Trapping Rain Water", "Hard", ["Array", "Two Pointers"]),
    145: (
        "Minimum Window Substring",
        "Hard",
        ["String", "Hash Table", "Sliding Window"],
    ),
    146: ("Sliding Window Maximum", "Hard", ["Array", "Queue"]),
    147: ("Minimum Cost to Merge Stones", "Hard", ["Array", "Dynamic Programming"]),
    148: (
        "Substring with Concatenation of All Words",
        "Hard",
        ["String", "Hash Table"],
    ),
    149: ("Max Points on a Line", "Hard", ["Array", "Hash Table"]),
    150: ("Merge k Sorted Lists", "Hard", ["Linked List", "Heap"]),
    151: ("Reverse Nodes in k-Group", "Hard", ["Linked List", "Recursion"]),
    152: ("Binary Tree Maximum Path Sum", "Hard", ["Tree", "DFS"]),
    153: ("Binary Tree Postorder Traversal", "Hard", ["Tree", "DFS"]),
    154: ("Serialize and Deserialize Binary Tree", "Hard", ["Tree", "DFS"]),
    155: ("Vertical Order Traversal of a Binary Tree", "Hard", ["Tree", "DFS"]),
    156: ("Word Ladder", "Hard", ["String", "BFS", "Graph"]),
    157: ("Alien Dictionary", "Hard", ["Graph"]),
    158: ("Remove Invalid Parentheses", "Hard", ["String", "BFS"]),
    159: ("Bus Routes", "Hard", ["Array", "BFS", "Graph"]),
    160: (
        "Find Minimum in Rotated Sorted Array II",
        "Hard",
        ["Array", "Binary Search"],
    ),
    161: ("Median of Two Sorted Arrays", "Hard", ["Array", "Binary Search"]),
    162: ("Regular Expression Matching", "Hard", ["String", "Dynamic Programming"]),
    163: ("Longest Valid Parentheses", "Hard", ["String", "Dynamic Programming"]),
    164: ("Edit Distance", "Hard", ["String", "Dynamic Programming"]),
    165: ("Maximal Rectangle", "Hard", ["Array", "Dynamic Programming"]),
    166: ("Distinct Subsequences", "Hard", ["String", "Dynamic Programming"]),
    167: ("Dungeon Game", "Hard", ["Array", "Dynamic Programming"]),
    168: ("Sudoku Solver", "Hard", ["Array", "Backtracking"]),
    169: ("N-Queens", "Hard", ["Array", "Backtracking"]),
    170: ("N-Queens II", "Hard", ["Array", "Backtracking"]),
    171: ("Largest Rectangle in Histogram", "Hard", ["Array", "Stack"]),
    172: ("Find Median from Data Stream", "Hard", ["Heap"]),
    # Phase 4: Mixed
    173: ("Merge k Sorted Lists", "Hard", ["Linked List", "Heap"]),
    174: ("LRU Cache", "Medium", ["Hash Table", "Linked List"]),
    175: ("Number of Islands", "Medium", ["Array", "DFS", "Graph"]),
    176: ("Serialize and Deserialize Binary Tree", "Hard", ["Tree", "DFS"]),
    177: ("Merge Intervals", "Medium", ["Array", "Sorting"]),
    178: ("Product of Array Except Self", "Medium", ["Array"]),
    179: ("Task Scheduler", "Medium", ["Array", "Greedy"]),
    180: (
        "Minimum Window Substring",
        "Hard",
        ["String", "Hash Table", "Sliding Window"],
    ),
    181: ("Trapping Rain Water", "Hard", ["Array", "Two Pointers"]),
    182: ("Integer to English Words", "Hard", ["String", "Math"]),
    183: ("Insert Delete GetRandom O(1)", "Medium", ["Array", "Hash Table"]),
    184: ("Time Based Key-Value Store", "Medium", ["Hash Table", "Binary Search"]),
    185: ("Design Underground System", "Medium", ["Hash Table"]),
    186: ("Find Median from Data Stream", "Hard", ["Heap"]),
    187: ("Word Ladder", "Hard", ["String", "BFS", "Graph"]),
    188: ("Binary Tree Maximum Path Sum", "Hard", ["Tree", "DFS"]),
    189: ("Remove Invalid Parentheses", "Hard", ["String", "BFS"]),
    190: ("Regular Expression Matching", "Hard", ["String", "Dynamic Programming"]),
    191: ("LFU Cache", "Hard", ["Hash Table"]),
    192: ("First Missing Positive", "Hard", ["Array", "Hash Table"]),
}

PHASE_RANGES = {
    "Phase 1": (1, 60),
    "Phase 2": (61, 130),
    "Phase 3": (131, 172),
    "Phase 4": (173, 192),
}


def parse_tracker() -> List[int]:
    """Parse docs/study_plan/TRACKER.md and return list of completed problem numbers."""
    completed = []
    
    try:
        with open("docs/study_plan/TRACKER.md", "r") as f:
            content = f.read()

        # Find all completed problems (marked with [X] or [x])
        # Pattern: - [X] <number>. <name>
        pattern = r"- \[x\] (\d+)\."
        matches = re.findall(pattern, content, re.IGNORECASE)
        completed = [int(m) for m in matches]

    except FileNotFoundError:
        print("Warning: docs/study_plan/TRACKER.md not found. Creating empty progress report.")

    return completed


def calculate_statistics(completed: List[int]) -> Dict:
    """Calculate comprehensive statistics from completed problems."""
    stats = {
        "total_completed": len(completed),
        "total_problems": len(PROBLEMS_DATA),
        "by_difficulty": defaultdict(lambda: {"completed": 0, "total": 0}),
        "by_category": defaultdict(lambda: {"completed": 0, "total": 0}),
        "by_phase": {},
    }

    # Calculate totals and completion
    for num, (name, difficulty, tags) in PROBLEMS_DATA.items():
        # By difficulty
        stats["by_difficulty"][difficulty]["total"] += 1
        if num in completed:
            stats["by_difficulty"][difficulty]["completed"] += 1

        # By category
        for tag in tags:
            stats["by_category"][tag]["total"] += 1
            if num in completed:
                stats["by_category"][tag]["completed"] += 1

    # By phase
    for phase_name, (start, end) in PHASE_RANGES.items():
        phase_problems = [n for n in range(start, end + 1) if n in PROBLEMS_DATA]
        phase_completed = [n for n in phase_problems if n in completed]
        stats["by_phase"][phase_name] = {
            "completed": len(phase_completed),
            "total": len(phase_problems),
        }

    return stats


def calculate_streak(completed: List[int]) -> Tuple[int, int]:
    """Calculate current and longest streak (placeholder for now)."""
    # For now, return 0. To implement properly, we'd need to track completion dates.
    return 0, 0


def estimate_completion(
    completed: int, total: int, problems_per_week: int = 3.5
) -> str:
    """Estimate time to completion based on current pace."""
    remaining = total - completed
    if remaining == 0:
        return "Completed! 🎉"

    weeks_remaining = remaining / problems_per_week
    months = int(weeks_remaining / 4.33)
    weeks = int(weeks_remaining % 4.33)

    if months > 0:
        return f"~{months} month{'s' if months > 1 else ''}, {weeks} week{'s' if weeks != 1 else ''}"
    else:
        return f"~{weeks} week{'s' if weeks != 1 else ''}"


def generate_progress_bar(completed: int, total: int, width: int = 30) -> str:
    """Generate a visual progress bar."""
    if total == 0:
        return "[" + " " * width + "] 0%"

    percentage = completed / total
    filled = int(width * percentage)
    bar = "█" * filled + "░" * (width - filled)
    return f"[{bar}] {percentage*100:.1f}%"


def generate_progress_md(stats: Dict, completed: List[int]):
    """Generate docs/study_plan/PROGRESS.md file with all statistics."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_completed = stats["total_completed"]
    total_problems = stats["total_problems"]
    completion_rate = (
        (total_completed / total_problems * 100) if total_problems > 0 else 0
    )

    current_streak, longest_streak = calculate_streak(completed)
    estimated_time = estimate_completion(total_completed, total_problems)

    content = f"""# 📊 Progress Dashboard

**Last Updated:** {now}

> **Navigation:** [Study Plan](STUDY_PLAN.md) | [Problems List](PROBLEMS.md) | [Update Tracker](TRACKER.md)

---

## 🎯 Overall Progress

**{total_completed} / {total_problems} problems completed ({completion_rate:.1f}%)**

{generate_progress_bar(total_completed, total_problems, 50)}

---

## 📈 Progress by Phase

"""

    # Phase progress
    for phase_name in ["Phase 1", "Phase 2", "Phase 3", "Phase 4"]:
        phase_stats = stats["by_phase"][phase_name]
        completed_count = phase_stats["completed"]
        total_count = phase_stats["total"]
        percentage = (completed_count / total_count * 100) if total_count > 0 else 0

        content += f"### {phase_name}\n"
        content += f"**{completed_count} / {total_count}** ({percentage:.1f}%)\n\n"
        content += f"{generate_progress_bar(completed_count, total_count, 40)}\n\n"

    content += """---

## 📊 Progress by Difficulty

"""

    # Difficulty progress
    for difficulty in ["Easy", "Medium", "Hard"]:
        diff_stats = stats["by_difficulty"][difficulty]
        completed_count = diff_stats["completed"]
        total_count = diff_stats["total"]
        percentage = (completed_count / total_count * 100) if total_count > 0 else 0

        emoji = (
            "🟢" if difficulty == "Easy" else "🟡" if difficulty == "Medium" else "🔴"
        )
        content += f"### {emoji} {difficulty}\n"
        content += f"**{completed_count} / {total_count}** ({percentage:.1f}%)\n\n"
        content += f"{generate_progress_bar(completed_count, total_count, 40)}\n\n"

    content += """---

## 📚 Progress by Category

| Category | Completed | Total | Progress | Percentage |
|----------|-----------|-------|----------|------------|
"""

    # Sort categories by name
    sorted_categories = sorted(stats["by_category"].items())

    for category, cat_stats in sorted_categories:
        completed_count = cat_stats["completed"]
        total_count = cat_stats["total"]
        percentage = (completed_count / total_count * 100) if total_count > 0 else 0
        bar = generate_progress_bar(completed_count, total_count, 20)
        content += f"| {category} | {completed_count} | {total_count} | {bar} | {percentage:.1f}% |\n"

    content += f"""
---

## 🔥 Streaks & Milestones

- **Current Streak:** {current_streak} day{'s' if current_streak != 1 else ''} 🔥
- **Longest Streak:** {longest_streak} day{'s' if longest_streak != 1 else ''} 🏆
- **Problems This Week:** TBD (feature coming soon)
- **Average per Week:** ~{len(completed) // 1 if len(completed) > 0 else 0} (feature coming soon)

### 🎯 Milestones

"""

    milestones = [
        (10, "First 10 problems"),
        (25, "Quarter century"),
        (50, "Half century"),
        (75, "75% to Phase 1 complete"),
        (100, "Century!"),
        (150, "150 problems strong"),
        (180, "All problems completed"),
    ]

    for milestone, description in milestones:
        if total_completed >= milestone:
            content += f"- ✅ **{milestone}**: {description}\n"
        else:
            content += f"- ⬜ **{milestone}**: {description} ({milestone - total_completed} to go)\n"

    content += f"""
---

## ⏱️ Time Estimates

**Estimated completion time** (at ~3-4 problems/week): **{estimated_time}**

"""

    # Phase estimates
    for phase_name in ["Phase 1", "Phase 2", "Phase 3", "Phase 4"]:
        phase_stats = stats["by_phase"][phase_name]
        remaining = phase_stats["total"] - phase_stats["completed"]
        if remaining > 0:
            phase_estimate = estimate_completion(
                phase_stats["completed"], phase_stats["total"]
            )
            content += f"- **{phase_name}**: {phase_estimate}\n"
        else:
            content += f"- **{phase_name}**: ✅ Complete!\n"

    content += """
---

## 💡 Insights & Recommendations

"""

    # Generate insights
    insights = []

    # Check which categories need work
    weak_categories = []
    strong_categories = []

    for category, cat_stats in sorted_categories:
        if cat_stats["total"] >= 5:  # Only consider categories with 5+ problems
            percentage = (
                (cat_stats["completed"] / cat_stats["total"] * 100)
                if cat_stats["total"] > 0
                else 0
            )
            if percentage < 30 and cat_stats["total"] - cat_stats["completed"] > 0:
                weak_categories.append((category, percentage))
            elif percentage >= 70:
                strong_categories.append((category, percentage))

    if weak_categories:
        weak_categories.sort(key=lambda x: x[1])
        insights.append(
            f"📌 **Focus areas:** Consider practicing more {', '.join([c[0] for c in weak_categories[:3]])} problems."
        )

    if strong_categories:
        strong_categories.sort(key=lambda x: x[1], reverse=True)
        insights.append(
            f"🌟 **Strong areas:** You're doing great with {', '.join([c[0] for c in strong_categories[:3]])}!"
        )

    # Progress insights
    if total_completed == 0:
        insights.append(
            "🚀 **Get started:** Begin with problem #1 (Two Sum) - it's a classic!"
        )
    elif total_completed < 10:
        insights.append(
            "💪 **Keep going:** You're building momentum. The first 10 are the hardest!"
        )
    elif completion_rate >= 50:
        insights.append("🎉 **Great progress:** You're over halfway there!")

    # Phase-specific insights
    phase1_complete = (
        stats["by_phase"]["Phase 1"]["completed"]
        == stats["by_phase"]["Phase 1"]["total"]
    )
    if phase1_complete and stats["by_phase"]["Phase 2"]["completed"] == 0:
        insights.append(
            "🎓 **Phase 1 Complete!** Time to level up to Medium problems in Phase 2!"
        )

    if not insights:
        insights.append(
            "📖 **Keep learning:** Every problem solved makes you stronger!"
        )

    for insight in insights:
        content += f"- {insight}\n"

    content += """
---

## 🎯 Next Steps

"""

    # Suggest next problems
    next_problems = []
    for num in range(1, 193):
        if num not in completed and num in PROBLEMS_DATA:
            next_problems.append(num)
            if len(next_problems) >= 5:
                break

    if next_problems:
        content += "Here are your next problems to tackle:\n\n"
        for num in next_problems:
            name, difficulty, tags = PROBLEMS_DATA[num]
            tags_str = ", ".join(tags[:3])
            content += f"{num}. **{name}** ({difficulty}) - Tags: {tags_str}\n"
    else:
        content += "🎉 **Congratulations!** You've completed all problems!\n"

    content += """
---

## 📝 How to Update

1. Mark completed problems in [TRACKER.md](TRACKER.md) by changing `[ ]` to `[X]`
2. Run: `python generate_stats.py`
3. View this updated dashboard!

---

*This file is auto-generated. Do not edit manually.*
"""

    # Write to file
    with open("docs/study_plan/PROGRESS.md", "w") as f:
        f.write(content)

    print(f"✅ Progress dashboard updated!")
    print(
        f"📊 {total_completed}/{total_problems} problems completed ({completion_rate:.1f}%)"
    )


def main():
    """Main entry point."""
    print("🔄 Generating progress statistics...")
    print()

    # Parse tracker
    completed = parse_tracker()
    print(f"📖 Found {len(completed)} completed problems")

    # Calculate statistics
    stats = calculate_statistics(completed)

    # Generate progress markdown
    generate_progress_md(stats, completed)

    print()
    print("✨ Done! Check docs/study_plan/PROGRESS.md for your detailed progress dashboard.")


if __name__ == "__main__":
    main()
