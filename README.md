# I Have a List — Trivia Engine

A desktop sports trivia application built in Python with CustomTkinter. Play preset quizzes, build your own, and save everything to a persistent quiz bank.

## Features

- **Quick Play presets** — jump straight into ready-made sports trivia quizzes
- **Custom quiz builder** — create your own quizzes with hints, answers, and accepted aliases
- **Multiple game modes** — ranked-list, hint-board, and years-past formats
- **Quiz bank** — quizzes are stored as modular JSON files, so new preset packs drop in without code changes
- **Smart answer matching** — guesses are normalized and checked against the answer plus its aliases, so "LA Lakers" and "Los Angeles Lakers" both count
- **Scoring, strikes, and undo** — full game-state tracking during play
- **Fullscreen gameplay** — custom-drawn backgrounds and team-logo support (NBA/NFL) rendered with Pillow

## Tech

- Python
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) for the UI
- [Pillow](https://python-pillow.org/) for image rendering
- JSON for quiz storage

## Running it

```bash
pip install customtkinter pillow
python main.py
```

## About

Built by Jackson Driscoll, Computer Engineering student at UMass Amherst (Class of 2028).
