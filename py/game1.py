# Kuiz pengetahuan
print("**********   SELAMAT DATANG  **************")
print("**********   DI KUIZ PENGETAHUAN **********")
Nama = input("Silahkan Masukkan namamu : ")
Umur = input("Silahkan Masukkan umurmu : ")

def kuizz():
    def kuiz():
        hasil = 0
        Soal1 = input("Ada berapakah benua di dunia saat ini ?\nA. 5\nB. 6\nC. 7\nD. 8\nmasukkan jawabanmu :")
        if Soal1.lower()=="c":
            hasil = hasil + 20
        else:
            hasil = hasil - 10
        
        
        Soal1 = input("Gurun terluas saat ini adalah gurun ?\nA. Kalahari\nB. Antartika\nC. Sahara\nD. Gobi\n masukkan jawabanmu :")
        if Soal1.lower()=="b":
            hasil = hasil + 20
        else:
            hasil = hasil - 10
        
        Soal1 = input("Ada berapakah hukum Newton ?\nA. 3\nB. 5\nC. 1\nD. 4\n masukkan jawabanmu :")
        if Soal1.lower()=="a":
            hasil = hasil + 20
        else:
            hasil = hasil - 10
        
        Soal1 = input("Apa rumus kimia dari Air ?\nA. HCl\nB. C2H2\nC. CaC2\nD. H2O\n masukkan jawabanmu :")
        if Soal1.lower()=="d":
            hasil = hasil + 20
        else:
            hasil = hasil - 10
        
        Soal1 = input("Siapa pemenang piala dunia 2010 ?\nA. Spanyol\nB. Brazil\nC. Jerman\nD. Argentina\n masukkan jawabanmu :")
        if Soal1.lower()=="a":
            hasil = hasil + 20
        else:
            hasil = hasil - 10
        return hasil
    
    hasil = kuiz()
        
    def grade(hasil):
        if hasil == 100:
            grade = "A"
        elif hasil >= 60 and hasil <= 90:
         grade = "B"
        elif hasil >= 20 and hasil <= 50:
         grade = "C"
        else :
            grade = "D"
        return grade
    Grade = grade(hasil)
    print(f"**********HASIL AKHIR GAME**********\n NAMA = {Nama}\n UMUR = {Umur}\n Skor anda adalah {hasil}\n Grade = {Grade}")


while True:
    kuizz()
    tanya = int(input("mau coba lagi ?\n 1.iya\n 2.tidak\n masukkan opsi : "))
    if tanya == 1:
        continue
    else :
        break


