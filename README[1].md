# Attendance Tracker

A command-line Python app that tells you how many classes you can skip, or how many you must attend, to meet your attendance requirement (default 75%).

## Features
- Track multiple subjects, each with its own required percentage
- Mark classes as attended or missed
- Data saved locally in `attendance.json`

## Run
Requires Python 3.8+. No extra packages.

```bash
python main.py
```

## Test
```bash
python -m unittest
```

## Example
```
Maths: 30/36 (83.33%, need 75%) -> you can skip 4 class(es)
```
