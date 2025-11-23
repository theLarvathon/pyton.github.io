pembatas = 10
jumlah = 1
selisih = pembatas
while True:
    if jumlah % 2 == 1:
        print(f" "*(pembatas - jumlah),"*"*jumlah)
        jumlah += 1
    elif jumlah >= pembatas:
        break
    else :
        jumlah += 1
        continue
pembatas = 10 
jumlah = 1
while True:
    if jumlah < pembatas :
        print(" "*(pembatas - jumlah), "*"*jumlah)
        jumlah +=1
       
    else :
        break