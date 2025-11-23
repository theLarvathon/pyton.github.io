def RumusPersegi(sisi):
    return sisi * sisi 

def RumusKelilingLingkaran(r):
    phi = 3.14
    hasil = 2 * phi *r
    return hasil

def RumusPersegiPanjang(panjang, lebar):
    return panjang * lebar
 
def RumusBelahketupat(d1, d2):
    return (1/2) * d1 * d2

def RumusSegitiga(alas, tinggi):
    hasil = (1/2) * alas * tinggi
    hasil = int(hasil)
    print (hasil)
    return hasil








print("berikut opsi rumus bidang datar ")
print(" 1. rumus persegi\n 2. rumus lingkaran\n 3. rumus persegi panjang\n 4. rumus belah ketupat\n 5. rumus segitiga")
def calculating():
    pilih = int(input("pilih opsi : "))

    if (pilih == 1):
        sisi = int(input("masukkkan nilai sisi : "))
        hasil = RumusPersegi(sisi)
        print(f'Hasil = {hasil}')
        return hasil
    elif (pilih == 2):
        jari = int(input("masukkan nilai jari jari : "))
        hasil = RumusKelilingLingkaran(jari)
        print(f"Hasil = {hasil}")
        return hasil
    elif (pilih == 3):
        panjang = int(input("masukkan nilai panjang : "))
        lebar = int(input("masukkan nilai lebar : "))
        hasil = RumusPersegiPanjang(panjang, lebar)
        print(f"Hasil = {hasil}")
        return hasil
    elif (pilih == 4):
        D1 = int(input("masukkan nilai diameter 1 : "))
        D2 = int(input("masukkan nilai diameter 2 : "))
        hasil = RumusBelahketupat(D1, D2)
        print(f"Hasil = {hasil}")
        return hasil
    elif (pilih == 5):
        alas = int(input("masukkan nilai alas : "))
        tinggi = int(input("masukkan nilai tinggi : "))
        hasil = RumusSegitiga(alas, tinggi)
        print(f"Hasil = {hasil}")
        return hasil
    else :
        print("opsi tidak ditemukan")
        
    
      
    



test = True
while test :
    calculating()
    tanya = int(input('ingin mencoba lagi?\n1. iya\n2. tidak\n masukkan opsi : '))
    if tanya == 1:
        continue
    else:
        test = False
print("terima kasih")     
   
