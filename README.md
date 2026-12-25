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

Enter a name when asked. Capital letters don't matter.

```
Pokemon: Pikachu

===== POKEDEX =====

Name: Pikachu

|-- ID: 25
|-- Height: 4
|-- Weight: 60 kgs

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

- A misspelled or unknown name stops the program with an error.
- Height and weight are shown in PokeAPI's own units, tenths of a meter and tenths of a kilogram. The `kgs` label is wrong: Pikachu's `60` means 6.0 kg.
- A line of raw field names is printed before the results.

## Planned improvements

- [ ] Show a friendly message when a name isn't found, and ask again
- [ ] Convert height to meters and weight to kilograms
- [ ] Remove the leftover debug output and unused code
- [ ] Show types and base stats

## Credits

Data comes from [PokeAPI](https://pokeapi.co/). Pokemon and Pokemon character names are trademarks of Nintendo. This is a fan-made learning project and isn't affiliated with or endorsed by Nintendo.
