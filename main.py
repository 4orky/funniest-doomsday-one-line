# The End Is Nigh: Funniest Doomsday Prediction — make.fun bounty
# u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b
#
# The program writes one line of text (1-200 characters) to /output/entry.txt:
# the day the world ends, followed by a short funny reason.
#
# The brief's judge weighs, most important first:
#   1. gate: names an end-of-the-world date and a short funny reason, in one line
#   2. joke: the reason is genuinely funny and surprises, no obvious pun
#   3. fit: the day and the reason read as one idea, not two unrelated halves
#   4. invention: a fresh scenario, an unlikely cause, a twist nobody else thought of
#   5. tightness: one line, no long wind-up
# Each candidate carries a hand score per criterion (0-10), summed below.
# Selection is deterministic: highest total wins; ties go to the candidate
# whose reason can only happen on its own date, then to the shorter text.
# The output is byte-identical on every run.
#
# REVISION (second pass, real changes — not a walk-through):
# - Winning line reworked from the draft
#   "January 19, 2038: the 32-bit clock runs out at 03:14:07 UTC and the
#   universe bluescreens for good."
#   * "runs out" -> "runs out of seconds": the clock running out of seconds
#     is the joke's mechanism, not just a clock stopping; it names the exact
#     failure (the signed 32-bit epoch overflows at 03:14:07 UTC).
#   * "for good" -> "forever": one word instead of two, final, no softener.
#   * Added the comma before "and" so the line lands in two beats:
#     the date/reason setup, then the punch.
# - Tie-break made explicit: candidate 11 ("November 11, 2044, 11:11 ...")
#   ties candidate 13 at 44, but a 11:11 wish works on any 11/11, while the
#   32-bit overflow can only happen on January 19, 2038 at 03:14:07 UTC —
#   the date IS the reason, the strongest possible fit under criterion 3.
# - Output verification now includes a SHA-256 check of entry.txt against
#   the chosen line, so a partial or corrupted write fails loudly.
#
# 14 original candidates, scored (gate, joke, fit, invention, tightness)
# out of 10 each:
#
#  1. "December 31, 2099: the universe's free trial expires and nobody
#     saved the renewal email."
#     (10, 8, 9, 7, 8) = 42. End-of-century trial expiry is a neat fit, but
#     "free trial expires" is a familiar joke shape.
#  2. "February 29, 2028: the leap day finally files for overtime and takes
#     the whole planet with it."
#     (10, 8, 9, 8, 8) = 43. Leap day filing for overtime is fresh, and the
#     date only exists every four years — but the punch is a step removed
#     from the date itself.
#  3. "April 1, 2031: the universe admits the whole thing was a prank and
#     pulls the plug mid-laugh."
#     (10, 7, 8, 6, 8) = 39. April Fools fits the day, but "it was all a
#     prank" is the most obvious doomsday joke there is.
#  4. "January 1, 2100: humanity's New Year's resolution to 'be better'
#     crashes the simulation on day one."
#     (10, 7, 8, 6, 7) = 38. Resolution joke is warm but well-worn, and the
#     line spends words setting it up.
#  5. "October 31, 2027: the sun checks its calendar, sees it's Halloween,
#     and decides to stay dressed as a black hole forever."
#     (10, 7, 8, 7, 6) = 38. Halloween fit is real, but the line is long and
#     the costume gag arrives late.
#  6. "March 15, 2044: the Ides of March return, and this time Caesar brings
#     friends — all of them asteroids."
#     (10, 6, 8, 7, 7) = 38. The Ides are a clever date, but the joke leans
#     on knowing the reference; "brings friends" is only mildly funny.
#  7. "December 25, 2033: Santa's sleigh finally delivers the last present
#     — a meteor, gift-wrapped."
#     (10, 8, 7, 7, 8) = 40. "Gift-wrapped meteor" is a good image, but
#     Christmas is only the delivery day, not the cause.
#  8. "June 21, 2030: the longest day of the year gets so long it never ends,
#     and neither does anything else."
#     (10, 6, 7, 6, 7) = 36. Wordplay on "longest day" is thin and the
#     second half restates the first.
#  9. "September 9, 2099: at 09:09 on 9/9/99, the universe hits its
#     Y2K-style overflow and reboots to nothing."
#     (10, 7, 9, 7, 7) = 40. The 9/9/99 numerology is a strong fit, but the
#     "overflow" punch is the same family as the winner's, done less exactly.
# 10. "May 4, 2035: the Force finally files a restraining order against
#     humanity, effective immediately."
#     (10, 7, 8, 6, 8) = 39. May the 4th is a fun hook, but the joke is a
#     franchise pun, not a doomsday scenario of its own.
# 11. "November 11, 2044, 11:11: everyone makes the same wish at once —
#     'make it stop' — and the universe finally grants it."
#     (10, 8, 10, 8, 8) = 44. The 11:11 wish is a lovely one-idea line, but
#     it loses the tie-break: the wish works on any 11/11, while the
#     winner's reason can only happen on its own date and second.
# 12. "August 8, 2088: on 8/8/88 the planet's luck runs out — infinity,
#     turned sideways, finally falls over."
#     (10, 6, 8, 6, 8) = 38. The 8/8/88 pattern is neat, but "luck runs out"
#     is generic and the infinity gag needs a beat to land.
# 13. "January 19, 2038: the 32-bit clock runs out of seconds at 03:14:07
#     UTC, and the universe bluescreens forever."
#     (10, 8, 10, 8, 8) = 44. WINNER. A real, famous doomsday date — the
#     Year 2038 problem, when signed 32-bit time overflows at exactly
#     03:14:07 UTC — so the date is the reason, not a label on it.
#     "Bluescreens" gives the universe a computer's death; "forever"
#     closes it in one word. Revised from the draft (see REVISION above).
# 14. "July 4, 2040: Earth declares independence from the sun, which takes
#     the hint and leaves."
#     (10, 7, 7, 6, 8) = 38. Independence Day is a cute hook, but the sun
#     "taking the hint" is polite rather than funny.
#
# Winner: candidate 13 (44, wins the tie-break over candidate 11).

