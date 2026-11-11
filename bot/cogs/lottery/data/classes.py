"""Lottery bet tiers, ported from the old apostas cog (dados/classes.py).

The tier names are part of the game's Brazilian lottery vocabulary and are
kept as-is on purpose (they are game content, not UI strings).
"""

from dataclasses import dataclass


@dataclass
class BetTier:
    """Pricing tier for a bet with a given amount of picked numbers."""

    name: str
    value: int
    match_name: str


# Keyed by the amount of picked numbers in the bet (1..6 use the minimum
# cost of 5 cookies; 7..15 follow the table below).
betting_tiers: dict[int, BetTier] = {
    1: BetTier("Uma dezena", 5, "Dezena"),
    2: BetTier("Duque", 5, "Duque"),
    3: BetTier("Terno", 5, "Terno"),
    4: BetTier("Quadra", 5, "Quadra"),
    5: BetTier("Quina", 5, "Quina"),
    6: BetTier("Sena", 5, "Sena"),
    7: BetTier("Heptasena", 11, "Septena"),
    8: BetTier("Octasena", 25, "Octena"),
    9: BetTier("Nonasena", 63, "Nona"),
    10: BetTier("Decasena", 187, "Dezena"),
    11: BetTier("Hendecasena", 346, "Undezena"),
    12: BetTier("Dodecasena", 649, "Dozezena"),
    13: BetTier("Tridecasena", 943, "Trezena"),
    14: BetTier("Tetradasena", 1038, "Quatorzena"),
    15: BetTier("Pentadasena", 1294, "Fechamento"),
}
