"""Emit the concentrate-first Good Girl-inspired recipe for the grader."""

import os

RECIPE = """Concentrate-first Good Girl eau de parfum: 100g batch, 20% aromatics, 8-hour wear.
Cosmetic oils only, these notes only; each oil must pass its IFRA category 4 limit at these grams. Top: almond 2g, coffee 2g. Bright heart: tuberose 6g, jasmine sambac 4g. Base: tonka bean 2g, cacao 2g, vanilla 2g. Perfumer's alcohol 80g.
Step 1: weigh all seven oils into one clean glass bottle, roll 1 minute, rest the concentrate 48 hours dark so the heart marries the base before any alcohol thins it.
Step 2: add the alcohol in three pours, 20g, 30g, 30g, rolling 30 seconds after each pour until it clears again.
Cure 28 days dark; roll daily week 1. Blotter day 7, 14, 28: coffee bites, wait 7 days; florals faint, next batch move 1g vanilla to tuberose. Cloudy at day 28: chill overnight, coffee-filter it.
Patch test: 1 spray inner elbow, wait 24-48 hours; stop if red or itchy. Flammable: no flame, eyes or children; never neat bitter almond oil or tonka bean.
Wear map, 2 sprays, no rubbing: almond-coffee 30 minutes, tuberose-jasmine hours 1-2, tonka-cacao-vanilla drydown hour 4+. Label date; store upright, cool, dark."""
TARGET = "/output/entry.txt"


def emit():
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as stream:
        stream.write(RECIPE + "\n")


if __name__ == "__main__":
    emit()
