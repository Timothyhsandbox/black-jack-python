# Blackjack Python

A terminal-based Blackjack game built in Python that simulates standard casino Blackjack. The project is implemented using object-oriented programming and includes betting, insurance, split hands, double down, chip management, and automated dealer logic.

## Features

- Standard 52-card deck
- Chip management and betting system
- Hit / Stand
- Split pairs
- Double Down
- Insurance bets
- Automated dealer following casino rules (hits until 17)
- Automatic Ace value adjustment (11 ↔ 1)
- Input validation
- New shuffled deck every round

## Technologies

- Python 3
- Object-Oriented Programming (OOP)
- Random module

## Project Structure

```
black-jack-python/
│
├── black_jack.py
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Timothyhsandbox/black-jack-python.git
```

Navigate to the project directory:

```bash
cd black-jack-python
```

Run the game:

```bash
python black_jack.py
```

## Gameplay

1. Enter your starting chip balance.
2. Place a bet for the round.
3. Choose from the available actions:
   - Hit
   - Stand
   - Double Down
   - Split (when eligible)
   - Insurance (when dealer shows an Ace)
4. The dealer automatically plays according to standard Blackjack rules.
5. Continue playing until you choose to quit or run out of chips.

## Programming Concepts

- Object-Oriented Programming
- Inheritance
- Class Design
- Game State Management
- Input Validation
- Randomized Simulation
- Conditional Logic
- Lists and Dictionaries

## Author

Timothy Dan Hines

---

This project was developed as a learning exercise to strengthen Python programming and object-oriented design skills.
