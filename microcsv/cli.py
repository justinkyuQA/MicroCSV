import csv
import os
import sys

WIDTH = 20

def banner():
    print()
    print("MicroCSV")
    print("=" * 60)

def usage():
    print("Usage:")
    print("  python3 -m microcsv <file.csv>")

def main():
    args = sys.argv[1:]

    banner()

    if len(args) != 1:
        usage()
        return

    filename = args[0]

    if not os.path.isfile(filename):
        print("File not found:", filename)
        return

    with open(filename, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))

    if not rows:
        print("CSV is empty.")
        return

    print("File :", filename)
    print("Rows :", len(rows) - 1)
    print("Columns :", len(rows[0]))
    print()

    for row in rows:
        print(" | ".join(col[:WIDTH].ljust(WIDTH) for col in row))
