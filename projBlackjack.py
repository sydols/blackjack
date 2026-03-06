#Name: Sydney Olsen
#Class: CSC 110 - Fall 2023
#Due Date: December 8th, 2023 @ 11:59 PM

#Program Title: Programming Project - Blackjack

#Project Description: This program will play the game of blackjack with the program acting as the dealer and the user as a single player. The dealer and player will each be dealt two cards with the user being prompted to either "hit" or "stand" and the dealer following house rules on whether or not to "hit" or "stand". The player/dealer wins if they have a higher card total than the other without going ovr 21
#--------------------

#General Solution:
#-----------------
#Randomly generate two cards from the deck for the player and dealer, store in a player list and dealer list. Player is given the option to run the "hit" or "stand" functions. Dealer will run "hit" or "stand" based on their current total. Once the player and dealer "stand" the winner is calculated and displayed based on who has the highest score without going over 21.

#Pseudocode:
#-----------
#call createDeck() function and store in deck variable
#Initialzize playerHand and dealerHand
#call dealCard(), add to playerHand
#call dealCard(), add to dealerHand
#call dealCard(), add to playerHand
#While player's total calculateScore(playerHand) is under 21 or player has not selected "stand":
#   give player option to "hit" or "stand"
    #if player selects "hit":
        #call dealCard(), add to playerHand
#       if calculateScore(playerHand) > 21:
#           determineWinner(playerHand, dealerHand)
#call dealCard(), add to dealerHand
#While dealerHand's score (calsulateScore(dealerHand)) is under 17: 
#   call dealCard(), add to dealerHand
#call determineWinner(playerHand,dealerHand)


#Function Design:
#----------------
import random

#Creates a deck of 52 cards from a list of faces and suits with each card in a physical deck  being represented. Returns the deck.
def createDeck():
    faces = ['A','2','3','4','5','6','7','8','9','T','J','Q','K']
    suits = ['D','C','S','H']
    deck = []

    for i in range(len(faces)):
        for j in range(len(suits)):
            deck.append(faces[i] + suits[j])


    return deck
#--------------- End of createDeck() ---------------

#Uses the pop function to "deal" a card from the deck, return the card and the new deck. If all 52 cards in the deck have been used, the function will call createDeck(), notify the player with a print statement and being to deal from the new deck.
def dealCard(deck):
    if deck == []:
        deck = createDeck()
        print("Dealing new deck")
    location = random.randint(0,len(deck)-1)
    card = deck.pop(location)

    return card, deck
#--------------- End of dealCard(deck) ---------------

#Calculates the total score of the cards in a given hand using the assigned values for aces and face cards. If a hand has one or more aces, the aces will be added to the total hand score as their alternate value "1" and the variable numAce will keep track of how many aces are in the given hand of cards. The total hand score and number of aces in the hand are returned. 
def calculateScore(dealtCards):
    score = 0
    numAce = 0
    for x in dealtCards:
        if x[0] == "T" or x[0] == "J" or x[0] == "Q" or x[0] == "K":
            score += 10
        elif x[0] == "A":
            score += 1
            numAce += 1
        else:
            score += int(x[0])
    
    return score, numAce
#--------------- End of calculateScore(dealtCards) ---------------

#Asks the player is they would like to hit or stay. If the player chooses to hit, they are dealt a new card. If the player stays, this function does nothing. Returns the player's hand, the deck, and whether the player chose hit or stay. NOTE FOR GRADER: This function is called "hitStand" and not "hitStay" because my personal experience playing Blackjack with my dad is choosing either hit or stand, not stay. Therefore, this fuction is called hitStand as a nod to those games.
def hitStand(playerHand, deck):
    hitStandChoice = input("Type H to hit or S to stay: ")
    if hitStandChoice == "h":
        newCard, deck = dealCard(deck)
        playerHand.append(newCard)
    return playerHand, deck, hitStandChoice
#--------------- End of hitStand(playerHand, deck) ---------------    

