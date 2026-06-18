#!/usr/bin/env python3
"""A lightweight six-week NeetCode 150 spaced-repetition tracker."""

import sys
import json
import datetime
import os


VERSION = 1
CHALLENGE_DAYS = 42
INTERVALS = {1: 1, 2: 1, 3: 3, 4: 7, 5: 14}
VALID_STATUSES = {"Unstarted", "In Progress", "Mastered"}
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "neetcode_progress.json")

# Canonical NeetCode 150 order, read from neetcode.io in June 2026.
CATALOG = [
    ("Arrays & Hashing", [
        ("Contains Duplicate", "Easy"),
        ("Valid Anagram", "Easy"),
        ("Two Sum", "Easy"),
        ("Group Anagrams", "Medium"),
        ("Top K Frequent Elements", "Medium"),
        ("Encode and Decode Strings", "Medium"),
        ("Product of Array Except Self", "Medium"),
        ("Valid Sudoku", "Medium"),
        ("Longest Consecutive Sequence", "Medium"),
    ]),
    ("Two Pointers", [
        ("Valid Palindrome", "Easy"),
        ("Two Sum II Input Array Is Sorted", "Medium"),
        ("3Sum", "Medium"),
        ("Container With Most Water", "Medium"),
        ("Trapping Rain Water", "Hard"),
    ]),
    ("Sliding Window", [
        ("Best Time to Buy And Sell Stock", "Easy"),
        ("Longest Substring Without Repeating Characters", "Medium"),
        ("Longest Repeating Character Replacement", "Medium"),
        ("Permutation In String", "Medium"),
        ("Minimum Window Substring", "Hard"),
        ("Sliding Window Maximum", "Hard"),
    ]),
    ("Stack", [
        ("Valid Parentheses", "Easy"),
        ("Min Stack", "Medium"),
        ("Evaluate Reverse Polish Notation", "Medium"),
        ("Daily Temperatures", "Medium"),
        ("Car Fleet", "Medium"),
        ("Largest Rectangle In Histogram", "Hard"),
    ]),
    ("Binary Search", [
        ("Binary Search", "Easy"),
        ("Search a 2D Matrix", "Medium"),
        ("Koko Eating Bananas", "Medium"),
        ("Find Minimum In Rotated Sorted Array", "Medium"),
        ("Search In Rotated Sorted Array", "Medium"),
        ("Time Based Key Value Store", "Medium"),
        ("Median of Two Sorted Arrays", "Hard"),
    ]),
    ("Linked List", [
        ("Reverse Linked List", "Easy"),
        ("Merge Two Sorted Lists", "Easy"),
        ("Linked List Cycle", "Easy"),
        ("Reorder List", "Medium"),
        ("Remove Nth Node From End of List", "Medium"),
        ("Copy List With Random Pointer", "Medium"),
        ("Add Two Numbers", "Medium"),
        ("Find The Duplicate Number", "Medium"),
        ("LRU Cache", "Medium"),
        ("Merge K Sorted Lists", "Hard"),
        ("Reverse Nodes In K Group", "Hard"),
    ]),
    ("Trees", [
        ("Invert Binary Tree", "Easy"),
        ("Maximum Depth of Binary Tree", "Easy"),
        ("Diameter of Binary Tree", "Easy"),
        ("Balanced Binary Tree", "Easy"),
        ("Same Tree", "Easy"),
        ("Subtree of Another Tree", "Easy"),
        ("Lowest Common Ancestor of a Binary Search Tree", "Medium"),
        ("Binary Tree Level Order Traversal", "Medium"),
        ("Binary Tree Right Side View", "Medium"),
        ("Count Good Nodes In Binary Tree", "Medium"),
        ("Validate Binary Search Tree", "Medium"),
        ("Kth Smallest Element In a Bst", "Medium"),
        ("Construct Binary Tree From Preorder And Inorder Traversal", "Medium"),
        ("Binary Tree Maximum Path Sum", "Hard"),
        ("Serialize And Deserialize Binary Tree", "Hard"),
    ]),
    ("Heap / Priority Queue", [
        ("Kth Largest Element In a Stream", "Easy"),
        ("Last Stone Weight", "Easy"),
        ("K Closest Points to Origin", "Medium"),
        ("Kth Largest Element In An Array", "Medium"),
        ("Task Scheduler", "Medium"),
        ("Design Twitter", "Medium"),
        ("Find Median From Data Stream", "Hard"),
    ]),
    ("Backtracking", [
        ("Subsets", "Medium"),
        ("Combination Sum", "Medium"),
        ("Combination Sum II", "Medium"),
        ("Permutations", "Medium"),
        ("Subsets II", "Medium"),
        ("Generate Parentheses", "Medium"),
        ("Word Search", "Medium"),
        ("Palindrome Partitioning", "Medium"),
        ("Letter Combinations of a Phone Number", "Medium"),
        ("N Queens", "Hard"),
    ]),
    ("Tries", [
        ("Implement Trie Prefix Tree", "Medium"),
        ("Design Add And Search Words Data Structure", "Medium"),
        ("Word Search II", "Hard"),
    ]),
    ("Graphs", [
        ("Number of Islands", "Medium"),
        ("Max Area of Island", "Medium"),
        ("Clone Graph", "Medium"),
        ("Walls And Gates", "Medium"),
        ("Rotting Oranges", "Medium"),
        ("Pacific Atlantic Water Flow", "Medium"),
        ("Surrounded Regions", "Medium"),
        ("Course Schedule", "Medium"),
        ("Course Schedule II", "Medium"),
        ("Graph Valid Tree", "Medium"),
        ("Number of Connected Components In An Undirected Graph", "Medium"),
        ("Redundant Connection", "Medium"),
        ("Word Ladder", "Hard"),
    ]),
    ("Advanced Graphs", [
        ("Network Delay Time", "Medium"),
        ("Reconstruct Itinerary", "Hard"),
        ("Min Cost to Connect All Points", "Medium"),
        ("Swim In Rising Water", "Hard"),
        ("Alien Dictionary", "Hard"),
        ("Cheapest Flights Within K Stops", "Medium"),
    ]),
    ("1-D Dynamic Programming", [
        ("Climbing Stairs", "Easy"),
        ("Min Cost Climbing Stairs", "Easy"),
        ("House Robber", "Medium"),
        ("House Robber II", "Medium"),
        ("Longest Palindromic Substring", "Medium"),
        ("Palindromic Substrings", "Medium"),
        ("Decode Ways", "Medium"),
        ("Coin Change", "Medium"),
        ("Maximum Product Subarray", "Medium"),
        ("Word Break", "Medium"),
        ("Longest Increasing Subsequence", "Medium"),
        ("Partition Equal Subset Sum", "Medium"),
    ]),
    ("2-D Dynamic Programming", [
        ("Unique Paths", "Medium"),
        ("Longest Common Subsequence", "Medium"),
        ("Best Time to Buy And Sell Stock With Cooldown", "Medium"),
        ("Coin Change II", "Medium"),
        ("Target Sum", "Medium"),
        ("Interleaving String", "Medium"),
        ("Longest Increasing Path In a Matrix", "Hard"),
        ("Distinct Subsequences", "Hard"),
        ("Edit Distance", "Medium"),
        ("Burst Balloons", "Hard"),
        ("Regular Expression Matching", "Hard"),
    ]),
    ("Greedy", [
        ("Maximum Subarray", "Medium"),
        ("Jump Game", "Medium"),
        ("Jump Game II", "Medium"),
        ("Gas Station", "Medium"),
        ("Hand of Straights", "Medium"),
        ("Merge Triplets to Form Target Triplet", "Medium"),
        ("Partition Labels", "Medium"),
        ("Valid Parenthesis String", "Medium"),
    ]),
    ("Intervals", [
        ("Insert Interval", "Medium"),
        ("Merge Intervals", "Medium"),
        ("Non Overlapping Intervals", "Medium"),
        ("Meeting Rooms", "Easy"),
        ("Meeting Rooms II", "Medium"),
        ("Minimum Interval to Include Each Query", "Hard"),
    ]),
    ("Math & Geometry", [
        ("Rotate Image", "Medium"),
        ("Spiral Matrix", "Medium"),
        ("Set Matrix Zeroes", "Medium"),
        ("Happy Number", "Easy"),
        ("Plus One", "Easy"),
        ("Pow(x, n)", "Medium"),
        ("Multiply Strings", "Medium"),
        ("Detect Squares", "Medium"),
    ]),
    ("Bit Manipulation", [
        ("Single Number", "Easy"),
        ("Number of 1 Bits", "Easy"),
        ("Counting Bits", "Easy"),
        ("Reverse Bits", "Easy"),
        ("Missing Number", "Easy"),
        ("Sum of Two Integers", "Medium"),
        ("Reverse Integer", "Medium"),
    ]),
]


