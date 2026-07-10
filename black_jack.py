import random
values = {'Two':2, 'Three':3, 'Four':4, 'Five':5, 'Six':6, 'Seven':7, 'Eight':8, 
            'Nine':9, 'Ten':10, 'Jack':10, 'Queen':10, 'King':10, 'Ace':11}
suits = ('Hearts', 'Diamonds', 'Spades', 'Clubs')
ranks = ('Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King', 'Ace')
class Card():
    def __init__(self,suit,rank):
        self.suit = suit
        self.rank = rank
        self.value = values[rank.capitalize()]
    
    def __str__(self):
        return f'{self.rank} of {self.suit}'
  
class Deck():
    def __init__(self):
        self.deck = []

        for suit in suits:
            for rank in ranks:
                self.deck.append(Card(suit,rank))
    def __str__(self):
        return [str(i) for i in self.deck]

    def shuffle(self):
        random.shuffle(self.deck)

    def deal(self):
        return self.deck.pop(0)

class Player(Deck):
    def __init__(self,name,ships):
        self.name = name
        self.cards = []
        self.ships = ships

    def show(self):
        st = [str(i) for i in self.cards]
        return f'Player: {' | '.join(st)}'
    
    def count(self):
        total = sum(values[card.rank] for card in self.cards)
        aces = sum(1 for card in self.cards if card.rank == 'Ace')

        while total > 21 and aces > 0:
            total -= 10
            aces -= 1

        return total

    
    def __len__(self):
        return len(self.cards)

    def hit(self):
        ca = new_deck.deal()
        self.cards.append(ca)

    def double_down(self, deck, bet):
        bet *= 2
        self.cards.append(deck.deal())
        return bet 
   
class Dealer(Player):
    def __init__(self):
        self.cards = []

    def show1(self):
        ob1 = self.cards[0]
        return f'Dealer: {str(ob1)} | [Hidden]'
    
    def show2(self):
        na = []
        for i in self.cards:
            na.append(str(i))

        return f'Dealer: {' | '.join(na)}'

    def count(self):
        total = sum(values[card.rank] for card in self.cards)
        aces = sum(1 for card in self.cards if card.rank == 'Ace')

        while total > 21 and aces > 0:
            total -= 10
            aces -= 1

        return total


    def hit(self):
        ca = new_deck.deal()
        self.cards.append(ca)

class split_func(Deck):
    def __init__(self,name,listt):
        self.name = name
        self.cards = listt

    def show(self):
        st = [str(i) for i in self.cards]
        return f'Player: {' | '.join(st)}'

    def hit(self):
        ca = new_deck.deal()
        self.cards.append(ca)
        #show the card
    
    def double_down(self, deck, bet):
        bet *= 2
        self.cards.append(deck.deal())
        return bet

    def count(self):
        total = sum(values[card.rank] for card in self.cards)
        aces = sum(1 for card in self.cards if card.rank == 'Ace')

        while total > 21 and aces > 0:
            total -= 10
            aces -= 1

        return total

print('-'*33)  
m = int(input('How many chips do you have: '))
na = input("Enter your unsername: ").strip()

pl = Player(na,m)
dl = Dealer()

