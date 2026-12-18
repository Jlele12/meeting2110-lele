#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting (u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65).

One text, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "I missed the meeting because my calendar app sent the reminder to my other personality, and he does not do Zoom."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
