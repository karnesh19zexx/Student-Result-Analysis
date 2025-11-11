import csv
import os

DATA_PATH = "data/students.csv"

def save_to_csv(records):
    """Save list of (roll, name, marks) tuples to CSV file."""
    os.makedirs("data", exist_ok=True)
    with open(DATA_PATH, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Roll No", "Name", "Marks"])
        writer.writerows(records)

def load_from_csv():
    """Load student records from CSV file, return list of tuples."""
    if not os.path.exists(DATA_PATH):
        return []

    with open(DATA_PATH, "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)  # skip header row
        return [(row[0], row[1], int(row[2])) for row in reader if len(row) == 3]