play_game = True
First_time = True
while play_game:
    #Start with new shuffled deck
    new_deck = Deck()
    new_deck.shuffle()

    #Check chips 
    if pl.ships <= 0:
        print('Out of chips :(')
        break

    #ask to continue
    if not First_time :
        more = input(f'Would you like to continue you have {pl.ships} chips: ').lower()
        if more == 'no':
            play_game = False
            break
        elif more == 'yes':
            pass
        else:
            while more not in ['yes','no']:
                more = input(f'Would you like to continue you have {pl.ships} chips: ').lower()

    First_time = False

    #make a bid
    while True:
        try:
            bet = [float(input('Put in your bet: '))]
            print('-'*33)
        except:
            print('invaled bet')
        else:
            if bet[0] <= pl.ships:
                #minus the bet out first time
                pl.ships -= bet[0]
                print('Round start')
                break

    #reset cards in hand
    pl.cards = []
    dl.cards = []

    #get two cards each dealer show only onehi
    for _ in range(2):
        pl.cards.append(new_deck.deal())
        dl.cards.append(new_deck.deal())

    #if dealers first card is Ace take insurance
    if dl.cards[0].rank == 'Ace':
        #slow the cards
        print(dl.show1())
        print(pl.show())
        q = input('Dealer is showing an Ace. Take insurance? (yes/no): ').strip().lower()
        if q == 'yes':
            #make second bet
            while True:
                try:
                    sidebet = int(input('Put in your sidebet: '))
                except:
                    print('Invalid sidebet')
                else:
                    if sidebet <= pl.ships:
                        bet.append(sidebet)
                        pl.ships -= bet[1]
                        break
                
            #check if dealer second card = 10
            if dl.cards[0].rank == "Ace" and dl.cards[1].value == 10 and (pl.count() == 21 and len(pl.cards) == 2):
                #tie
                print('Insurance tied')
                pl.ships += bet[1]
            elif dl.cards[1].value == 10:
                #you win sidebid
                print('Insurance won')
                pl.ships += bet[1]*2 
            else:
                print('Insurance lost')
            ###
            print(f'You have {pl.ships} ships remaining')

    # let bet be normal (we still need to think of the bet[0] normally)
    bet = bet[0]

    #Split when two of your cards have same value
    #Will have to make special case when running at the end
    Bo_split = False
    if str(pl.cards[0]) == str(pl.cards[1]) and (pl.ships-bet) >= 0:
        while True:
            q = input('Would you like to take split?: ').strip().lower()
            if q == 'no':
                pass
                break
            elif q == 'yes':
                Bo_split = True
                #second bet must be placed with same price(Take out one more time)
                pl.ships -= bet
                #make into two sets
                set1 = [pl.cards[0],new_deck.deal()]
                set2 = [pl.cards[1],new_deck.deal()]
                break
            else:
                continue
            
    #Make sure about busts
    normal_bust = False
    set1_bust = False
    set2_bust = False

    #if player has 21 they win 1.5x
    if pl.count() == 21 and len(pl.cards) == 2:
        pl.ships += bet + bet*1.5
        print(f'You won')

    #Everything before is set now we will choose to hit stay or double down
    if Bo_split == False:
        go = True
        print('='*50)
        print(dl.show1())
        print(pl.show())

        while go == True:  
            ans = input('Enter move (stay/hit/double down): ').strip().lower()
            if ans == 'hit':
                pl.hit()
                print(pl.show())
            elif ans == 'double down':
                pl.ships -= bet
                bet = pl.double_down(new_deck,bet)
                go = False
                player_total = pl.count()
                if player_total > 21:
                    normal_bust = True
                    continue
                break
            elif ans == 'stay':
                go = False
                break
        
            #if over 21 Bust
            if pl.count() > 21:
                print(f'Your total is {pl.count()} Bust!')
                normal_bust = True
                break

    else:
        #put the two sets in split_func
        s1 = split_func('set1',set1)
        s2 = split_func('set2',set2)
        #run each set at a time
        for s in [s1,s2]:
            print('-'*50)
            print(dl.show1())
            print(f'Runing {s.name}!')
            go = True
            while go == True:
                print(s.show())
                ans = input('Enter move (stay/hit/double down): ').strip().lower()
                if ans == 'hit':
                    s.hit()
                elif ans == 'double down':
                    pl.ships -= bet
                    bet = s.double_down(new_deck,bet)
                    go = False  
                    player_total = s.count()
                    if player_total > 21:
                        print(f'{s.name} busted with {player_total}')
                        if s.name == 'set1':
                            set1_bust = True
                        elif s.name == 'set2':
                            set2_bust = True
                        break    
                    
                elif ans == 'stay':
                    go = False
                    break
                
                #if over 21 Bust
                if s.count() > 21:
                    print(f'{s.name} total is {s.count()} Bust!')
                    if s.name == 'set1':
                        set1_bust = True
                    elif s.name == 'set2':
                        set2_bust = True
                    break
    print('='*50)

    #Find out the total score of the player and dealer and so what case it falls in
    if Bo_split == False and normal_bust == False:
        #Show all flipped cards
        print(dl.show2())
        print(pl.show())

        # Dealer hits until 17 or more
        dl_hit = False
        while dl.count() <= 16:
            dl_hit = True
            print('Dealer hit...')
            dl.hit()

        if dl_hit == True:
            print(dl.show2())
    
        #Last Player/Dealer score
        player_total = pl.count()
        dealer_total = dl.count()
        
        #Check for dealer bust
        if dealer_total > 21:
            #Times two because get inicial bet back too
            pl.ships += 2*bet
            print(f'Dealer Busted with {dealer_total}')
            print(f'{pl.name.capitalize()} wins the round')

        else:
            #If dealer didn't bust
            if player_total > 21:
                print('Bust!')
            elif player_total > dealer_total:
                pl.ships += 2*bet
                print(f'{pl.name} wins')
            elif player_total == dealer_total:
                pl.ships += bet
                print('Push')
            else:
                print(f'{pl.name} loses')
    else:
        print(pl.show())
        print(f'{pl.name} busted with {pl.count()}')


    if  Bo_split == True:
        #Find score of set1 and set2 then add chips(from data)
        # Dealer hits until 17 or more
        
        #Last Player/Dealer score
        s1_total = s1.count()
        s2_total = s2.count()
        dealer_total = dl.count()

        #logic for each hand and dealer
        #player bust first then dealer so dealer much me inside 
        if s1.name == 'set1' and set1_bust == False:

            while dl.count() <= 16:
                dl.hit()
            dealer_total = dl.count()

            if dealer_total > 21:
                print(f"Dealer busts! {s1.name} wins.")
                pl.ships += bet*2
            elif s1_total > dealer_total:
                print(f'{pl.name} wins')
                pl.ships += bet*2
            elif s1_total == dealer_total:
                print('Push')
                pl.ships += bet
            else:
                print(f'{pl.name} loses')
        elif s1.name == 'set1' and set1_bust == True:
            print('Set1 bust!')

        dl.cards = dl.cards[:2]
        print('-'*50)

        if s2.name == 'set2' and set2_bust == False:

            while dl.count() <= 16:
                dl.hit()
            dealer_total = dl.count()

            if dealer_total > 21:
                print(f"Dealer busts! {s2.name} wins.")
                pl.ships += bet*2
            elif s2_total > dealer_total:
                print(f'{pl.name} wins')
                pl.ships += bet*2
            elif s2_total == dealer_total:
                print('Push')
                pl.ships += bet
            else:
                print(f'{pl.name} loses')
        elif s2.name == 'set2' and set2_bust == True:
            print('Set2 bust!')
        
    print('='*50)