def slugify(text):
    """Create a stable, readable identifier without importing extra modules."""
    output = []
    previous_dash = False
    for char in text.lower():
        if char.isalnum():
            output.append(char)
            previous_dash = False
        elif not previous_dash:
            output.append("-")
            previous_dash = True
    return "".join(output).strip("-")


def catalog_problems():
    problems = []
    for category, entries in CATALOG:
        for name, difficulty in entries:
            problems.append({
                "id": slugify(category + " " + name),
                "category": category,
                "name": name,
                "difficulty": difficulty,
                "status": "Unstarted",
                "completed_at": None,
                "last_reviewed": None,
                "next_review": None,
                "last_score": None,
            })
    return problems


def parse_date(value, field_name):
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError("Field '%s' must be an ISO date or null." % field_name)
    try:
        return datetime.date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError("Field '%s' contains an invalid date: %s" % (field_name, value)) from exc


def fresh_data(today):
    return {
        "version": VERSION,
        "challenge": {
            "start_date": today.isoformat(),
            "deadline": (today + datetime.timedelta(days=CHALLENGE_DAYS - 1)).isoformat(),
        },
        "problems": catalog_problems(),
    }


def save_data(data, path=DATA_FILE):
    temp_path = path + ".tmp"
    try:
        with open(temp_path, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
        os.replace(temp_path, path)
    except OSError:
        try:
            if os.path.exists(temp_path):
                os.remove(temp_path)
        except OSError:
            pass
        raise


def merge_with_catalog(data, today):
    if not isinstance(data, dict) or not isinstance(data.get("problems"), list):
        raise ValueError("Progress file must contain an object with a 'problems' list.")

    challenge = data.get("challenge")
    if not isinstance(challenge, dict):
        challenge = fresh_data(today)["challenge"]
    start = parse_date(challenge.get("start_date"), "challenge.start_date")
    deadline = parse_date(challenge.get("deadline"), "challenge.deadline")
    if start is None:
        start = today
    expected_deadline = start + datetime.timedelta(days=CHALLENGE_DAYS - 1)
    if deadline is None or deadline != expected_deadline:
        deadline = expected_deadline

    existing_by_id = {}
    for item in data["problems"]:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str):
            raise ValueError("Every saved problem must be an object with a string 'id'.")
        existing_by_id[item["id"]] = item

    merged_problems = []
    for template in catalog_problems():
        saved = existing_by_id.get(template["id"], {})
        merged = template.copy()
        for field in ("status", "completed_at", "last_reviewed", "next_review", "last_score"):
            if field in saved:
                merged[field] = saved[field]

        if merged["status"] not in VALID_STATUSES:
            raise ValueError("Invalid status for %s: %s" % (merged["name"], merged["status"]))
        for field in ("completed_at", "last_reviewed", "next_review"):
            parse_date(merged[field], "%s.%s" % (merged["id"], field))
        score = merged["last_score"]
        if score is not None and (not isinstance(score, int) or score not in INTERVALS):
            raise ValueError("Invalid last_score for %s." % merged["name"])
        if merged["completed_at"] is None and merged["last_reviewed"] is not None:
            merged["completed_at"] = merged["last_reviewed"]
        merged_problems.append(merged)

    return {
        "version": VERSION,
        "challenge": {
            "start_date": start.isoformat(),
            "deadline": deadline.isoformat(),
        },
        "problems": merged_problems,
    }


