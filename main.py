"""Funniest Loading Screen Tip for Real Life Wins.

Draft candidates, written for this entry:
1. Tip: Charge your phone before ten percent; at three, every app
   you own starts a farewell tour.
2. Tip: Put the keys in the same bowl nightly; future you is no
   detective, just a man in yesterday's shirt.
3. Tip: If the sink is full, wash one cup first; quests shrink
   when the opening boss is a mug.
4. Tip: Reply to the oldest unread message first; since Tuesday
   it has been levelling up into a family emergency.

Candidate 4 wins: a chore everyone is quietly avoiding, advice in
fake-helpful loading-screen voice, and one clean turn — the ignored
message has been levelling up while you looked away.
"""

import os

TIP = (
    "Tip: Reply to the oldest unread message first; since Tuesday "
    "it has been levelling up into a family emergency."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
