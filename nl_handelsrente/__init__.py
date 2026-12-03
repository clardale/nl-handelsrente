"""Wettelijke handelsrente en buitengerechtelijke incassokosten (BIK) voor Nederlandse facturen.

Zonder afhankelijkheden. Bedragen in euro, indicatief: controleer bij een geschil de bron.
"""

from __future__ import annotations

from datetime import date, timedelta

__all__ = ["TARIEVEN", "tarief_op", "incassokosten", "rente", "totaal"]

# (ingangsdatum, percentage): ECB-herfinancieringsrente plus 8 procentpunt, per 1 januari en 1 juli.
TARIEVEN: tuple[tuple[date, float], ...] = (
    (date(2024, 1, 1), 12.5),
    (date(2024, 7, 1), 12.25),
    (date(2025, 1, 1), 11.15),
    (date(2025, 7, 1), 10.15),
    (date(2026, 1, 1), 10.15),
    (date(2026, 7, 1), 10.4),
)

# (grootte van de schijf, percentage); de laatste schijf heeft geen grens. Minimum 40, maximum 6.775.
_STAFFEL = ((2500, 15.0), (2500, 10.0), (5000, 5.0), (190000, 1.0), (None, 0.5))
_BIK_MIN, _BIK_MAX = 40.0, 6775.0


def tarief_op(dag: date) -> float:
    """Het handelsrentepercentage op een dag (voor 2024 geldt het eerste bekende tarief)."""
    gekozen = TARIEVEN[0][1]
    for ingang, pct in TARIEVEN:
        if dag >= ingang:
            gekozen = pct
    return gekozen


def incassokosten(hoofdsom: float) -> float:
    """Maximaal toegestane incassokosten (BIK) exclusief btw, volgens de staffel."""
    rest, som = hoofdsom, 0.0
    for grens, pct in _STAFFEL:
        deel = rest if grens is None else min(rest, grens)
        som += deel * pct / 100
        rest -= deel
        if rest <= 0:
            break
    return round(min(max(som, _BIK_MIN), _BIK_MAX), 2)


def rente(hoofdsom: float, vervaldatum: date, betaald: date) -> float:
    """Eenvoudige handelsrente vanaf de dag na de vervaldatum tot en met de betaaldatum."""
    dag = max(vervaldatum + timedelta(days=1), TARIEVEN[0][0])
    som = 0.0
    while dag <= betaald:
        volgende = date(dag.year + (dag.month == 7), 1 if dag.month == 7 else 7, 1)
        eind = min(betaald, volgende - timedelta(days=1))
        som += hoofdsom * tarief_op(dag) / 100 * ((eind - dag).days + 1) / 365
        dag = eind + timedelta(days=1)
    return round(som, 2)


def totaal(hoofdsom: float, vervaldatum: date, betaald: date) -> float:
    """Hoofdsom plus rente plus maximale incassokosten."""
    return round(hoofdsom + rente(hoofdsom, vervaldatum, betaald) + incassokosten(hoofdsom), 2)
