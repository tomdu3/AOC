import requests
import os
from dotenv import load_dotenv

load_dotenv(override=True)


url = "https://adventofcode.com/2026/day/4/input"
session_cookie = os.getenv("SESSION_COOKIE") or None

headers = {
    # AoC asks automated scripts to include contact info in the User-Agent
    "User-Agent": "github.com/tomdu3/aoc-script by tomdu3@ymail.com"
}
cookies = {"session": session_cookie}

response = requests.get(url, headers=headers, cookies=cookies)
response.raise_for_status()  # Raises an error if the request failed (e.g., expired cookie)

puzzle_input = response.text


def check_shortest_sequence(sequence):
    for i in range(1, len(sequence)):
        shortest_sequence_rejected = False
        for j in range(i):
            sub_sequence = sequence[j::i]
            not_wildcards = [c for c in sub_sequence if c != "?"]
            if len(not_wildcards) == 0:
                continue
            else:
                if len(set(not_wildcards)) != 1:
                    shortest_sequence_rejected = True
                    break
        if not shortest_sequence_rejected:
            return i

    return len(sequence)


def calculate_sequence_total(data):
    shortest_sequence_total = 0
    for line in data:
        shortest_sequence_total += check_shortest_sequence(list(line))
    return shortest_sequence_total


print(calculate_sequence_total(puzzle_input.strip("\n").split("\n")))
