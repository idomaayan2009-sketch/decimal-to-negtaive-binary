def tobin(num , size):
    if num >= 2**size:            
        print("impossible")
        exit()

    lis = []
    for i in range(size):
        lis.append(0)

    for i in range(len(lis)):   
        lis[i] = num%2
        num = int(num/2) 
    final = ''
    i = 0
    for i in range(len(lis)):
        final = final +(str(lis[i]))
        i = i +1
    final = final[::-1]
    print(final)

    final = mashlim(final)
    print(final)

    return final
    print

    
def mashlim(num):
    new = ''
    for i in num:
        if i == '0':
            new = new + '1'
        if i == '1':
            new = new + '0'
    new_list = list(new)
    for i in range(len(new_list)-1, -1, -1):
        if new_list[i] == '0':
            new_list[i] = '1'
            break
        else:
            new_list[i] = '0'
    return ''.join(new_list)


    
    

tobin(42,8)