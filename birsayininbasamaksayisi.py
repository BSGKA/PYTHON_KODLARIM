# GÖREV: Pozitif tam sayının kaç basamaklı olduğunu bulunuz.
print("Bir sayının kaç basamaklı olduğunu bulma")
print("- - -")
a = int(input("Sayı girin: "))
adet = 0
if a == 0:
    adet = 1
else:
    while a > 0:
        a = a // 10
        adet = int(adet + 1)


print("Basamak sayısı=", adet)