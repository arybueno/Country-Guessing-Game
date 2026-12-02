
import requests
import pandas as pd
from bs4 import BeautifulSoup


class CountryScraper:

    URL = "https://www.scrapethissite.com/pages/simple/"

    def scrape(self):
        response = requests.get(
            self.URL,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=30
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        countries = []

        country_cards = soup.select("div.country")

        for country in country_cards:
            name = country.select_one(
                ".country-name"
            ).get_text(strip=True)

            capital = country.select_one(
                ".country-capital"
            ).get_text(strip=True)

            population = country.select_one(
                ".country-population"
            ).get_text(strip=True)

            area = country.select_one(
                ".country-area"
            ).get_text(strip=True)

            countries.append({
                "Name": name,
                "Capital": capital,
                "Population": int(population),
                "Area": float(area)
            })

        if not countries:
            raise ValueError(
                "Nenhum país foi encontrado na página."
            )

        return pd.DataFrame(countries)

    def save(self, countries, filename="countries.csv"):
        countries.to_csv(
            filename,
            index=False,
            encoding="utf-8"
        )

        print("Countries saved successfully!")

    def load(self, filename="countries.csv"):
        return pd.read_csv(
            filename,
            encoding="utf-8"
        )
