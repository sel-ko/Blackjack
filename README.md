# Blackjack

A terminal-based Blackjack game written in Python. The project uses a small object-oriented structure to model the deck, players, game logic, and table display while keeping the actual entry point easy to follow.

![Blackjack terminal preview](assets/terminal-preview.png)

## Features

- Interactive command-line gameplay.
- Standard 52-card deck with shuffled dealing.
- Player actions for `hit` / `h` and `stand` / `s`.
- Dealer draws automatically until reaching at least 17.
- Blackjack, bust, tie, player win, and dealer win outcomes.
- Unicode card art with a hidden dealer card during the player turn.
- Replay prompt after each round.

## Project Structure

```text
Blackjack/
|-- art.py          # ASCII logo and card rendering helpers
|-- component.py    # Card ranks, suits, values, and table width
|-- logic.py        # Deck, Player, Compute, and Display classes
|-- main.py         # Game loop and round orchestration
|-- README.md       # Project documentation
`-- .gitignore      # Local Python/editor files ignored by Git
```

## Requirements

- Python 3.10 or newer
- A terminal that supports Unicode characters

This project does not require any third-party packages.

## Getting Started

Clone the project, open the project directory, and run:

```bash
python main.py
```

On Windows PowerShell, if card symbols do not display correctly, run the game with UTF-8 output enabled:

```powershell
$env:PYTHONIOENCODING='utf-8'
python main.py
```

## How To Play

The goal is to beat the dealer without going over 21.

1. The player and dealer each receive two cards.
2. The dealer's first card is hidden during the player's turn.
3. Choose `hit` or `h` to draw another card.
4. Choose `stand` or `s` to end your turn.
5. The dealer reveals their cards and draws until their hand value is at least 17.
6. The winner is determined by Blackjack rules.

## Card Values

- Number cards are worth their printed value.
- Jack, Queen, and King are worth 10.
- Ace starts as 11 and is reduced to 1 if needed to avoid busting.

## Example Session

```text
Hit or Stand? s
You win
Continue Playing? n
```

## Code Overview

- `Deck` creates, shuffles, and deals cards from a standard card list.
- `Player` stores a hand, supports drawing cards, and calculates hand value.
- `Compute` handles Blackjack checks, turn flow, dealer behavior, replay input, and winner selection.
- `Display` clears the terminal and renders the current table with card art.

## Notes

The game currently runs as a local terminal experience. Because card order is shuffled randomly each round, your hands and outcomes will vary from the preview shown above.