#Determines who has the higher score (using the calculateScore function) without having gone over 21. Prints the results, updates the playerGameScore, and returns playerGameScore. 
def determineWinner(playerHand, dealerHand):
    playerGameScore = 0
    usedAces = 0
    playScore, playScoreAce = calculateScore(playerHand)
    dealScore, dealScoreAce = calculateScore(dealerHand)

    while playScoreAce > 0 and playScore <= dealScore and playScore < 21:
        playScore += 10
        playScoreAce -= 1
        usedAces += 1
    if playScore > 21 and usedAces > 0:
        playScore -= 10
        usedAces -= 1
        playScoreAce += 1
    
    if playScore > dealScore:
        print("\n\nYou beat the dealer, your score for this round is 1\n\n")
        playerGameScore += 1
    elif playScore == dealScore:
        print("\n\nYou tied with the dealer, that is a push and your score for this round is 0\n\n")
    else:
        print("\n\nThe dealer beat your hand, so your score for this round is -1\n\n")
        playerGameScore -= 1
   
    return playerGameScore
#--------------- End of determineWinner(playerHand, dealerHand) ---------------

#Plays as the dealer once the player decides to "stay". Returns the playerGameScore if the result of the game can be determine based off the dealer's actions. NOTE FOR GRADER: See Line 78 for explanation of why this function is called "stand" and not "stay".
def stand(dealerHand, playerHand, playerGameScore, deck, hiddenCard):
    usedAces = 0
    
    #In main() after the player's first card is dealt, this card was dealt to the dealer, then the player's second card was dealt, finally the dealer's visible card was dealt. This card would be face down in a real game, to represent that, this card was held in the variable called "hiddenCard".
    dealerHand.insert(0,hiddenCard)

    dealScore, dealAce = calculateScore(dealerHand)
    print("Dealer hand is: ", " ".join(dealerHand))
    #Checking if the dealer has blackjack at this point in the game.
    if (dealAce == 1 and dealScore == 11):
        print("Dealer has BLACK JACK\n\nThe dealer beat your hand, so your score for this round is -1")
        playerGameScore -= 1
        return playerGameScore
            
    #Determining the best value ("1" or "11") to assign to each of the dealer's aces (if any).
    while dealAce > 0 and dealScore < 17:
        dealScore += 10
        dealAce -= 1
        usedAces += 1
    if dealScore > 21 and usedAces > 0:
            dealScore -= 10
            usedAces -= 1
            dealAce += 1

    print("Dealer hand value is: ", dealScore)

    playScore, playAce = calculateScore(playerHand)
    #At this point, the dealer can beat the player. That scenario is checked for here.
    if dealScore < 21 and dealScore > playScore and dealScore >= 17:
        print("\n\nThe dealer beat your hand, so your score for this round is -1")
        playerGameScore -= 1
        return playerGameScore

    #Each time the dealer draws a card (up to a value of 17), this loop will make sure all (if any) aces are being assigned the optimal value (either "1" or "11").
    while dealScore < 17:
        while dealAce > 0 and dealScore < 17:
            dealScore += 10
            dealAce -= 1
            usedAces += 1
        if dealScore > 21 and usedAces > 0:
            dealScore -= 10
            usedAces -= 1
            dealAce += 1
        if dealScore <= 21 and dealScore > 17:
            print("\n\nDealer hand is: ", " ".join(dealerHand),"\nDealer hand value is: ", dealScore)
            break
        newCard, deck = dealCard(deck)
        dealerHand.append(newCard)
        dealScore, dealAce = calculateScore(dealerHand)
        while dealAce > 0 and dealScore < 17:
            dealScore += 10
            dealAce -= 1
            usedAces += 1
        if dealScore > 21 and usedAces > 0:
            dealScore -= 10
            usedAces -= 1
            dealAce += 1
        print("Dealer taking")
        print("\n\nDealer hand is: ", " ".join(dealerHand),"\nDealer hand value is: ", dealScore)
    #--------- End of while dealScore < 17 ---------

    #Checking for the dealer's hand value going over 21 (busting), if the dealer beat the player, or deferring the calculation of the winner to the determineWinner() function. 
    if dealScore > 21:
        print("Dealer BUSTS\n\nDealer Busted, your score for this round is 1")
        playerGameScore += 1
        return playerGameScore
    elif dealScore <= 21 and dealScore > playScore:
        print("\n\nThe dealer beat your hand, so your score for this round is -1")
        playerGameScore -= 1
        return playerGameScore
    else:
        playerGameScore = determineWinner(playerHand, dealerHand)
    return playerGameScore
