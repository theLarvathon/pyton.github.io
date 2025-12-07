from copy import deepcopy
gate = range(0,20,3)
name1 = ["kaka","yanto","heri","fatur","taka"]
age = [16,14,15,19,17,19]
gateList = list(gate)
print(gateList) 
DataAge = age.count(19)
print(DataAge)


print(len(gate)) 
# name1.extend(gate)
print(name1)
name1.insert(3,"jaki")
name1.remove("fatur")
name1.reverse()



popK = name1.pop(-1)
print(name1)

gateKosong =[]
gateKosong.append(popK)
print(gateKosong)

Data = [name1,age]
print(f"\ndata gabungan list\n{Data}")
Data.append(19)
DataCopy = deepcopy(Data)
DataCopy[1][0]=20
print(f"data copy menggunakan deep copy {DataCopy}")

DataDeepCopy = deepcopy(Data)
DataDeepCopy[1][0]= 14
print(f"data deep copy  {DataDeepCopy}")

data1 = DataDeepCopy[1].count(19)
print(f"\n\n{data1}")

#loop list
age.sort()
for i in age:
    print(f"Umur = {i*2}")


Age = len(age)
i = 0
while i < Age:
    print(f"Umur = {age[i]}")
    i += 1

for i,j in enumerate(age):
    print(f"no = {i+1} umur = {j}")