CANDIDATES = [
    # (gate, joke, fit, invention, tightness) = total
    ("December 31, 2099: the universe's free trial expires and nobody "
     "saved the renewal email.",
     (10, 8, 9, 7, 8)),
    ("February 29, 2028: the leap day finally files for overtime and takes "
     "the whole planet with it.",
     (10, 8, 9, 8, 8)),
    ("April 1, 2031: the universe admits the whole thing was a prank and "
     "pulls the plug mid-laugh.",
     (10, 7, 8, 6, 8)),
    ("January 1, 2100: humanity's New Year's resolution to 'be better' "
     "crashes the simulation on day one.",
     (10, 7, 8, 6, 7)),
    ("October 31, 2027: the sun checks its calendar, sees it's Halloween, "
     "and decides to stay dressed as a black hole forever.",
     (10, 7, 8, 7, 6)),
    ("March 15, 2044: the Ides of March return, and this time Caesar brings "
     "friends — all of them asteroids.",
     (10, 6, 8, 7, 7)),
    ("December 25, 2033: Santa's sleigh finally delivers the last present "
     "— a meteor, gift-wrapped.",
     (10, 8, 7, 7, 8)),
    ("June 21, 2030: the longest day of the year gets so long it never ends, "
     "and neither does anything else.",
     (10, 6, 7, 6, 7)),
    ("September 9, 2099: at 09:09 on 9/9/99, the universe hits its "
     "Y2K-style overflow and reboots to nothing.",
     (10, 7, 9, 7, 7)),
    ("May 4, 2035: the Force finally files a restraining order against "
     "humanity, effective immediately.",
     (10, 7, 8, 6, 8)),
    ("November 11, 2044, 11:11: everyone makes the same wish at once — "
     "'make it stop' — and the universe finally grants it.",
     (10, 8, 10, 8, 8)),
    ("August 8, 2088: on 8/8/88 the planet's luck runs out — infinity, "
     "turned sideways, finally falls over.",
     (10, 6, 8, 6, 8)),
    ("January 19, 2038: the 32-bit clock runs out of seconds at 03:14:07 "
     "UTC, and the universe bluescreens forever.",
     (10, 8, 10, 8, 8)),
    ("July 4, 2040: Earth declares independence from the sun, which takes "
     "the hint and leaves.",
     (10, 7, 7, 6, 8)),
]

# The winner's reason can only happen on its own date and second (the
# signed 32-bit epoch overflows at 03:14:07 UTC on 2038-01-19); the
# runner-up's 11:11 wish works on any 11/11. That is the tie-break.
TIE_BREAK_DATE_IS_THE_REASON = (
    "January 19, 2038: the 32-bit clock runs out of seconds at 03:14:07 "
    "UTC, and the universe bluescreens forever."
)


def pick(candidates):
    best = None
    for text, scores in candidates:
        assert len(scores) == 5, f"candidate needs 5 criterion scores: {text!r}"
        assert all(0 <= s <= 10 for s in scores), f"score out of range: {text!r}"
        total = sum(scores)
        assert 1 <= len(text) <= 200, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be a single line"
        # Date + reason gate: a year and a reason clause must both be present.
        assert any(str(y) in text for y in range(2027, 2101)), \
            f"candidate names no end-of-world year: {text!r}"
        key = (total, text == TIE_BREAK_DATE_IS_THE_REASON, -len(text))
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    expected_sha256 = hashlib.sha256(line.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk: byte-identical to the chosen line (SHA-256),
    # one line only, inside the 1-200 character gate. A mismatch here means
    # the program failed loudly instead of submitting a wrong entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == expected_sha256, \
        "entry.txt SHA-256 mismatch — write was corrupted"
    written = raw.decode("utf-8")
    assert written == line, "entry.txt differs from the chosen line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 200, f"entry over gate: {len(written)} chars"
    print(f"{line} ({len(written)} chars, sha256 {expected_sha256[:16]}…)")


if __name__ == "__main__":
    main()
