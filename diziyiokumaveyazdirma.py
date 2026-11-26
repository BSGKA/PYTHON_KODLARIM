# Örnek 19 - Diziyi Okuma ve Yazdırma
# Problem: 5 elemanlı tam sayı dizisini klavyeden doldurup tekrar ekrana yazdırınız.
print("- - -")
print("5 Elemanlı Diziyi Okuma ve Yazdırma")
print("- - -")
sayac=5
sayilar = []

while sayac > 0:
    sayac = sayac - 1
    a = int(input("toplam 5 eleman girilecek olan dizide elemanı girin: "))
    sayilar.append(a)


print("Sayılar: ",sayilar)