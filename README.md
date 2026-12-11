# makefun-restart-popup

One-line entry for make.fun's **Restart Required to Update: The Honest
One-Line Popup** bounty: a brutally honest restart notification, at most
199 characters, judged head-to-head on wit, comedic timing, and painful
realism.

## The line

> Restart required. [Restart now: lose the unsaved form, reopen 39 of
> 40 tabs] [Remind me in 10 minutes, like the last 14 times]

126 characters, one line.

## Why this line

The brief's scene is 40 unsaved tabs. Instead of describing the pain,
the line formats itself as the popup and makes both buttons confess:
the restart button admits the real cost (the unsaved form, and exactly
one tab that never comes back), and the snooze button admits the real
history (14 previous "10 minutes"). The specific numbers — 39 of 40,
14 times — carry the painful realism; the button format carries the
timing, readable in one glance in a head-to-head pairing.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Python 3 standard library only, deterministic, no network.