#--------------- End of stand(dealerHand, playerHand, playerGameScore, deck, hiddenCard) ---------------

#Handles all the central variables and organizing the above functions.
def main(seedValue):
    #Keeps track of the player's score from each game they play.
    playerGameScore = 0

    #Assigns the random function a seed to pull from
    random.seed(seedValue)

    deck = createDeck()
    playAgain = True
    while playAgain == True:
        #Initializing the player's and dealer's hands.
        playerHand = []
        dealerHand = []
        hitStandChoice = 'h'

        #Dealing the player's 1st card
        newCard, deck = dealCard(deck)
        playerHand.append(newCard)

        #Dealing the dealer's 1st card (facedown) and hiding it
        newCard, deck = dealCard(deck)
        hiddenCard = newCard

        #Dealing the player's 2nd card
        newCard, deck = dealCard(deck)
        playerHand.append(newCard)

        #Dealing the dealer's 2nd card (visible)
        newCard, deck = dealCard(deck)
        dealerHand.append(newCard)

        #This block will continue while the player wants to "hit" or draw a new card.
        while hitStandChoice == 'h':
            usedDealAces = 0
            usedPlayAces = 0
            print("Your hand is: ", " ".join(playerHand))
            print("Dealer is showing: ", " ".join(dealerHand))
            
            playerScore, playerNumAce = calculateScore(playerHand)
            #Checking if the player has blackjack. If so, checking if the dealer has blackjack once the "hidden" card is revealed.
            if (playerNumAce == 1 and playerScore == 11):
                print("You have BLACK JACK!!")
                
                dealerHand.insert(0,hiddenCard)
                dealScore, dealAce = calculateScore(dealerHand)
                print("Dealer hand is: ", " ".join(dealerHand))
                #Calculating the optimal value to assign the aces (if any) in the dealer's hand.
                while dealAce > 0 and dealScore < 17:
                    dealScore += 10
                    dealAce -= 1
                if dealScore > 21 and usedDealAces > 0:
                    dealScore -= 10
                    usedDealAces -= 1
                    dealAce += 1

                #Checking if the dealer has blackjack while the player has blackjack
                if (dealAce == 1 and dealScore == 11) or (dealScore == 21):
                    print("Dealer has BLACK JACK\n\nYou tied with the dealer, that is a push and your score for this round is 0")
                    playerGameScore += 0
                    hitStandChoice = "w"
                else:
                    print("Dealer does not have BLACK JACK")
                    print("\n\nBLACK JACK yields a score of 2")
                    playerGameScore += 2
                    hitStandChoice = "w"
            #--------- End of if (playerNumAce == 1 and playerScore == 11) ---------
            
            else:
                #Determines if the player has busted
                if playerScore > 21:
                    print("Your current hand value is:  ", playerScore)
                    print("You have busted - too bad\n\nYou busted, your score for this round is -1")
                    playerGameScore -= 1
                    hitStandChoice = "l"
                    break
                
                #If player has ace(s) in their hand, they will be declared here...
                if playerNumAce > 0:
                    print("You have", playerNumAce, "ace(s) in your hand. ", end="")
                print("Your current hand value is:  ", end = "")
                print(playerScore, end="")
                
                #Each possible hand value with aces value will be printed here
                tempPlayerScore = playerScore
                for x in range(playerNumAce):
                    print( " or",tempPlayerScore+10, end="")
                    tempPlayerScore += 10
                print("\n\n")

                playerHand, deck, hitStandChoice = hitStand(playerHand,deck)
            #--------- End of if else (playerScore != 21) ---------
        #--------- End of while hitStandChoice == 'h' ---------

        if hitStandChoice == "s":
            playerGameScore = stand(dealerHand, playerHand, playerGameScore, deck, hiddenCard)

        print("Your total score is: ", playerGameScore, "\n\n")

        #Asks the player if they want to play again. If they do, it will trigger the while loop in main() to run again. If they do not, it will print the good-bye message.
        playAgainAsk = input("Play again?  Y or N: ")
        if playAgainAsk == "Y" or playAgainAsk == "y":
            playAgain = True
            print("\n\n")
        else:
            print("Thanks for playing, good-bye...")
            playAgain = False
    #--------------- End of while playAgain == True ---------------
#--------------- End of main(seedValue) ---------------

main(17)