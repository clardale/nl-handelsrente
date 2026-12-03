# nl-handelsrente

Wat kost een te late factuur? Wettelijke handelsrente (BW 6:119a) en buitengerechtelijke
incassokosten (BIK) in Python, zonder afhankelijkheden.

```python
from datetime import date
from nl_handelsrente import rente, incassokosten, totaal

rente(5000, date(2026, 6, 3), date(2026, 12, 3))      # 259.79
incassokosten(5000)                                    # 625.0
totaal(5000, date(2026, 6, 3), date(2026, 12, 3))      # 5884.79
```

Installeren: `pip install git+https://github.com/clardale/nl-handelsrente`

- Percentages per half jaar (1 januari en 1 juli), 2024 tot en met 2e helft 2026. Mist een
  halfjaar, voeg het toe aan `TARIEVEN`.
- Eenvoudige rente per dag over de hoofdsom, vanaf de dag na de vervaldatum.
- Incassokosten: staffel 15% / 10% / 5% / 1% / 0,5%, minimaal € 40 en maximaal € 6.775, exclusief btw.
- Indicatief, geen juridisch advies.

Liever zonder code? Dezelfde berekening staat als rekenhulp op
[zzp.clardale.com/wettelijke-rente](https://zzp.clardale.com/wettelijke-rente) en als stukje om
in je eigen site te zetten op [zzp.clardale.com/widgets](https://zzp.clardale.com/widgets).

Licentie: MIT.
