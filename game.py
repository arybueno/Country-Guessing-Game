
import random


class Game:

    def __init__(self, countries):
        self.countries = countries.copy()

        self.score = 0
        self.total = len(self.countries)

        # Embaralha os países
        self.countries = self.countries.sample(
            frac=1
        ).reset_index(drop=True)

    def start(self):
        print("\nWelcome to the Country Guessing Game!")
        print("Try to guess the country based on its area.")
        print("Type 'exit' to quit the game.\n")

        for _, country in self.countries.iterrows():

            print(f"Country Area: {country['Area']} km²")
            print(f"Population: {country['Population']}")
            print(f"Capital: {country['Capital']}")

            guess = input("> Your guess: ").strip()

            # Permite sair do jogo
            if guess.casefold() == "exit":
                break

            # Compara sem diferenciar maiúsculas
            if guess.casefold() == country["Name"].casefold():

                print("\nCorrect!\n")
                self.score += 1

            else:
                print(
                    f"\nWrong! The correct answer was "
                    f"{country['Name']}.\n"
                )
                break

        print(
            f"Game over! Your final score is "
            f"{self.score}/{self.total}."
        )
