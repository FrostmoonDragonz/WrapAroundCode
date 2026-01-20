
n = input()

letters = "#ABCDEFGHIJKLMNOPQRSTUVWXYZ"


for char in n:
    new_value = 0
    if n in letters[1:6]:
        number = letters.index(n)
        new_value = number * 2
        

    elif n in letters[6:11]:
        number = letters.index(n)
        nv = number%3 
        new_value = nv*5

    elif n in letters[11:16]:
        number = letters.index(n)
        nv = number/4
        int_part = int(nv)
        new_value = int_part * 8

    elif n in letters[16:21]:
        number = letters.index(n)
        number1 = str(number)
        n1 = int(number1[0])
        n2 = int(number1[1])
        nv = n1 + n2
        new_value = nv * 10
        
    else:
        number = letters.index(n)
        if n == 'Z':
            print('Z')
        else: 
            if number == 21:
                nv = 7
                bef_new_value = nv * 12
            if number == 22:
                nv = 11
                bef_new_value = nv * 12
            if number == 23:
                nv = 1
                bef_new_value = nv * 12
            if number == 24:
                nv = 12
                bef_new_value = nv * 12
            if number == 25:
                nv = 5
                bef_new_value = nv * 12
   

    

    result = new_value % 26
    result1 = letters[new_value]
    if n != "Z":
        print(result1)
    ''' 
    GCFs = {'21':7,'22':11,'23':1,'24':12,'25':5,'26':13}
    
    '''