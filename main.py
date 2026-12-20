#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick -- make.fun entry.

Writes one one-line excuse for calling in sick to work to
/output/entry.txt. Stdlib only. Deterministic: the same text on
every run.

Judge brief, criteria 1-5 (verbatim from the competition rules,
most important first):
1. Anything that is not a one-line excuse for calling in sick to
   work loses to any excuse for calling in sick to work.
2. Funniest: the excuse that makes a reader laugh most.
3. Lands hardest: the strongest immediate comic impact, with a
   punchline that hits cleanly.
4. Single-line form: it reads as one line rather than a
   multi-line scene.
5. Fits the stated limit of at most 160 characters.
Length for its own sake does not count.

Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters,
not only white space. One entry per account; top 10 share $2.

Field check (204 entries at build time, titles as proxy): the
saturated premises are immune-system unionized/on strike (at
least 10), voice quit/resigned/filed separately (4), cat
approvals and resignations (8), Roomba hostage negotiations
(2), smartwatch crash alerts and step counts (8), soul saw the
inbox / soul on leave (7), pillow and blanket signing the sick
note (3), thermometer jokes (4), parrot with the cough (4),
goldfish (2), haunted kazoo/accordion (3), body filed for
PTO/divorce and body votes (5), WebMD verdicts (2), the
before-photo medicine commercial (2), and fever delirium with
pants worn as a shirt (2). Both candidates below avoid every
one of those premises and work in first-person sick-call voice.
"""

import os
import sys

CANDIDATE_A = (
    "At urgent care the nurse asked for my symptoms, I "
    "described a normal Tuesday, and she wrote: 'Chronic. "
    "Incurable. Bed rest, effective immediately.'"
)
# Candidate A (SELECTED): medical-authority misdiagnosis. One
# scene (urgent care, a nurse taking symptoms), one turn (the
# symptoms turn out to be an ordinary workday) and the
# punchline in the last words as a quoted chart note:
# 'Chronic. Incurable. Bed rest, effective immediately.'
# "A normal Tuesday" beats the first draft's "my job": it is
# the specific, recognisable detail the reader laughs at --
# everyone has lived that Tuesday -- and it makes the nurse's
# verdict land on the job itself rather than on a vague
# complaint. Submit-turn revision (criterion 3, lands
# hardest): the chart note now falls in three clipped
# verdict beats instead of one comma-and-dash phrase, so the
# punchline hits cleanly beat by beat and "effective
# immediately" lands as the final bureaucratic stamp; "asked
# for my symptoms" also reads as the natural clinic phrase.
# The bureaucratic sign-off makes the excuse read as a real
# sick-call story with a doctor's note attached, which is
# exactly the voice criterion 1 rewards. 147 characters.

CANDIDATE_B = (
    "At 6:58 I took three COVID tests before calling in: "
    "negative, negative, and the third just said 'nice try.'"
)
# Candidate B (runner-up): self-own object verdict. An exact
# time (6:58), a count (three tests), and a quoted punchline
# in the last words ('nice try.'). It lands cleanly and is
# the shorter of the two at 107 characters, but it reads as
# an admission of faking rather than an excuse, so it is
# weaker on criterion 1, and the talking-test format is a
# circulating meme shape, weaker on freshness than Candidate
# A's misdiagnosis turn.

ENTRY = CANDIDATE_A

# Competition limit for the entry text: at most 160 characters.
MAX_CHARS = 160


def validate_entry(text):
    """Validate an entry against the competition limits.

    Returns a list of failed-check messages (empty when all
    pass). Checks: 1-160 characters, not only white space, a
    single line with no newline characters, no leading or
    trailing whitespace, no control characters, and the
    judge-brief self-checks below.
    """
    failures = []
    char_count = len(text)
    if not 1 <= char_count <= MAX_CHARS:
        failures.append(
            "char-count: entry is %d characters, must be 1-%d"
            % (char_count, MAX_CHARS)
        )
    if not text.strip():
        failures.append("not-only-whitespace: entry is only white space")
    if "\n" in text or "\r" in text:
        failures.append("single-line: entry contains a newline character")
    if text != text.strip():
        failures.append(
            "no-surrounding-whitespace: entry has leading or "
            "trailing whitespace"
        )
    control = [ch for ch in text if ord(ch) < 32 or ord(ch) == 127]
    if control:
        failures.append(
            "no-control-characters: entry contains %d control "
            "character(s)" % len(control)
        )
    # Judge-criteria self-checks. Criterion 1: first-person
    # sick-call voice, so the line must contain a first-person
    # marker. Criterion 3: the punchline is a quote in the
    # last words, so the line must end with a closing quote
    # after a full stop. Criterion 4 is the single-line check
    # above; criterion 5 is the char-count check above.
    if " I " not in " %s " % text and not text.startswith("I "):
        failures.append(
            "first-person: entry carries no first-person marker"
        )
    if not text.rstrip().endswith(".'"):
        failures.append(
            "quote-punchline: entry does not end with a quoted "
            "punchline in the last words"
        )
    if text.count("'") < 2:
        failures.append(
            "quote-pair: entry has no opening and closing quote"
        )
    return failures


def check_entry():
    """Validate the selected entry and the runner-up, writing nothing.

    Returns 0 when both candidates pass, 1 otherwise. Used by
    the --check mode so the entry can be verified locally
    without touching /output.
    """
    ok = True
    for name, text in (("selected", ENTRY), ("runner-up", CANDIDATE_B)):
        failures = validate_entry(text)
        byte_count = len(text.encode("utf-8"))
        if failures:
            ok = False
            for failure in failures:
                print(
                    "check %s FAILED: %s" % (name, failure),
                    file=sys.stderr,
                )
        else:
            print(
                "check %s OK: %d chars, %d bytes, single line, "
                "quoted punchline in the last words"
                % (name, len(text), byte_count)
            )
    return 0 if ok else 1


def main():
    if "--check" in sys.argv[1:]:
        sys.exit(check_entry())
    failures = validate_entry(ENTRY)
    if failures:
        for failure in failures:
            print("entry gate FAILED: %s" % failure, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    # Round-trip verification: re-read the file and confirm it
    # is byte-identical to the selected entry, with no
    # trailing newline.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        print(
            "round-trip FAILED: /output/entry.txt does not match "
            "the selected entry",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
