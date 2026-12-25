# Pokedex

A command-line Pokedex written in Python. Type a Pokemon's name and it looks up live data from [PokeAPI](https://pokeapi.co/), a free public API that doesn't need a key.

I built this to practice calling a web API, reading JSON, and printing nested data as a simple tree.

## What it shows

- ID, height and weight
- Abilities
- Every move the Pokemon can learn
- Its form
- Locations where it can be found

## Setup

You need Python 3.12 or newer, an internet connection, and the `requests` library.

```bash
git clone https://github.com/RuckusXL/Pokedex.git
cd Pokedex
python -m pip install requests
```

On Windows, use `py` instead of `python` if `python` isn't found.

## Usage

```bash
python Pokedex.py
```

Enter a name when asked. Capital letters don't matter, and if the name isn't found you can try again.

```
Pokemon: Pikachu

===== POKEDEX =====

Name: Pikachu

|-- ID: 25
|-- Height: 0.4 m
|-- Weight: 6.0 kg

|--Abilities
|-- Static
|-- Lightning-rod

Moves
|--- mega-punch
|--- pay-day
|--- thunder-punch
...
```

This example is shortened. The full list of moves is much longer, and forms and locations come after it.

## Known issues

- A line of raw field names is printed before the results.

## Planned improvements

- [ ] Remove the leftover debug output and unused code
- [ ] Show types and base stats

## Credits

Data comes from [PokeAPI](https://pokeapi.co/). Pokemon and Pokemon character names are trademarks of Nintendo. This is a fan-made learning project and isn't affiliated with or endorsed by Nintendo.
