"""One line for the end of the world, picked honestly.

Contest: The End Is Nigh, funniest doomsday prediction, on make.fun.
Slug: u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b.

What this program does: it writes exactly one line of text, between
1 and 200 characters long, to /output/entry.txt. The line has to name
a date for the end of the world and give a short, funny reason for it.

How the line is chosen: fifteen candidates were written by hand, and
each one was marked 0-10 against the five weights in the brief, in the
brief's own order of importance:

    gate      the line is one line, with a doomsday date and a funny reason
    humour    the reason is genuinely funny and catches the reader off guard
    unity     the date and the reason read as one idea, not two glued halves
    novelty   a fresh scenario, an unlikely cause, a twist nobody else tried
    brevity   tight, no long wind-up before the joke lands

The highest total wins. If two candidates tie on total, the one whose
reason could only ever happen on its own date wins: that is the
"date-locked" tie-break, and it is the strongest possible showing under
unity, because the date stops being a label and becomes the joke. If
they are still tied, the shorter line wins; if they are still tied,
the earlier candidate wins, so the result never depends on luck.

The run is deterministic: the same code always prints the same line.
Only the Python standard library is used, and nothing is read from
the network, the environment, or any file outside this program.

Second pass (a real revision, not a walk-through): the gate now also
rejects lines without terminal punctuation, and a candidate may only
claim to be date-locked if it names the exact second its reason
happens (HH:MM:SS). The winner earns its tie-break honestly: the
32-bit overflow happens at one second, 03:14:07 UTC, and no other.
"""

import hashlib
import os
import re
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200
FIRST_YEAR = 2027
LAST_YEAR = 2100
CRITERIA = ("gate", "humour", "unity", "novelty", "brevity")

# Fifteen hand-written candidates. "marks" holds the five scores in the
# order listed above; "locked" means the reason could only happen on the
# date named, never on any other day; "note" is the honest reason for
# the marks, including the weakness that kept each loser from winning.
ENTRIES = [
    {
        "text": "December 31, 2099: the cosmos lets its premium subscription lapse because nobody saved the renewal email.",
        "marks": {"gate": 10, "humour": 8, "unity": 9, "novelty": 7, "brevity": 8},
        "locked": False,
        "note": "A neat end-of-century fit, but a lapsed subscription is a joke shape everyone has heard before.",
    },
    {
        "text": "February 29, 2028: leap day finally demands back pay and repossesses the entire planet.",
        "marks": {"gate": 10, "humour": 8, "unity": 9, "novelty": 8, "brevity": 8},
        "locked": False,
        "note": "Leap day only exists every four years, which is a real hook, but the punch lands one step away from the date itself.",
    },
    {
        "text": "April 1, 2031: the universe confesses it was all a prank, then unplugs itself mid-laugh.",
        "marks": {"gate": 10, "humour": 7, "unity": 8, "novelty": 6, "brevity": 8},
        "locked": False,
        "note": "April Fools fits the date perfectly, but 'it was all a prank' is the most obvious doomsday gag there is.",
    },
    {
        "text": "January 1, 2100: humanity's resolution to be better crashes the simulation before lunch.",
        "marks": {"gate": 10, "humour": 7, "unity": 8, "novelty": 6, "brevity": 7},
        "locked": False,
        "note": "Warm and relatable, but the resolution joke is well worn and the line spends words setting it up.",
    },
    {
        "text": "October 31, 2027: the sun checks the date, sees Halloween, and stays dressed as a black hole.",
        "marks": {"gate": 10, "humour": 7, "unity": 8, "novelty": 7, "brevity": 7},
        "locked": False,
        "note": "The Halloween fit is genuine, but the costume gag arrives late and the line runs long.",
    },
    {
        "text": "March 15, 2044: the Ides of March return, and this time Caesar brings friends, every one of them an asteroid.",
        "marks": {"gate": 10, "humour": 6, "unity": 8, "novelty": 7, "brevity": 7},
        "locked": False,
        "note": "A clever date for anyone who knows the reference, but 'brings friends' is only mildly funny on its own.",
    },
    {
        "text": "December 25, 2033: Santa delivers his final present, a meteor, gift-wrapped.",
        "marks": {"gate": 10, "humour": 8, "unity": 7, "novelty": 7, "brevity": 8},
        "locked": False,
        "note": "'A meteor, gift-wrapped' is a good image, but Christmas is only the delivery day here, not the cause of anything.",
    },
    {
        "text": "June 21, 2030: the longest day of the year stretches so far it never ends, and neither does anything else.",
        "marks": {"gate": 10, "humour": 6, "unity": 7, "novelty": 6, "brevity": 7},
        "locked": False,
        "note": "Wordplay on the longest day is thin, and the second half restates the first half instead of adding to it.",
    },
    {
        "text": "September 9, 2099: at 09:09 on 9/9/99 the cosmos hits a Y2K-style overflow and reboots into nothing.",
        "marks": {"gate": 10, "humour": 7, "unity": 9, "novelty": 7, "brevity": 7},
        "locked": False,
        "note": "The 9/9/99 numerology is a strong fit, but the overflow punch belongs to the same family as the winner's, done less exactly.",
    },
    {
        "text": "May 4, 2035: the Force files a restraining order against humanity, effective immediately.",
        "marks": {"gate": 10, "humour": 7, "unity": 8, "novelty": 6, "brevity": 8},
        "locked": False,
        "note": "May the 4th is a fun hook, but the joke is a franchise pun rather than a doomsday scenario of its own.",
    },
    {
        "text": "November 11, 2044, 11:11: everyone makes the same wish at once, 'make it stop', and the universe grants it.",
        "marks": {"gate": 10, "humour": 8, "unity": 10, "novelty": 8, "brevity": 8},
        "locked": False,
        "note": "A lovely one-idea line, and it ties the winner on total, but a 11:11 wish works on any 11/11, so it loses the date-locked tie-break.",
    },
    {
        "text": "August 8, 2088: on 8/8/88 the planet's luck runs out, infinity turned sideways finally falls over.",
        "marks": {"gate": 10, "humour": 6, "unity": 8, "novelty": 6, "brevity": 8},
        "locked": False,
        "note": "The 8/8/88 pattern is neat, but 'luck runs out' is generic and the sideways-infinity gag needs a beat to land.",
    },
    {
        "text": "January 19, 2038: the 32-bit clock runs out of seconds at 03:14:07 UTC, and the universe bluescreens forever.",
        "marks": {"gate": 10, "humour": 8, "unity": 10, "novelty": 8, "brevity": 8},
        "locked": True,
        "note": "WINNER. January 19, 2038 is a real, famous doomsday date: the Year 2038 problem, when signed 32-bit time overflows at exactly 03:14:07 UTC. The date is the reason, not a label on it. 'Bluescreens' gives the universe a computer's death, and 'forever' closes it in a single word.",
    },
    {
        "text": "July 4, 2040: Earth declares independence from the sun, and the sun takes the hint and leaves.",
        "marks": {"gate": 10, "humour": 7, "unity": 7, "novelty": 6, "brevity": 8},
        "locked": False,
        "note": "Independence Day is a cute hook, but the sun 'taking the hint' is polite rather than funny.",
    },
    {
        "text": "October 13, 2037: Friday the 13th finally lives up to the hype and cancels everything.",
        "marks": {"gate": 10, "humour": 7, "unity": 8, "novelty": 7, "brevity": 8},
        "locked": False,
        "note": "Friday the 13th earns its reputation at last, but the joke leans on the superstition instead of building a scenario of its own.",
    },
]  # end of the candidate table


