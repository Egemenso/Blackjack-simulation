import random
import csv
dcards = []
pcards = []
Round = 0
dtrey = []
deck = []
cardset = {2,3,4,5,6,7,8,9,10,10,10,10,11}
profit = 0

with open('results.csv', 'w', newline='') as csvfile:
    fieldnames = ["Round", "Shown Dealer Card", "Player Total", "Soft", "Pair","Action","Profit"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.header()



for cards in cardset:
    for _ in range(4*8):
        deck.append(cards)

#print(len(deck))

def main():
    global pcards
    global dcards
    global Round
    global profit
    Round += 1 
    data = []


    deal()
    dtotal = get_dtotal()
    ptotal = get_ptotal()

    data.append(Round)
    data.append(dcards[0])
    data.append(ptotal)


    if ptotal > 21:
        for card in pcards:
            if card == 11:
                ptotal -= 10
                data.append(1)
    else:
         data.append(0)

    if pcards[0] == pcards[1]:
        data.append(1)
    else:
        data.append(0) 

    data.append("Stand") 

    if dtotal > ptotal:
        profit -= 1
        data.append(profit)
    else:
        stand()
        if dtotal > ptotal:
            profit -= 1
            data.append(profit)
        else:
            profit += 1
            data.append(profit) 
 
    

def stand():
    global dtotal

    while dtotal < 17:
        pcards.append(random.choice(deck))
        dtotal = get_dtotal()

def deal():
    for _ in range(2):
        pcards.append(random.choice(deck))
        dcards.append(random.choice(deck))
    

def get_dtotal():
    total = 0
    
    for card in dcards:
            total += card

    return total

def get_ptotal():
    total = 0
    
    for card in pcards:
            total += card

    return total