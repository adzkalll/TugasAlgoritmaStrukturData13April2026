while True:
    print("Menu : ")
    print("1. a pangkat b")
    print("2. hitung 1 - 2/3 + 5/8 - 13/21 + ... sampai n suku")
    print("3. keluar")

    pilihan = int(input("Masukkan pilihan: "))
    if pilihan == 1:
        a = int(input("Masukkan a: "))
        b = int(input("Masukkan b: "))
        print(f"{a} pangkat {b} adalah {a ** b}")
        for i in range(1, b + 1):
            print(f"{a}^{i} = {a ** i}")
    elif pilihan == 2:
        n = int(input("Masukkan n: "))
        hasil = 0
        for i in range(n):
            if i % 2 == 0:
                hasil += 1 / (2 * i + 1)
            else:
                hasil -= 1 / (2 * i + 1)
        print(f"Hasil perhitungan adalah: {hasil}")
    elif pilihan == 3:
        print("Terima kasih!")
        break
    else:
        print("Pilihan tidak valid.")
    print()
