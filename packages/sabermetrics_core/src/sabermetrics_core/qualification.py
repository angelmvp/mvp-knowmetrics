"""Calificación mínima para leaderboards.

Regla de la MLB: 3.1 apariciones al plato por juego de equipo (bateadores) y
1 entrada por juego de equipo (pitchers). En 162 juegos: 502 PA y 162 IP.
Se usa el entero inferior de 3.1 × juegos (consistente con 502 en 162 juegos).
VERIFICAR contra una fuente oficial antes de publicar (ver docs/03-datos.md).
"""

from __future__ import annotations

import math

PA_PER_TEAM_GAME = 3.1
IP_PER_TEAM_GAME = 1


def min_plate_appearances(team_games: int) -> int:
    return math.floor(round(PA_PER_TEAM_GAME * team_games, 6))


def min_outs_pitcher(team_games: int) -> int:
    """Mínimo de outs para un pitcher (1 IP por juego = 3 outs por juego)."""
    return IP_PER_TEAM_GAME * 3 * team_games


def qualifies_batter(pa: int, team_games: int) -> bool:
    return pa >= min_plate_appearances(team_games)


def qualifies_pitcher(outs: int, team_games: int) -> bool:
    return outs >= min_outs_pitcher(team_games)
