# Passphrase Generator

![Python](https://img.shields.io/badge/python-3.8%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![Stdlib](https://img.shields.io/badge/stdlib-only-orange)

Generate memorable, strong passphrases from random words — easy to remember, hard to guess.

## Features

- Random word passphrases (e.g. `correct-horse-battery-staple`) using the secure `secrets` module
- Choose the number of words (2–12) and a custom separator
- Optional capitalisation, random 2-digit number, and random symbol
- Generate up to 20 passphrases at once
- Estimates the passphrase strength in bits of entropy

## How to Run

```bash
python3 passphrase_generator.py
python3 passphrase_generator.py --words 5 --separator _
python3 passphrase_generator.py --words 4 --capitalize --number --symbol
python3 passphrase_generator.py --count 3
```

## Example Output

```
$ python3 passphrase_generator.py --words 4 --capitalize --number
Mirror-Noble-Sapphire-Dragon-37

Estimated strength: ~38 bits of entropy (226-word list, 4 words)
```

## Author

Shabd Vyas
