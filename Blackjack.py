import random
import csv
dcards = []
pcards = []
Round = 0
deck = []
cardset = [2,3,4,5,6,7,8,9,10,10,10,10,11]
profit = 0


headers = ["Round", "Shown Dealer Card", "Player Total", "Hard", "Pair","Action","Profit"]

with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    if file.tell() == 0: 
        writer.writerow(headers)


for cards in cardset:
    for _ in range(4*8):
        deck.append(cards)

random.shuffle(deck)


def main():
    global pcards
    global dcards
    global Round
    global profit
    Round += 1 
    data = []


    
    dtotal = get_dtotal()
    ptotal = get_ptotal()

    data.append(Round)
    data.append(dcards[0])

    #STAND
    if ptotal > 21:
        pcheckA(ptotal)
        ptotal = get_ptotal()
        data.append(ptotal)
        data.append(1)
    else:
        data.append(ptotal)
        data.append(0)

    if pcards[0] == pcards[1] or (1 in pcards and 11 in pcards):
        data.append(1)
    else:
        data.append(0) 

    data.append("Stand") 
    dtotal = stand(dtotal)

    if dtotal > 21:
        dcheckA(dtotal)
        dtotal = get_dtotal()

    if  21 >= dtotal > ptotal:
        profit -= 1
        data.append(profit)
    elif dtotal == ptotal:
        data.append(profit)
    else:
        stand(dtotal)
        if ptotal > dtotal:
            profit += 1
            data.append(profit)

    
    with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(data)  
    data.clear()

    #HIT/DOUBLE
    if ptotal < 17:   
        data = []
       
        data.append(Round)
        data.append(dcards[0])

        pcards.append(deck.pop())
        ptotal = get_ptotal()
        
        if ptotal > 21:
            pcheckA(ptotal)
            ptotal = get_ptotal
            data.append(ptotal)
        else:
            data.append(ptotal)
            

        if 1 in pcards:
            data.append(1)
        else:
            data.append(0)

        if pcards[0] == pcards[1] or (1 == pcards[0] and 11 ==pcards[1]) or (1 == pcards[1] and 11 ==pcards[0]):
            data.append(1)
        else:
            data.append(0)

        data.append("Hit")

        if 21 > ptotal > dtotal:
            profit += 1
            data.append(profit)
        elif ptotal == dtotal:
            data.append(profit)
        else:
            profit -= 1
            data.append(profit)

        with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(data) 

        data.pop(-1)    
        data.pop(-1)

        data.append("Double")
        
        if 21 > ptotal > dtotal:
            profit += 1
            data.append(profit)
        elif ptotal == dtotal:
            data.append(profit)
        else:
            profit -= 1
            data.append(profit)
         
        
        with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(data)  
        data.clear()    


    while ptotal < 17: 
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
            

        if 1 in pcards:
            data.append(1)
        else:
            data.append(0)

        if pcards[0] == pcards[1] or (1 == pcards[0] and 11 ==pcards[1]) or (1 == pcards[1] and 11 ==pcards[0]):
            data.append(1)
        else:
            data.append(0)

        data.append("Hit")

        if 21 > ptotal > dtotal:
            profit += 1
            data.append(profit)
        elif ptotal == dtotal:
            data.append(profit)
        else:
            profit -= 1
            data.append(profit)

        with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(data)

        data.clear()    
    
    


def hit(ptotal):
    pcards.append(deck.pop())  
    ptotal = get_ptotal() 
 


def stand(dtotal):

    while dtotal < 17:
        dcards.append(deck.pop())
        dtotal = get_dtotal()

    return dtotal

def deal():
    for _ in range(2):
        pcards.append(deck.pop())
        dcards.append(deck.pop())

def clearcards():
    pcards.clear()
    dcards.clear()
            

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

deal()
main()
print(len(deck))