from logic import *

continue_play = True

while continue_play:
    deck = Deck()

    player = Player(deck, False)
    dealer = Player(deck, True)

    game_brain = Compute(player, dealer)
    Display().table(player, dealer)

    if game_brain.is_blackjack(player) and game_brain.is_blackjack(dealer):
        print('Tie both players got a BlackJack')
    elif game_brain.is_blackjack(player):        
        print('BlackJack. You win!! 🎉🎉')
    elif game_brain.is_blackjack(dealer):
        dealer.hidden = False
        Display().table(player, dealer)
        print('Dealer got a BlackJack. You Lose😣') 

    game_brain.player_turn()
    Display().table(player, dealer)

    if player.hand_value > 21:
        print(game_brain.determine_winner())
        continue_play = game_brain.play()
        continue
    
    dealer.hidden = False
    game_brain.dealer_turn()
    Display().table(player, dealer)
    
    print(game_brain.determine_winner())
    continue_play = game_brain.play()



    