def load_data(path=DATA_FILE, today=None):
    today = today or datetime.date.today()
    if not os.path.exists(path):
        data = fresh_data(today)
        save_data(data, path)
        return data, True
    try:
        with open(path, "r", encoding="utf-8") as handle:
            raw = json.load(handle)
    except json.JSONDecodeError as exc:
        raise ValueError("Progress file is not valid JSON: line %d, column %d." % (exc.lineno, exc.colno)) from exc
    except OSError as exc:
        raise ValueError("Could not read progress file: %s" % exc) from exc
    return merge_with_catalog(raw, today), False


def challenge_stats(data, today=None):
    today = today or datetime.date.today()
    start = parse_date(data["challenge"]["start_date"], "challenge.start_date")
    deadline = parse_date(data["challenge"]["deadline"], "challenge.deadline")
    raw_day = (today - start).days + 1
    elapsed = max(1, min(raw_day, CHALLENGE_DAYS))
    expected = (len(data["problems"]) * elapsed + CHALLENGE_DAYS - 1) // CHALLENGE_DAYS
    completed = sum(problem["completed_at"] is not None for problem in data["problems"])
    remaining = len(data["problems"]) - completed
    quota = remaining if today > deadline else max(0, expected - completed)
    if completed > expected:
        pace = "Ahead by %d" % (completed - expected)
    elif completed < expected:
        pace = "Behind by %d" % (expected - completed)
    else:
        pace = "On pace"
    return {
        "day": raw_day,
        "display_day": max(1, min(raw_day, CHALLENGE_DAYS)),
        "deadline": deadline,
        "expected": expected,
        "completed": completed,
        "remaining": remaining,
        "quota": quota,
        "pace": pace,
    }


