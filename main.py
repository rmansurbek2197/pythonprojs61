import random

class Game:
    def __init__(self):
        self.player_health = 100
        self.player_score = 0
        self.level = 1

    def start_game(self):
        print("Welcome to the game!")
        while True:
            self.game_loop()

    def game_loop(self):
        print(f"Level: {self.level}")
        print(f"Health: {self.player_health}")
        print(f"Score: {self.player_score}")
        action = input("What do you want to do? (fight, run, heal) ")
        if action == "fight":
            self.fight()
        elif action == "run":
            self.run()
        elif action == "heal":
            self.heal()
        else:
            print("Invalid action!")

    def fight(self):
        enemy_health = random.randint(20, 50)
        while enemy_health > 0:
            print(f"Enemy health: {enemy_health}")
            action = input("What do you want to do? (attack, run) ")
            if action == "attack":
                damage = random.randint(10, 20)
                enemy_health -= damage
                print(f"You dealt {damage} damage to the enemy!")
            elif action == "run":
                self.run()
                break
            else:
                print("Invalid action!")
        if enemy_health <= 0:
            self.player_score += 10
            self.level += 1
            print("You won the fight!")
            self.player_health += 10

    def run(self):
        print("You ran away!")
        self.player_health -= 10
        self.level += 1

    def heal(self):
        print("You healed yourself!")
        self.player_health += 20

game = Game()
game.start_game()