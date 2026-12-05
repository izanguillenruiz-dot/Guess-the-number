import random
class GameSession:
    def __init__(self):
        self.secret_number=None
        self.attempts=0
        self.best_score=None

    def start(self):
        self.secret_number=random.randint(0,500)
        self.attempts=0

    def guess(self,guess_number):
        if guess_number < 0 or guess_number > 500:
            return("ERROR Invalid input")
        if self.secret_number > guess_number:
            self.attempts+=1
            return("TOO_LOW")
        elif self.secret_number < guess_number:
            self.attempts+=1
            return("TOO_HIGH")
        else:
            self.attempts+=1
            if self.best_score == None or self.best_score > self.attempts:
                self.best_score=self.attempts
            return(f"CORRECT {self.attempts} {self.best_score}")

if __name__ == "__main__":
    game=GameSession()
    game.start()
    while True:
        number=input("Enter a number: ")
        result = game.guess(int(number))
        print(result)

        if result.startswith("CORRECT"):
            print("¡Nueva ronda!")
            print("New round")
            game.start()
        