def due_problems(data, today=None):
    today = today or datetime.date.today()
    due = []
    for problem in data["problems"]:
        next_review = parse_date(problem["next_review"], problem["id"] + ".next_review")
        if next_review is not None and next_review <= today:
            due.append(problem)
    return sorted(due, key=lambda item: (item["next_review"], item["category"], item["name"]))


def recommended_problems(data, quota):
    return [problem for problem in data["problems"] if problem["completed_at"] is None][:quota]


def prompt_number(prompt, minimum, maximum, allow_zero=True):
    while True:
        value = input(prompt).strip()
        if allow_zero and value == "0":
            return 0
        try:
            number = int(value)
        except ValueError:
            print("Please enter a number.")
            continue
        if minimum <= number <= maximum:
            return number
        suffix = " (or 0 to go back)" if allow_zero else ""
        print("Choose a number from %d to %d%s." % (minimum, maximum, suffix))


def prompt_score(problem):
    print("\n%s [%s | %s]" % (problem["name"], problem["category"], problem["difficulty"]))
    print("1-2 Struggled (1 day) | 3 Okay (3 days) | 4 Good (7 days) | 5 Mastered (14 days)")
    return prompt_number("Score (1-5, or 0 to cancel): ", 1, 5)


def score_problem(problem, score, today=None):
    today = today or datetime.date.today()
    if problem["completed_at"] is None:
        problem["completed_at"] = today.isoformat()
    problem["last_reviewed"] = today.isoformat()
    problem["last_score"] = score
    problem["next_review"] = (today + datetime.timedelta(days=INTERVALS[score])).isoformat()
    problem["status"] = "Mastered" if score == 5 else "In Progress"


def print_rule(title=None):
    print("\n" + "=" * 72)
    if title:
        print(title)
        print("-" * 72)


def dashboard(data, path=DATA_FILE, today=None):
    today = today or datetime.date.today()
    stats = challenge_stats(data, today)
    due = due_problems(data, today)
    recommended = recommended_problems(data, stats["quota"])

    print_rule("TODAY'S CHALLENGE")
    if stats["day"] > CHALLENGE_DAYS:
        day_label = "Deadline passed"
    else:
        day_label = "Day %d of %d" % (stats["display_day"], CHALLENGE_DAYS)
    print("%s | Deadline: %s" % (day_label, stats["deadline"].isoformat()))
    print("Completed: %d/150 | Today's target: %d/150 | %s" % (
        stats["completed"], stats["expected"], stats["pace"]
    ))
    print("New problems needed today: %d | Reviews due: %d" % (stats["quota"], len(due)))

    selectable = []
    print("\nDUE REVIEWS")
    if not due:
        print("  None. Your review queue is clear.")
    else:
        for problem in due:
            selectable.append(problem)
            overdue = (today - parse_date(problem["next_review"], "next_review")).days
            timing = "today" if overdue == 0 else "%d day(s) overdue" % overdue
            print("%3d. %-46s %-8s %s" % (len(selectable), problem["name"], problem["difficulty"], timing))

    print("\nRECOMMENDED NEW PROBLEMS")
    if stats["remaining"] == 0:
        print("  Complete! You have attempted all 150 problems.")
    elif not recommended:
        print("  Daily target met. Browse categories if you want to get ahead.")
    else:
        for problem in recommended:
            selectable.append(problem)
            print("%3d. %-46s %-8s %s" % (
                len(selectable), problem["name"], problem["difficulty"], problem["category"]
            ))

    if not selectable:
        input("\nPress Enter to return to the main menu...")
        return
    choice = prompt_number("\nSelect a problem to score (0 to return): ", 1, len(selectable))
    if choice == 0:
        return
    problem = selectable[choice - 1]
    score = prompt_score(problem)
    if score == 0:
        return
    score_problem(problem, score, today)
    save_data(data, path)
    print("Saved. Next review: %s | Status: %s" % (problem["next_review"], problem["status"]))


