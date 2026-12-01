import requests
import os
from dotenv import load_dotenv
from collections import Counter

load_dotenv(override=True)


url = "https://adventofcode.com/2026/day/1/input"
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

ids = [int(num) for num in puzzle_input.split("\n")[:-1]]

counter = Counter(ids)

least_common_ids = [id[0] for id in counter.most_common()[::-1][:3]]

result = 1
for id in least_common_ids:
    result *= id
print(result)
