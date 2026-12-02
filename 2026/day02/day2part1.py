import requests
import os
from dotenv import load_dotenv

load_dotenv(override=True)


url = "https://adventofcode.com/2026/day/2/input"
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


def total_distance(program):
    colour_path = "roygbv"

    current = 0
    total = 0

    for ch in program:
        target = colour_path.index(ch)

        d = (target - current) % 6
        if d == 0:
            d = 6
        total += d
        current += d

    return total


print(total_distance(puzzle_input.strip()))
