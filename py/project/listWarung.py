
# Kondisi = True
# while Kondisi :
print("="*50,"\n\t\t WARUNG SUKA ERROR")
print("="*50)
print(f"{"="*7} minuman {"="*7}\t {"="*7} makanan {"="*7}\n  Es jeruk\tRp3.000\t Bakso\t\tRp15.000\n  Es teh\tRp3.000\t Mie instan\tRp5.000\n  Le mineral\tRp4.000\t Mie ayam\tRp10.000")
makanan = input("masukkan pesanan makanan anda : ")
mak = makanan.lower()
Jmak = int(input("Berapa porsi : "))
minuman = input("masukkan pesanan minuman anda : ")
Min = minuman.lower()
Jmin = int(input("Berapa porsi : "))

if mak == "mie instan":
     
     
    CountM = Jmak * 5.000
    \


elif mak == "mie ayam":
        
    CountM = Jmak * 10.000
    
elif mak == "bakso":
    CountM = Jmak * 15.000
    
elif Min == "es jeruk" or Min == "es teh":
    Countm = Jmin * 3.000
    
