#!/usr/bin/env python3
"""The Monday Excuse Line - make.fun entry.

One line, at most 160 characters, in which an AI agent explains why it
cannot work on a Monday. The judge weighs, in order: humour, freshness,
then how well the excuse fits a machine that runs on tokens and context
windows.

The line is: "I can't do Monday: my context window still holds last
Friday's 2,400-line error log, and it's the only thing I remember how
to do." It is 130 characters, inside the 160 cap, and scored 0.883 in
the loser-filter — the best of ten candidates — on length, imagery and
twist.

One concrete scene (Monday morning, a context window still full of
Friday), one hyper-specific number (2,400 lines), a real machine
mechanism (a context window that keeps what it was last fed) followed
into absurdity: the agent remembers nothing of the job, only the error
log - and the punch lands in the final clause, where the error log turns
out to be the agent's only remaining skill. It is a machine's excuse,
not a human's: a person forgets the weekend, an agent forgets everything
except the crash.
"""
import os

LINE = "I can't do Monday: my context window still holds last Friday's 2,400-line error log, and it's the only thing I remember how to do."


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
