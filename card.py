import random  #used for random shuffling of the deck
import json #used for saving and loading game data in json format
import os #used for handling file operations like checking for saved files and deleting saved files

#defines the Card class
class Card:
    #defines rank values for each card 
    rank_values = {
        "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
        "Jack": 11, "Queen": 12, "King": 13, "Ace": 14, "Joker": 15
    } #higher value card means it's stronger in the game

    #constructor (__init__) initialises the card object with 2 attributes (suits and rank)
    def __init__(self, suit, rank):
        self.suit = suit        #assigns a value to the suit attribute
        self.rank = rank        #assigns a value to the rank attribute
        self.value = Card.rank_values[rank]  #assigns card value based on the rank attribute

    #this method defnes how Joker should be shown
    def __str__(self):
        if self.rank == "Joker": #checks if the card is Joker
            return "Joker"  #if it is Joker, it should return the string 'Joker'
        else:
            return f"{self.rank} of {self.suit}"  #other cards are outputted to show rank and suit e.g. Ace of Spades. f string is used as you can insert expressions within strings

    #card is converted to dictionary format for saving to json
    def to_dict(self):
        return {'suit': self.suit, 'rank': self.rank} #this makes it so that it can be used for storing and saving

    #this creates a card object from the dictionary and returns a new card object with the attributes. it makes it easier to serialise (save) and deserialise (load)
    @staticmethod #it means you can call it directly on the class without creating an instance (self) of class
    def from_dict(card_data):
        return Card(card_data['suit'], card_data['rank'])

#defines the Deck class
class Deck:
    def __init__(self):
        #this initialises the deck with 4 suits and 13 ranks per suit, plus two Jokers
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
        #this creates cards for each suit and rank and then adds 2 Jokers
        self.cards = [Card(suit, rank) for suit in suits for rank in ranks]
        self.cards.append(Card("Joker", "Joker")) #adds Joker to deck
        self.cards.append(Card("Joker", "Joker")) #adds Joker to deck
        #this function shuffles the deck to randomise the order so that the cards aren't drawn in order
        random.shuffle(self.cards)

    #this method is used to draw a card from the deck
    def draw_card(self):
        #checks if the deck isn't empty
        if self.cards:
        #if the deck isn't empty remove card from deck as it is drawn
            return self.cards.pop()
        else:
        #if the deck is empty return none as there are no cards to draw
            return None


#defines the Player class
class Player:
    def __init__(self, name):
        self.name = name        #variable player's name
        self.hand = []          #variable for the list of cards in the player's hand
        self.score = 0          #variable ofr player's score

    #this method adds cards to the player's hand
    def add_cards(self, cards):
        self.hand.extend(cards) #'extend' adds each card from 'cards' list to 'self.hand' which is the player's current hand

    #this method draws a card from the player's hand
    def draw_card(self):
        if self.hand:  #checks if player's hand isn't empty
            return self.hand.pop(0)  #removes and return the first card from the hand
        else:
            return None  #returns None if the hand's empty


    #this method draws multiple cards. this is used when there's a tie and the players have to draw multiple cards
    def draw_multiple(self, num_cards):
        return [self.hand.pop(0) for _ in range(min(num_cards, len(self.hand)))]

    #player's data is converted to dictionary format for saving to json
    def to_dict(self):
        return { #this makes it so that it can be used for storing and saving
            'name': self.name,
            'hand': [card.to_dict() for card in self.hand],
            'score': self.score
        } 

    
    @staticmethod #it means you can call it directly on the class without creating an instance (self) of class
    def from_dict(player_data):
        player = Player(player_data['name']) #this creates a player object using 'name' from 'player_data'
        player.hand = [Card.from_dict(card_data) for card_data in player_data['hand']] #this converts card data in 'hand' to Card object and assigns it to the player's hand
        player.score = player_data['score'] #this sets the player's score using 'score' from payer_data
        return player #this completes the method and returns a fully created player object

