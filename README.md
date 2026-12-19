16% of people in the EU, about one in six, lived on less than 60% of their country's median income in 2025, the EU's standard measure of being at risk of poverty. The share has barely moved since 2013, when it was 17%. It ranges from 10% in Czechia to 23% in Lithuania (provisional). This dataset gives at-risk-of-poverty rates for everyone, men, women, children and people aged 65 and over, for EU, EFTA and candidate countries and the UK (to 2018), each year since 1995 where Eurostat has figures.

## What stands out

- **Old age poverty is highest in the Baltics and Croatia**: 42% of people aged 65 and over in Latvia, 39% in Croatia and Lithuania and 34% in Estonia were at risk of poverty in 2025, against 16% across the EU.
- **Children are most at risk in Spain and Bulgaria** among EU countries: 28% and 27%, against 20% across the EU.
- **Romania and Poland have cut their rates the most since 2015**: Romania's from 25% to 18% and Poland's from 18% to 13%. France's rose the most, from 14% to 16%, across breaks in its series in 2020 and 2022.

## Data

- `data/eu-poverty-rate.csv`: one row per country (or EU and euro-area total) and survey year: the share of people below 60% of their country's median income, for everyone, men, women, children under 18 and people aged 65 and over, with Eurostat's flags for breaks in series, estimates and provisional figures.

The rate is relative: each country's line is 60% of its own median income, after taxes and social benefits and adjusted for household size, so a person counted as at risk in one country may be better off than someone above the line in another. Survey years refer mostly to the previous year's income. The EU-SILC survey started in 2003 to 2005 (earlier years come from the older ECHP survey or national surveys), and the EU-27 total starts in 2013.

## Source and licence

Eurostat, [At-risk-of-poverty rate by poverty threshold, age and sex - EU-SILC and ECHP surveys](https://ec.europa.eu/eurostat/databrowser/view/ilc_li02/default/table) (ilc_li02), threshold 60% of median equivalised income, data updated 8 December 2026. Eurostat data are licensed under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). Source: Eurostat.

## Upkeep

Updated annually. Eurostat adds each survey year as countries report it; a GitHub Actions job checks monthly, rebuilds the file from Eurostat's API with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file) and commits to the main branch if it passes. The figures quoted above are for 2025.