def browse_categories(data, path=DATA_FILE, today=None):
    today = today or datetime.date.today()
    while True:
        print_rule("BROWSE ALL CATEGORIES")
        for index, (category, _) in enumerate(CATALOG, 1):
            problems = [problem for problem in data["problems"] if problem["category"] == category]
            completed = sum(problem["completed_at"] is not None for problem in problems)
            print("%2d. %-31s %2d/%2d completed" % (index, category, completed, len(problems)))
        choice = prompt_number("\nChoose a category (0 to return): ", 1, len(CATALOG))
        if choice == 0:
            return
        category = CATALOG[choice - 1][0]
        problems = [problem for problem in data["problems"] if problem["category"] == category]

        print_rule(category.upper())
        for index, problem in enumerate(problems, 1):
            score = "-" if problem["last_score"] is None else str(problem["last_score"])
            review = problem["next_review"] or "-"
            print("%2d. %-45s %-6s | %-11s | score %s | next %s" % (
                index, problem["name"], problem["difficulty"], problem["status"], score, review
            ))
        problem_choice = prompt_number("\nSelect an Unstarted/In Progress problem (0 to categories): ", 1, len(problems))
        if problem_choice == 0:
            continue
        problem = problems[problem_choice - 1]
        if problem["status"] == "Mastered":
            print("Mastered problems can be rescored when they appear in Due Reviews.")
            input("Press Enter to continue...")
            continue
        score = prompt_score(problem)
        if score == 0:
            continue
        score_problem(problem, score, today)
        save_data(data, path)
        print("Saved. Next review: %s | Status: %s" % (problem["next_review"], problem["status"]))
        input("Press Enter to continue...")


def print_exit_summary(data):
    stats = challenge_stats(data)
    print("\nProgress saved: %d/150 complete, %d remaining. %s." % (
        stats["completed"], stats["remaining"], stats["pace"]
    ))


def main(path=DATA_FILE):
    try:
        data, created = load_data(path)
    except ValueError as exc:
        print("Error: %s" % exc, file=sys.stderr)
        print("Your progress file was not changed: %s" % path, file=sys.stderr)
        return 1
    except OSError as exc:
        print("Error accessing progress file: %s" % exc, file=sys.stderr)
        return 1

    if created:
        print("Created your 42-day NeetCode 150 challenge at:")
        print(path)
    else:
        try:
            save_data(data, path)  # Persist catalog/schema migrations atomically.
        except OSError as exc:
            print("Error saving migrated progress: %s" % exc, file=sys.stderr)
            return 1

    try:
        while True:
            print_rule("NEETCODE 150 — SIX-WEEK SRS")
            print("1. Dashboard / Today's Challenge")
            print("2. Browse All Categories")
            print("3. Exit")
            choice = prompt_number("\nChoose an option: ", 1, 3, allow_zero=False)
            if choice == 1:
                dashboard(data, path)
            elif choice == 2:
                browse_categories(data, path)
            else:
                save_data(data, path)
                print_exit_summary(data)
                return 0
    except (KeyboardInterrupt, EOFError):
        print("\n\nStopping safely...")
        try:
            save_data(data, path)
            print_exit_summary(data)
        except OSError as exc:
            print("Warning: could not save progress: %s" % exc, file=sys.stderr)
            return 1
        return 0
    except OSError as exc:
        print("\nError saving progress: %s" % exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
