import random
import csv
dcards = []
pcards = []
Round = 0
deck = []
cardset = [2,3,4,5,6,7,8,9,10,10,10,10,11]
profit = 0
standtotal=17
deckamount=8
roundamount = 10 

headers = ["Round", "Shown Dealer Card", "Player Total", "Soft", "Pair","Action","Profit"]

with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    if file.tell() == 0: 
        writer.writerow(headers)


def main():
    global standtotal
    global pcards
    global dcards
    global Round
    global profit
    global bust
    Round += 1  #add a round for every round to keep track
    data = [] # data list to send to csv


    deal() #deal dealer and player cards

    if len(deck) < 13 * deckamount / 4: #if we went through 75% of the deck then resuffle the deck
        newdeck()
    
    dtotal = get_dtotal()
    ptotal = get_ptotal()

    data.append(Round)
    data.append(dcards[0])
    #===========================================================
    #STAND
    #===========================================================
    if ptotal > 21: #before sending data check if there is 2 aces 
        pcheckA(ptotal)
        ptotal = get_ptotal()
        data.append(ptotal)
    else:
        data.append(ptotal)

    if 11 in pcards: #check if soft or hard
        data.append(1)
    else:
        data.append(0)
        

    if pcards[0] == pcards[1] or (1 in pcards and 11 in pcards): #check for pairs
        data.append(1)
    else:
        data.append(0) 

    data.append("Stand") #action
    dtotal = stand(dtotal) #get the dealers result


    if 21 >= ptotal > dtotal or (dtotal > 21 and ptotal <= 21): #if player didnt bust and bigger then dealer or dealer busted while player didnt
        data.append(1)
    elif ptotal == dtotal: #if equal
        data.append(0)
    else:
        data.append(-1) #if dealer bigger then player 

    #send info to csv
    with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(data)  
    data.clear()

    #===========================================================
    #HIT/DOUBLE
    #===========================================================
    if ptotal < standtotal + 1:   
        data = []
       
        data.append(Round)
        data.append(dcards[0])

        pcards.append(deck.pop()) #add a new card to player cards
        ptotal = get_ptotal()
        
        if ptotal > 21:     # check for ace before sending total
            pcheckA(ptotal)
            ptotal = get_ptotal()
            data.append(ptotal)
        else:
            data.append(ptotal)
            

        if 11 in pcards: #hard or soft
            data.append(1)
        else:
            data.append(0)

        if pcards[0] == pcards[1] or (1 == pcards[0] and 11 ==pcards[1]) or (1 == pcards[1] and 11 ==pcards[0]):
            data.append(1)  #check for pair
        else:
            data.append(0)

        data.append("Double") 

        if 21 >= ptotal > dtotal or (dtotal > 21 and ptotal <= 21): #if dealer player was bigger or dealer busted
            data.append(2)
        elif ptotal == dtotal: #if equal
            data.append(0)
        elif dtotal > ptotal or ptotal > 21: #if dealer was bigger or player busted
            data.append(-2)

        with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(data) 
        
        data.pop(-1)    #only change the last two because same would happen if we hitted 
        data.pop(-1)

        data.append("Hit")
        
        if 21 >= ptotal > dtotal or (dtotal > 21 and ptotal <= 21): 
            data.append(1)
        elif ptotal == dtotal:
            data.append(0)
        elif dtotal > ptotal or ptotal > 21:
            data.append(-1)
         
        
        with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(data)  
        data.clear()
        data.clear()    



    #=====================================================
    #SECOND HIT
    #=====================================================
    while ptotal < standtotal: #continue hitting untill we get over standing point
        data = []
       
        data.append(Round)
        data.append(dcards[0])

        pcards.append(deck.pop())
        ptotal = get_ptotal()
        
        if ptotal > 21:
            pcheckA(ptotal)
            ptotal = get_ptotal()
            data.append(ptotal)
        else:
            data.append(ptotal)
            

        if 11 in pcards:
            data.append(1)
        else:
            data.append(0)

        if pcards[0] == pcards[1] or (1 == pcards[0] and 11 ==pcards[1]) or (1 == pcards[1] and 11 ==pcards[0]):
            data.append(1)
        else:
            data.append(0)

        data.append("Hit")

        stand(dtotal)
        if 21 >= ptotal > dtotal or (dtotal > 21 and ptotal <= 21):
            data.append(1)
        elif dtotal == ptotal:
            data.append(0)
        elif dtotal > ptotal or ptotal > 21:
            data.append(-1)



        with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(data)

        data.clear()
    clearcards()    #finished the round simulation clear the table and start again
    

def hit(ptotal):
    pcards.append(deck.pop())  
    ptotal = get_ptotal() 

def stand(dtotal):

    while dtotal < 17:
        dcards.append(deck.pop())
        dtotal = get_dtotal()
        if dtotal > 21:
            dcheckA(dtotal)
            dtotal = get_dtotal()

    return dtotal

def deal():
    for _ in range(2):
        pcards.append(deck.pop())
        dcards.append(deck.pop())

def clearcards():
    pcards.clear()
    dcards.clear()

def newdeck():
    global deckamount

    deck.clear()    
    for cards in cardset:
        for _ in range(4 * deckamount):
            deck.append(cards)

    random.shuffle(deck)            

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

def dcheckA(dtotal):
    while dtotal > 21 and 11 in dcards:
        ace_index = dcards.index(11)
        dcards[ace_index] = 1
        dtotal = get_dtotal()    

def pcheckA(ptotal):
    while ptotal > 21 and 11 in pcards:
        ace_index = pcards.index(11)
        pcards[ace_index] = 1
        ptotal = get_ptotal()


newdeck() #create initial deck
for i in range(roundamount): #run the simulation for x amount of rounds
    main()
