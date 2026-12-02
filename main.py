
from pathlib import Path

from scraper import CountryScraper
from game import Game


def main():

    scraper = CountryScraper()

    filename = "countries.csv"

    # Verifica se o CSV já existe
    if Path(filename).exists():

        print("Loading countries from CSV...")

        countries = scraper.load(filename)

    else:

        print("Scraping countries from website...")

        countries = scraper.scrape()

        scraper.save(countries, filename)

    # Inicia o jogo
    game = Game(countries)

    game.start()


if __name__ == "__main__":
    main()
