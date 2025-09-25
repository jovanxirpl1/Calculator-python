angka1 = int(input("masukan angka 1:"))
operator = input("masukan operator +-/* =")
angka2 = int(input("masukan angka 2:"))



if operator == "+" :
    hasil = angka1 + angka2
    print(f"Hasil dari {angka1} {operator} {angka2} = {hasil}")
elif operator == "-" :
    hasil = angka1 - angka2
    print(f"Hasil dari {angka1} {operator} {angka2} = {hasil}")
elif operator == "*":
    hasil = angka1 * angka2
    print(f"Hasil dari {angka1} {operator} {angka2} = {hasil}")
elif operator == "/":
    if angka2 != 0:
        hasil = angka1 / angka2
        print(f"Hasil dari {angka1} {operator} {angka2} = {hasil}")
    else:
        print("Error: tidak bisa membagi nol")
else:
    print("nilai yang anda input salah")
