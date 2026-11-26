SUREBET DETECTOR

A Python script that automatically crawls football odds from Coteur.com
and detects arbitrage opportunities (surebets) using Selenium.


HOW IT WORKS

A surebet exists when the sum of the implied probabilities of a match's
three outcomes is below 100%:

    1/odd1 + 1/odd2 + 1/odd3 < 1  ->  arbitrage possible

Example: odds of 2.10 / 3.50 / 4.00
1/2.10 + 1/3.50 + 1/4.00 = 0.985 -> about 1.5% theoretical guaranteed profit.

The script computes the theoretical profit with the formula:
(1/sum - 1) x 100


REQUIREMENTS

- Python 3
- Selenium
- Google Chrome (+ ChromeDriver)


INSTALLATION

    pip install selenium

Then download ChromeDriver matching your Chrome version:
https://chromedriver.chromium.org/
(Or let Selenium handle it automatically via Selenium Manager.)


USAGE

    python main.py

The script opens Coteur.com, browses the match pages one by one,
then displays:

1. Global results: all matches with their odds and the sum of inverses.
2. Detected surebets: matches where the sum is below 1,
   with the theoretical profit in percent.


CONFIGURATION

In the script, you can adjust:

- nombre_de_pages_a_parcourir = 41   (number of pages to crawl)
- time.sleep(3)                      (page load delay between pages)


DETAILS

1. Selenium loads the football odds page.
2. A JavaScript script extracts match rows: teams + 3 odds (Home, Draw, Away).
3. The "Next" button is clicked via JavaScript to avoid overlap errors.
4. The arbitrage formula is applied to each match (missing or non-numeric
   odds are safely skipped).
5. Surebets are listed at the end with their profitability.


DISCLAIMER

This script is provided for educational purposes only.
Odds change rapidly: a displayed arbitrage may disappear before you
place your bets.
Bookmakers restrict the accounts of players who practice arbitrage.
Respect the terms of service of the websites you visit and the gambling
laws in your country.