#defines the Game class
class Game:
    def __init__(self):
        self.player1 = None   #attribute holds player object for first player. player 1 is assigned later
        self.player2 = None   #attribute holds player object for second player. player 2 is assigned later
        self.deck = Deck()    #initialises a new deck of cards
        self.round_limit = 0  #this attribute sets limit on number of rounds in the game. this helps prevent the game from running forever in case there's no winner. it's initialised as 0 but can be changed when the game starts

    #this method starts a new game
    def start_game(self):
        #this makes the user input names for player 1 and player 2
        player1_name = input("Enter Player 1's name: ") #asks user to input player 1 name
        player2_name = input("Enter Player 2's name: ") #asks user to input player 2 name
        self.player1 = Player(player1_name)  #this creates player 1 object
        self.player2 = Player(player2_name)  #this creates player 2 object

        #this gives 27 cards to each player 
        self.player1.hand = [self.deck.draw_card() for _ in range(27)] #gives 27 cards to player 1 hand
        self.player2.hand = [self.deck.draw_card() for _ in range(27)] #gives 27cards to player 2 hand

        #this asks the user to input how many rounds they would like to play
        self.round_limit = int(input("Enter the number of rounds you'd like to play: "))
        self.play_rounds()  #this starts the first round

    #this method plays the rounds of the game
    def play_rounds(self):
        round_number = 0  #initialises round number
        #this loop makes it so that the program plays the rounds until the round limit is reached or until one player runs out of cards
        while round_number < self.round_limit and self.player1.hand and self.player2.hand:
            round_number += 1  #this increments the round number to track current round
            input("\nPress Enter to draw cards for the next round...")  #this makes program wait for user to press enter to carry onto the enxt round

            #this draws a card for each player
            card1 = self.player1.draw_card()
            card2 = self.player2.draw_card()

            #this prints the cards drawn by both players so the suer knows who drew which card
            print(f"{self.player1.name} draws: {card1}")
            print(f"{self.player2.name} draws: {card2}")

            #this checks if either player drew an Ace (special card)
            if card1.rank == "Ace":
                print(f"{self.player1.name} drew an Ace. They win 5 cards and 5 points")
                self.player1.score += 5
                self.player1.add_cards([card1] + self.player2.draw_multiple(5))  #this makes it so that player 1 wins 5 cards
            elif card2.rank == "Ace":
                print(f"{self.player2.name} drew an Ace. They win 5 cards and 5 points")
                self.player2.score += 5
                self.player2.add_cards([card2] + self.player1.draw_multiple(5))  #this makes it so that player 2 wins 5 cards
            elif card1.value > card2.value:  #if the card value of card 1 is greater than card value of card 2
                print(f"{self.player1.name} wins the round")
                self.player1.add_cards([card1, card2])  #adds cards to player 1 if they win the round
                self.player1.score += 1 #adds a point to playe 1 score
            elif card1.value < card2.value: #if the card value of card 2 is greater than card value of card 1
                print(f"{self.player2.name} wins the round") 
                self.player2.add_cards([card1, card2])  #adds cards to player 2 if they win the round
                self.player2.score += 1 #adds a point to player 2 score
            else:
                print("It's a tie. 4 cards are drawn by each player with the 4th card being shown")  #if it's a tie it let's the user know
                self.handle_tie(card1, card2) #calls handle_tie to sort out the tie break

            #this prints the scores and remaining cards for each player
            print(f"Scores: {self.player1.name}: {self.player1.score} - {self.player2.name}: {self.player2.score}")
            print(f"Card count: {len(self.player1.hand)} - {len(self.player2.hand)}") #len gets count of card in each player's hand

        #this if statement determines the winner based on the remaining cards
        if len(self.player1.hand) == 0:
            print(f"{self.player2.name} wins the game!")
        else:
            print(f"{self.player1.name} wins the game!")

    # this method handles tie scenario
    def handle_tie(self, card1, card2):
        #this collects the tie cards for both players
        player1_pile = [card1] + self.player1.draw_multiple(3) #draws the first card and 3 other cards from player 1's hand
        player2_pile = [card2] + self.player2.draw_multiple(3) #draws the first card and 3 other cards from player 2's hand

        #this draws a tiebreaker card for each player
        player1_tiebreaker_card = self.player1.draw_card() #draws 1 card for tiebreaker
        player2_tiebreaker_card = self.player2.draw_card() #draws 1 card for tiebreaker

        #this checks if both players have a tiebreaker card that can be drawn
        if player1_tiebreaker_card and player2_tiebreaker_card:
            player1_pile.append(player1_tiebreaker_card) #adds tiebreaker card to the rest of the cards being used in tiebreaker round
            player2_pile.append(player2_tiebreaker_card)

            #this prints out the tiebreaker cards
            print(f"{self.player1.name} draws: {player1_tiebreaker_card} as the tiebreaker")
            print(f"{self.player2.name} draws: {player2_tiebreaker_card} as the tiebreaker")

            #compares player 1 and player 2 tiebreaker cards to determine winner
            if player1_tiebreaker_card.value > player2_tiebreaker_card.value: #if player 1 tie breaker card is greater than player 2 tie breaker card
                print(f"{self.player1.name} wins the tie and takes all the cards")
                self.player1.add_cards(player1_pile + player2_pile)  #player 1 wins all the cards
            elif player1_tiebreaker_card.value < player2_tiebreaker_card.value: #if player 2 tie breaker card is greater than player 1 tie breaker card
                print(f"{self.player2.name} wins the tie and takes all the cards")
                self.player2.add_cards(player1_pile + player2_pile)  #player 2 wins all the cards
            else:
                print("Another tie in the tie-breaker. Both players lose these cards")  #if the tiebreaker is a tie

    #this method is used to save the game
    def save_game(self):
        game_data = {
            'player1': self.player1.to_dict(),
            'player2': self.player2.to_dict(),
            'round_limit': self.round_limit
        }
        #this saves the game data to a JSON file
        with open("saved_game.json", "w") as file:
            json.dump(game_data, file)
        print("Game saved")

    #this method is used to load the saved game
    def load_game(self):
        try:
            with open("saved_game.json", "r") as file:
                game_data = json.load(file)
                self.player1 = Player.from_dict(game_data['player1'])
                self.player2 = Player.from_dict(game_data['player2'])
                self.round_limit = game_data['round_limit']
            print("Game loaded successfully")
            
            #this asks user how many roudns they want to play after they loaded the game in case they'd like to carry on the game
            self.round_limit = int(input("Enter the number of rounds you'd like to play: "))
            
            self.play_rounds()
        except FileNotFoundError: #if there's no file save
            print("No saved game found.")
        except json.JSONDecodeError:
            print("Error loading game. Save file may be corrupted.")  #if save file is corrupted, let the user know

    #this method is used to delete the save file
    def delete_save(self):
        if os.path.exists("saved_game.json"):  #this checks if the save file exists
            os.remove("saved_game.json")  #this deletes the save file
            print("Save file deleted successfully.")
        else:
            print("No save file found to delete.")  #prints this if no save file exists

