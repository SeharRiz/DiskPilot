# DiskPilot
Linux-based disk scheduling and I/O performance analysis tool (OS Lab project).

## Algorithm function rule
Every algorithm uses the same input and output.

def name(head, requests, max_track, direction="up"):
    returns {"order": [...], "path": [...], "total": int}

- order = order requests are served
- path = every track the head visits, starting at head
- total = total head movement

## Decision
C-SCAN return jump to track 0 counts as head movement: YES / NO (to be agreed)

## Team rule
Work only on your own files. Run `git pull` before starting and `git push` when done.
