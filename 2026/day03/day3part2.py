import requests
import os
from dotenv import load_dotenv

load_dotenv(override=True)


url = "https://adventofcode.com/2026/day/3/input"
session_cookie = os.getenv("SESSION_COOKIE") or None

headers = {
    # AoC asks automated scripts to include contact info in the User-Agent
    "User-Agent": "github.com/tomdu3/aoc-script by tomdu3@ymail.com"
}
cookies = {"session": session_cookie}

response = requests.get(url, headers=headers, cookies=cookies)
response.raise_for_status()  # Raises an error if the request failed (e.g., expired cookie)

puzzle_input = response.text

# # Optional: Save it to a local txt file
# with open("day1_input.txt", "w") as file:
#     file.write(puzzle_input)
#
# print(puzzle_input[:200])  # Preview the first 200 characters

grid = [[x for x in row] for row in puzzle_input.split("\n")[:-1]]


def count_squares_all_rotations(grid):
    rows = len(grid)
    cols = len(grid[0])

    # Step 1: list every tree's coordinates
    trees = set()
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":
                trees.add((r, c))

    count = 0
    tree_list = list(trees)

    # Step 2: pick every ordered pair of trees (A, B)
    for A in tree_list:
        for B in tree_list:
            if A == B:
                continue

            r1, c1 = A
            r2, c2 = B
            dr = r2 - r1  # how far down is B from A
            dc = c2 - c1  # how far right is B from A

            # Step 3: compute the other two corners, both rotations

            # Rotation 1: turn the step 90° one way
            corner1 = (r1 + dc, c1 - dr)
            corner2 = (r2 + dc, c2 - dr)
            if corner1 in trees and corner2 in trees:
                count += 1

            # Rotation 2: turn the step 90° the other way
            corner3 = (r1 - dc, c1 + dr)
            corner4 = (r2 - dc, c2 + dr)
            if corner3 in trees and corner4 in trees:
                count += 1

    # Step 6: each square was found 8 times - from each corner point we get 2 results
    return count // 8


print(count_squares_all_rotations(grid))
