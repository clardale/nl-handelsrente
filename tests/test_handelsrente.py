from datetime import date

from nl_handelsrente import incassokosten, rente, tarief_op, totaal


def test_tarief_wisselt_per_halfjaar():
    assert tarief_op(date(2026, 6, 30)) == 10.15
    assert tarief_op(date(2026, 7, 1)) == 10.4


def test_incassokosten_staffel():
    assert incassokosten(100) == 40.0
    assert incassokosten(2500) == 375.0
    assert incassokosten(5000) == 625.0
    assert incassokosten(10000) == 875.0


def test_rente_over_halfjaargrens():
    # 5000 euro, vervallen 3 juni 2026, betaald 3 dec 2026: 183 dagen
    assert rente(5000, date(2026, 6, 3), date(2026, 12, 3)) == 259.79


def test_geen_rente_op_de_vervaldag():
    assert rente(1000, date(2026, 3, 1), date(2026, 3, 1)) == 0.0


def test_totaal():
    assert totaal(5000, date(2026, 6, 3), date(2026, 12, 3)) == 5884.79
