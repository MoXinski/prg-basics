def f(card_number):
    hash = card_number[0:2]
    i = 0
    while i < len(card_number)-6:
       hash +='*'
       i+=1
    hash += card_number[int(len(card_number))-4:len(card_number)]
    return hash