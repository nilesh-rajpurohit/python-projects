# Number Guessing Game

A terminal game where the computer picks a random number between 1 and 100, and the player has to guess it. After each guess, the game says "too high" or "too low". It shows the number of attempts when the player wins.

## How to run

```bash
python guess_game.py
```

## Concepts used

- `random.randint` to pick the secret number
- `input()` and `int()` to read guesses
- `while` loop with `break`
- `if` / `elif` / `else` to compare guesses
- A counter variable for attempts

## What I found tricky

Pehle input() ka result string tha, to int() lagana bhool gaya.
Loop kab break karna hai, ye samajhne mein time laga.