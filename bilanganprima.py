print(" Cek Bilangan Prima ")

bilangan = int(input("Masukkan sebuah bilangan: "))

if bilangan <= 1:
    print(bilangan, "bukan bilangan prima")
else:
    prima = True
    for i in range(2, bilangan):
        if bilangan % i == 0:
            prima = False
            break

if prima:
    print(bilangan, "adalah bilangan prima")
else:
    print(bilangan, "bukan bilangan prima")
