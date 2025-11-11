# backend/analysis_module.py
# Handles statistical analysis of student results

from backend.sort_module import bubble_sort

def analyze(records):
    """Takes list of (roll, name, marks) and returns analysis dictionary."""
    if not records:
        return None

    marks = [m for (_, _, m) in records]
    sorted_marks = bubble_sort(marks.copy())

    avg = sum(marks) / len(marks)
    topper = max(records, key=lambda x: x[2])
    lowest = min(records, key=lambda x: x[2])

    return {
        "average": round(avg, 2),
        "topper": topper,
        "lowest": lowest,
        "sorted_marks": sorted_marks
    }
