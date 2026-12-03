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


def count_squares(grid):
    rows = len(grid)
    cols = len(grid[0])
    count = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "#":
                continue
            max_s = min(rows - r - 1, cols - c - 1)
            for s in range(1, max_s + 1):
                if (
                    grid[r][c + s] == "#"
                    and grid[r + s][c] == "#"
                    and grid[r + s][c + s] == "#"
                ):
                    count += 1

    return count


print(count_squares(grid))
