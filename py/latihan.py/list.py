gate = range(0,20,3)
name = ["kaka","yanto","heri","fatur"]
gateList = list(gate)
print(gateList) 


print(len(gate)) 
name.extend(gate)
print(name)
name.insert(3,"jaki")
name.remove("fatur")
name.reverse()



popK = name.pop(-1)
print(name)

gateKosong =[]
gateKosong.append(popK)
print(gateKosong)

