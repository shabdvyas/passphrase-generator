#!/usr/bin/env python3
"""Passphrase Generator - memorable, strong passphrases from random words.

Generate passphrases like ``correct-horse-battery-staple`` that are easy to
remember but hard to guess. Uses the ``secrets`` module for secure randomness.

Usage:
    python3 passphrase_generator.py
    python3 passphrase_generator.py --words 5 --separator _
    python3 passphrase_generator.py --words 4 --capitalize --number --symbol
    python3 passphrase_generator.py --count 3
"""

import argparse
import secrets
import string

WORDS = [
    "apple", "anchor", "autumn", "banana", "beacon", "bicycle", "blossom",
    "brave", "bridge", "breeze", "bronze", "bubble", "cactus", "candle",
    "canvas", "castle", "cheetah", "cherry", "cipher", "citrus", "cloud",
    "cobalt", "comet", "compass", "copper", "coral", "cosmos", "cricket",
    "crystal", "curious", "dancer", "danger", "delta", "desert", "diamond",
    "dolphin", "dragon", "dream", "eagle", "earth", "eclipse", "ember",
    "emerald", "engine", "falcon", "feather", "fern", "festival", "flame",
    "forest", "fortune", "freedom", "galaxy", "garden", "garnet", "giant",
    "glacier", "globe", "golden", "granite", "grape", "gravity", "harbor",
    "harmony", "harvest", "hazel", "heron", "hidden", "horizon", "hunter",
    "iceberg", "igloo", "infinity", "iron", "island", "ivory", "jaguar",
    "jasmine", "journey", "jungle", "jupiter", "karma", "kayak", "keeper",
    "kitten", "lantern", "laser", "laurel", "lavender", "lemon", "leopard",
    "liberty", "lightning", "lion", "lotus", "lucky", "lunar", "magnet",
    "mango", "maple", "marble", "mariner", "meadow", "melody", "mercury",
    "meteor", "midnight", "mint", "mirror", "misty", "modern", "monkey",
    "moon", "morning", "mountain", "music", "mystery", "nebula", "nectar",
    "neon", "nickel", "night", "noble", "nomad", "north", "nova", "oak",
    "oasis", "ocean", "onyx", "opal", "orbit", "orchid", "oxygen", "panda",
    "paper", "pebble", "penguin", "pepper", "phoenix", "piano", "pilot",
    "pine", "pioneer", "pirate", "planet", "pluto", "polar", "prism",
    "pumpkin", "quartz", "quest", "quiet", "rabbit", "radar", "rainbow",
    "raven", "reef", "rider", "river", "rocket", "rose", "ruby", "runner",
    "safari", "sailor", "salmon", "sapphire", "saturn", "scarlet", "shadow",
    "silver", "skywalker", "snake", "snow", "solar", "sonic", "sparrow",
    "spirit", "spring", "star", "storm", "summit", "sunset", "swift",
    "temple", "thunder", "tiger", "timber", "topaz", "tornado", "tulip",
    "turtle", "twilight", "ultra", "umber", "unicorn", "valley", "velvet",
    "venus", "violet", "violin", "vision", "volcano", "voyage", "walnut",
    "wander", "warrior", "water", "wave", "whale", "wheat", "whisper",
    "willow", "wind", "winter", "wisdom", "wizard", "wolf", "wonder",
    "yellow", "yonder", "zebra", "zenith", "zephyr", "zodiac",
]

SYMBOLS = "!@#$%&*?+="


def generate_passphrase(words=4, separator="-", capitalize=False,
                        add_number=False, add_symbol=False):
    """Return one passphrase built from random words."""
    picked = [secrets.choice(WORDS) for _ in range(words)]
    if capitalize:
        picked = [w.capitalize() for w in picked]
    phrase = separator.join(picked)
    if add_number:
        phrase += separator + str(secrets.randbelow(100))
    if add_symbol:
        phrase += secrets.choice(SYMBOLS)
    return phrase


def entropy_bits(words, add_number=False, add_symbol=False):
    """Estimate entropy in bits for the chosen settings."""
    import math
    bits = words * math.log2(len(WORDS))
    if add_number:
        bits += math.log2(100)
    if add_symbol:
        bits += math.log2(len(SYMBOLS))
    return bits


def main():
    parser = argparse.ArgumentParser(
        description="Generate memorable, strong passphrases from random words.")
    parser.add_argument("--words", type=int, default=4,
                        help="Number of words in the passphrase (default: 4)")
    parser.add_argument("--separator", default="-",
                        help="Separator between words (default: -)")
    parser.add_argument("--capitalize", action="store_true",
                        help="Capitalize each word")
    parser.add_argument("--number", action="store_true",
                        help="Append a random 2-digit number")
    parser.add_argument("--symbol", action="store_true",
                        help="Append a random symbol")
    parser.add_argument("--count", type=int, default=1,
                        help="How many passphrases to generate (default: 1)")
    args = parser.parse_args()

    if args.words < 2 or args.words > 12:
        parser.error("--words must be between 2 and 12")
    if args.count < 1 or args.count > 20:
        parser.error("--count must be between 1 and 20")

    for _ in range(args.count):
        print(generate_passphrase(args.words, args.separator, args.capitalize,
                                  args.number, args.symbol))
    bits = entropy_bits(args.words, args.number, args.symbol)
    print(f"\nEstimated strength: ~{bits:.0f} bits of entropy "
          f"({len(WORDS)}-word list, {args.words} words)")


if __name__ == "__main__":
    main()
