# fungsi pangkat (manual)
def pangkat(a, b):
    hasil = 1
    for i in range(b):
        hasil *= a
    return hasil

# fungsi fibonacci
def fibonacci(n):
    a, b = 1, 1
    for i in range(n - 1):
        a, b = b, a + b
    return a

# fungsi deret
def hitung_deret(n):
    hasil = 0
    tanda = 1  # + = 1, - = -1

    for i in range(n):
        pembilang = fibonacci(2*i + 1)   # F1, F3, F5...
        penyebut = fibonacci(2*i + 2)    # F2, F4, F6...

        hasil += tanda * (pembilang / penyebut)
        tanda *= -1  # ganti tanda

    return hasil


# program utama
while True:
    print("\nMenu:")
    print("1. A pangkat B")
    print("2. Hitung deret")
    print("0. Keluar")

    pilihan = int(input("Masukkan pilihan: "))

    if pilihan == 1:
        a = int(input("Masukkan bilangan: "))
        b = int(input("Masukkan pangkat: "))

        for i in range(1, b+1):
            print(f"hasil {a} pangkat {i} adalah {pangkat(a, i)}")

    elif pilihan == 2:
        n = int(input("Masukkan jumlah N: "))
        print("Hasil deret =", hitung_deret(n))

    elif pilihan == 0:
        print("Keluar program.")
        break

    else:
        print("Pilihan tidak valid!")