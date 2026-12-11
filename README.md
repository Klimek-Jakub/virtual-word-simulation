# Virtual World Simulator (Python)

A turn-based 2D world simulator written in Python with a Tkinter GUI. Animals and plants live on a 20×20 board, move, fight, breed and spread. The player controls a Human with a special ability.

Created as an Object-Oriented Programming project at Gdańsk University of Technology.

## Features

- **Two world types:** a square grid or a hexagonal grid (chosen at start), with movement and neighbourhood rules adapted to each.
- **6 animal species + Human** and **5 plant species**, each with its own behaviour.
- **Turn order** based on initiative, then age (older first).
- **Breeding** of animals of the same species and **spreading** of plants.
- **Event log** showing fights, births, eating and other events.
- **Save and load** the world state (`pickle`).
- **Spawning organisms** by clicking an empty cell and choosing a species.

## Organisms

| Organism | Strength | Initiative | Special behaviour |
|---|---|---|---|
| Human | 5 | 4 | Controlled by the player, special ability *Purification* |
| Wolf | 9 | 5 | – |
| Sheep | 4 | 4 | – |
| Fox | 3 | 7 | Never moves onto a stronger organism |
| Turtle | 2 | 1 | Moves only 25% of the time, repels attackers with strength < 5 |
| Antelope | 4 | 4 | Moves 2 cells, 50% chance to escape a fight |
| CyberSheep | 11 | 4 | Hunts the nearest Sosnowsky's hogweed and is immune to it |
| Grass | 0 | 0 | – |
| Sow thistle | 0 | 0 | 3 spreading attempts per turn |
| Guarana | 0 | 0 | Permanently gives +3 strength to the animal that eats it |
| Belladonna | – | 0 | Kills any animal that eats it |
| Sosnowsky's hogweed | 10 | 0 | Kills animals next to it and any animal that eats it (except CyberSheep) |

**Purification:** the Human destroys all adjacent animals; after use the ability has a 5-turn cooldown.

## OOP design

- `Organism` – abstract base class with `action()`, `collision()` and `cloneOrganism()`.
- `Animal` and `Plant` – abstract classes with shared behaviour (random movement and breeding / spreading).
- Each species is a subclass that overrides only what makes it different.
- `World` – stores organisms, runs turns, handles neighbourhoods and save/load.
- `GameWindow` – Tkinter GUI for both board types.

## Controls

| Key | Square grid | Hex grid |
|---|---|---|
| Move | `W` `A` `S` `D` | `Q` `W` `A` `S` `Z` `X` |
| Special ability | `R` | `R` |
| Next turn | `N` or *Next turn* button | `N` or *Next turn* button |
| Show author | `I` | `I` |

Click an empty cell to add a new organism.

## Run

Requires Python 3 with Tkinter (included in standard Python installations).

```bash
python3 main.py
```