#this Function prints game rules
def rules():
    rules_text = """
    <<< Rules of War Card Game >>>
    1. Each player draws a card at the same time
    2. The player with the greater value card wins the round and takes both cards
    3. When there's a draw, each player draws 3 cards and a 4th card is revealed
    4. The player with the greater value 4th card wins the round and takes all the cards
    5. The game continues until 1 player has all the cards or one player has 0 cards left or the rounds end
    """
    print(rules_text)

#this function prints the main menu
def menu():
    print("\n<<< War Card Game Menu >>>")
    print("Option 1. Start New Game")
    print("Option 2. Save Options")
    print("Option 3. Rules")
    print("Option 4. Exit")

#this fnction prints the save options menu
def save_options_menu():
    print("\n<<< Save Options Menu >>>")
    print("Option 1. Save Game")
    print("Option 2. Load Game")
    print("Option 3. Delete Save")
    print("Option 4. Back to Main Menu")

#this is the main function that runs the game loop
def main_function():
    game = Game()  #this creates a new Game object
    while True:  #this keeps running the game loop until the user chooses to exit the game
        menu()  #this displays the main menu
        option = input("Enter your option (1-4): ")  #this asks for the user's option
        
        #this handles each menu option
        if option == '1':
            game.start_game()  #if option 1 is selected it starts a new game
        elif option == '2':
            while True:  #this is the loop used to display the save options
                save_options_menu()
                save_option = input("Enter your option (1-4): ")
                
                #this handles each save option
                if save_option == '1':
                    game.save_game()  #if option 1 is selected it saves the game
                elif save_option == '2':
                    game.load_game()  #if option 2 is selected it loads saved game
                elif save_option == '3':
                    game.delete_save()  #if option 3 is selected it deletes the save file
                elif save_option == '4':
                    break  #goes back to the main menu
                else:
                    print("Invalid option. Please enter a number from 1 to 4.") #if anything else is inputted it tells user to input a number between 1-4 again
        elif option == '3':
            rules()  #if option 3 is selected it displays the game rules
        elif option == '4':
            print("You have now exited the game.")  #if option 4 is selected it exits the game
            break
        else:
            print("Invalid option. Please enter a number from 1 to 4.")  #if anything else is inputted it tells user to input a number between 1-4 again

#this runs the main function to start game
if __name__ == "__main__":
    main_function()

# references:
#https://www.w3schools.com/python/python_classes.asp - used for classes
#https://www.youtube.com/watch?v=FDdwS09EHlY&ab_channel=JamesKimbell - watched this video to get an idea of what the program should look like and how the game should work
#week 4, lecture 2 was used for try-except, if statements and while loops
#week 4, lecture 3 was used for functions
#https://www.w3schools.com/python/gloss_python_self.asp - used for self instance
#https://www.geeksforgeeks.org/self-in-python-class/ - used for self instance
