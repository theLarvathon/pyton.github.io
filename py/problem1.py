def fizzbuzz(angka):
    if angka > 0 and angka <= 100:
        if angka % 3 == 0 and angka % 5 == 0:
             return print("FizzBuzz")
        elif angka % 3 == 0:
             return print('Fizz')
        elif angka % 5 == 0:
             return print("Buzz")
        else :
             return print("kurang pass")
    else:
         return print("lewat goblok")
print(fizzbuzz(4))