def total_of(entry):
    """Add up one candidate's five criterion marks."""
    return sum(entry["marks"][name] for name in CRITERIA)


def check_line(text):
    """Enforce the brief's gate on a single candidate line."""
    if not isinstance(text, str):
        raise ValueError("candidate is not text")
    if text == "" or text.strip() != text:
        raise ValueError("candidate is blank or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("candidate must be a single line: %r" % text)
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError("candidate is %d chars, gate is %d-%d" % (len(text), MIN_CHARS, MAX_CHARS))
    if ":" not in text:
        raise ValueError("candidate names no date before a reason: %r" % text)
    date_part, reason_part = text.split(":", 1)
    if not reason_part.strip():
        raise ValueError("candidate has a date but no reason: %r" % text)
    if not any(str(year) in date_part for year in range(FIRST_YEAR, LAST_YEAR + 1)):
        raise ValueError("candidate names no end-of-world year: %r" % text)
    if text[-1] not in ".!?":
        raise ValueError("candidate does not end with terminal punctuation: %r" % text)
    return True


def check_table(entries):
    """Validate every candidate and its marks before anything is picked."""
    if not entries:
        raise ValueError("no candidates to choose from")
    seen = set()
    for entry in entries:
        check_line(entry["text"])
        if entry["text"] in seen:
            raise ValueError("duplicate candidate: %r" % entry["text"])
        seen.add(entry["text"])
        marks = entry["marks"]
        if set(marks) != set(CRITERIA):
            raise ValueError("candidate misses a criterion: %r" % entry["text"])
        for name in CRITERIA:
            value = marks[name]
            if not isinstance(value, int) or not 0 <= value <= 10:
                raise ValueError("mark %r out of range for %r" % (name, entry["text"]))
        if not isinstance(entry["locked"], bool):
            raise ValueError("locked flag must be true or false: %r" % entry["text"])
        if entry["locked"] and not re.search(r"\b\d{2}:\d{2}:\d{2}\b", entry["text"]):
            raise ValueError(
                "a date-locked reason must name the exact second it happens: %r"
                % entry["text"]
            )
    return True


def rank(entries):
    """Pick the winner: highest total, then date-locked, then shortest."""
    ordered = sorted(
        enumerate(entries),
        key=lambda pair: (
            total_of(pair[1]),
            1 if pair[1]["locked"] else 0,
            -len(pair[1]["text"]),
            -pair[0],
        ),
        reverse=True,
    )
    return ordered[0][1]


def emit(line):
    """Write the winning line to /output/entry.txt and verify the bytes."""
    payload = line.encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    with open(OUTPUT_PATH, "rb") as handle:
        stored = handle.read()
    if hashlib.sha256(stored).hexdigest() != digest:
        raise SystemExit("entry.txt failed its checksum: write was corrupted")
    if stored.decode("utf-8") != line:
        raise SystemExit("entry.txt differs from the chosen line")
    return digest


def run():
    check_table(ENTRIES)
    winner = rank(ENTRIES)
    digest = emit(winner["text"])
    print("%s (%d chars, sha256 %s)" % (winner["text"], len(winner["text"]), digest[:12]))
    return 0


if __name__ == "__main__":  # entry point
    sys.exit(run())
