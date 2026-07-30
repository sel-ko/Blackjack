import art, subprocess
import random, component as cp

class Deck:
    def __int__(self):
        self.__deck: list[tuple] = self.__create__deck()
        self.__shuffle()

    @property
    def deal_card(self) -> tuple:
        return self.__deck.pop()

    def __create__deck(self) -> list[tuple]:
        return [(rank, suit) for rank in cp.ranks for suit in cp.suits]
    
    def __shuffle(self) -> None:
        random.shuffle(self.__deck)


class Player:
    def __iint__(self, deck: Deck, hidden=False):
        self.deck = deck
        self.__hand = [self.deck.deal_card, self.deck.deal_card]
        self._hidden = hidden 
        
    @property
    def hit(self):
        return self.__hand.append(self.deck.deal_card)

    @property    
    def hidden(self):
        return self._hidden

    @hidden.setter
    def hidden(self, value):
        self._hidden = value

    @property
    def hand(self) -> list[tuple]:
        return self.__hand

    @property
    def hand_value(self):
        total = 0
        aces = False

        for rank, _ in self.__hand:
            total += cp.card_values[rank]
            if rank == 'A':
                aces = True

        while total > 21 and aces:
            total -= 10
            aces = False
        return total


class Compute:
    def __init__(self, player: Player, dealer: Player):
        self.player = player
        self.dealer = dealer

    @property
    def determine_winner(self):
        if self.player.hand_value == self.dealer.hand_value:
            return 'Tie'
        elif self.player.hand_value > 21:
            return 'Busted. Dealer wins!'
        elif self.dealer.hand_value > 21 or self.player.hand_value > self.dealer.hand_value:
            return 'You win'
        else:
            return 'Dealer wins'

    def is_blackjack(self, player: Player):
        return len(player.hand) == 2 and player.hand_value == 21

    def player_turn(self):
        while self.player.hand_value < 21:
            Display().table(self.player, self.dealer)
            choice = input('Hit or Stand? ').lower()
            if choice in ['hit', 'h']:
                self.player.hit
                continue
            elif choice in ['stand', 's']:
                return
            else:
                print('Invalid input.')

    def dealer_turn(self):
        while self.dealer.hand_value < 17:
            self.dealer.hit


class Display:
        def clear_screen(self):
            subprocess.run(['clear'])    

        def card_art(self, player: Player):
            art_list = [art.card_display(card, player.hidden) for card in player.hand]
            output = [('  '.join(row)).center(cp.table_length, ' ') for row in zip(*art_list)]
            return '\n'.join(output)

        def table(self, player: Player, dealer: Player):
            self.clear_screen()
            output = [
                f'+{"=" * cp.table_length}+',
                self.card_art(dealer),
                f'Dealer: {f'{cp.card_values[dealer.hand[1][0]]}+' if dealer.hidden else dealer.hand_value}',
                f'Player: {player.hand_value}'.center(cp.table_length, ' '),
                self.card_art(player),
                f'+{"=" * cp.table_length}+'
            ]
            return '\n'.join(output)    
