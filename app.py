def add(x, y):
    return x + y

def subtract(x, y):
    return x - y 

def multiply(x, y):
    return x * y

def divide(x, y):
    return x / y


print("Pilih Operasi Perhitungan:")
print("1.Penjumlahan")
print("2.Pengurangan")
print("3.Perkalian")
print("4.Pembagian")
print("\n")


while True:
    pilih = input("Masukkan Pilihan: ")

    if pilih in ('1', '2', '3', '4'):
        try:
            nomor1 = float(input("Masukkan Nomor Pertama:"))
            nomor2 = float(input("Masukkan Nomor Kedua:"))
        except ValueError:
            print("Kesalahan Pemilihan, Coba pilih nomor lagi.")

        if pilih == '1':
            print(nomor1, "+", nomor2, "=", add(nomor1, nomor2))

        elif pilih == '2':
            print(nomor1, "-", nomor2, "=", subtract(nomor1, nomor2))

        elif pilih == '3':
            print(nomor1, "*", nomor2, "=", multiply(nomor1, nomor2))
        
        elif pilih == "4":
            print(nomor1, "/", nomor2, "=", divide(nomor1,nomor2))

        angka_olahan = input("Ingin melanjutkan kalkulasi? (ya/tidak): ")
        if angka_olahan == "tidak":
            break
    else:
        print("Pilihan yang di masukkan tidak benar")