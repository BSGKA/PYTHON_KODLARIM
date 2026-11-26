# Görev: Pozitif tam sayının basamaklarını ters çeviriniz.
print("- - -")
print("Sayının basamaklarını ters çevirme")
print("- - -")

a = int(input("Sayı girin: "))
tersbasamak = 0
if a == 0:
    tersbasamak = 0
else:
    while a > 0:
        basamak = a % 10
        tersbasamak = tersbasamak * 10 + basamak
        a = a // 10


print("Tersi:", tersbasamak)