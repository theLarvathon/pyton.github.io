Hasil = [1]
Hasil.append(12)
print(Hasil)

def ifcondition(n):
  if n % 2 == 1:
    print("Weird")
  elif n % 2 == 0:
    if n >= 2 and n <= 6:
      print("Not Weird")
    elif n > 6 and n < 20:
      print("Weird")
    elif n > 20:
      print("Not Weird")

ifcondition(30)

