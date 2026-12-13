import random
import csv
dcards = []
pcards = []
Round = 0
deck = []
cardset = [2,3,4,5,6,7,8,9,10,10,10,10,11]
profit = 0
standtotal = 17 #once the player gets to this total or more player stops hiting
deckcount = 8
bust = 0

headers = ["Round", "Shown Dealer Card", "Player Total", "Hard", "Pair","Action","Profit"]

with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    if file.tell() == 0: 
        writer.writerow(headers)


for cards in cardset:
    for _ in range(4 * deckcount):
        deck.append(cards)

random.shuffle(deck)


def main():
    global standtotal
    global pcards
    global dcards
    global Round
    global profit
    global bust
    Round += 1 
    data = []

    #get initial totals
    dtotal = get_dtotal()
    ptotal = get_ptotal()

    #add data round and dealer card
    data.append(Round)
    data.append(dcards[0])

    #STAND
    
    #player total logic if double ace/ add ptotal to data
    if ptotal > 21:
        pcheckA(ptotal)
        ptotal = get_ptotal()
        data.append(ptotal)
        data.append(1)
    else:
        data.append(ptotal)
        data.append(0)

    #pairs logic/ add pair to data 
    if pcards[0] == pcards[1] or (1 in pcards and 11 in pcards):
        data.append(1)
    else:
        data.append(0) 

    #add action to data
    data.append("Stand") 
    
    #get dtotal >= 17
    dtotal = stand(dtotal)

    #check for bust
     
    if dtotal > 21: 
        while dtotal > 21:
            dcheckA(dtotal)
            dtotal = get_dtotal()
            if dtotal < 17:
                dtotal = stand(dtotal)
                #stand again to go over 17
            elif dtotal > 21:
                #bust
                profit += 1
                data.append(profit)
                break
            else: #21>=dtotal>=17 so stop pulling cards
                if  dtotal > ptotal: 
                    profit -= 1
                    data.append(profit)
                elif dtotal == ptotal: 
                    data.append(profit)
                else:
                    if ptotal > dtotal:
                        profit += 1
                        data.append(profit) 
    else: #21>=dtotal>=17 so stop pulling cards
        if  dtotal > ptotal: 
            profit -= 1
            data.append(profit)
        elif dtotal == ptotal: 
            data.append(profit)
        else:
            if ptotal > dtotal:
                profit += 1
                data.append(profit)             
        

        


    
    with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(data)  
    data.clear()

    #HIT/DOUBLE
    # get first hit and double results 
    if ptotal < 17:   
        data = []

       #add round and dealer card to data
        data.append(Round)
        data.append(dcards[0])

        #pull a card from deck and calculate total
        pcards.append(deck.pop())
        ptotal = get_ptotal()

        #soft/hard logic 
        if ptotal > 21:
            pcheckA(ptotal)
            ptotal = get_ptotal()
            data.append(ptotal)
        else:
            data.append(ptotal)
    
            
        #soft/hard
        if 1 in pcards:
            data.append(1)
        else:
            data.append(0)

        #pair
        if pcards[0] == pcards[1] or (1 == pcards[0] and 11 ==pcards[1]) or (1 == pcards[1] and 11 ==pcards[0]):
            data.append(1)
        else:
            data.append(0)

        #action
        data.append("Hit")


        #win/loss logic
        
        ptotal = get_ptotal()

        if ptotal > 21:
            while ptotal > 21: 
                pcheckA(ptotal)
                ptotal(get_ptotal)
                if ptotal < standtotal: #hit again to get to >=standtotal
                    hit(ptotal)
                elif ptotal > 21:
                    bust = 1
                    break
                else:
                    break
                 #21>= ptotal >= standtotal so stop pulling cards
        

    

                    
        if bust == 0:
            dtotal = get_dtotal()
            dtotal = stand(dtotal)
            if dtotal > 21:    
                while dtotal > 21:
                        dcheckA(dtotal)
                        dtotal = get_dtotal()
                        if dtotal < 17:
                            dtotal = stand(dtotal)
                            #stand again to get to >=17
                        elif dtotal > 21:
                            #bust
                            profit += 1
                            data.append(profit)
                            break
                        else: #21>=dtotal>=17 so stop pulling cards
                            if  dtotal > ptotal: 
                                profit -= 1
                                data.append(profit)
                            elif dtotal == ptotal: 
                                data.append(profit)
                            else:
                                if ptotal > dtotal:
                                    profit += 1
                                    data.append(profit)
            else: #21>=dtotal>=17 so stop pulling cards
                if  dtotal > ptotal: 
                    profit -= 1
                    data.append(profit)
                elif dtotal == ptotal: 
                    data.append(profit)
                else:
                    if ptotal > dtotal:
                        profit += 1
                        data.append(profit) 
                                       


        with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(data) 

        data.pop(-1)    
        data.pop(-1)

        data.append("Double")
        
        if 21 >= ptotal > dtotal:
            profit += 2
            data.append(profit)
        elif ptotal == dtotal:
            data.append(profit)
        else:
            profit -= 2
            data.append(profit)
         
        
        with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(data)  
        data.clear()    


    while ptotal < standtotal: 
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

        if pcards[0] == pcards[1] or (1 == pcards[0] and 11 == pcards[1]) or (1 == pcards[1] and 11 ==pcards[0]):
            data.append(1)
        else:
            data.append(0)

        data.append("Hit")


        #win/loss logic
        
        ptotal = get_ptotal()

        if ptotal > 21:
            while ptotal > 21: 
                pcheckA(ptotal)
                ptotal(get_ptotal)
                if ptotal < standtotal: #hit again to get to >=standtotal
                    hit(ptotal)
                elif ptotal > 21:
                    bust = True
                    break
                else:
                    break
                 #21>= ptotal >= standtotal so stop pulling cards
        

    

                    
        if bust == 0:
            dtotal = get_dtotal()
            dtotal = stand(dtotal)
            if dtotal > 21:    
                while dtotal > 21:
                        dcheckA(dtotal)
                        dtotal = get_dtotal()
                        if dtotal < 17:
                            dtotal = stand(dtotal)
                            #stand again to get to >=17
                        elif dtotal > 21:
                            #bust
                            profit += 1
                            data.append(profit)
                            break
                        else: #21>=dtotal>=17 so stop pulling cards
                            if  dtotal > ptotal: 
                                profit -= 1
                                data.append(profit)
                            elif dtotal == ptotal: 
                                data.append(profit)
                            else:
                                if ptotal > dtotal:
                                    profit += 1
                                    data.append(profit)
            else: #21>=dtotal>=17 so stop pulling cards
                if  dtotal > ptotal: 
                    profit -= 1
                    data.append(profit)
                elif dtotal == ptotal: 
                    data.append(profit)
                else:
                    if ptotal > dtotal:
                        profit += 1
                        data.append(profit)        

        with open("results.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(data)

        data.clear()    
    
    


def hit(ptotal):
    global standtotal
    while ptotal < standtotal:   
        pcards.append(deck.pop())  
        ptotal = get_ptotal() 
 
    return ptotal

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
