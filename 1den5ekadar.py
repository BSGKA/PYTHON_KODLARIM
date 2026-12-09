# Görev: 1'den 5'e kadar tüm sayıların okunuşunu girin.
okunuslar = ["Bir","İki","Üç","Dört","Beş"]
a = int(input("Sayıyı gir: "))
if a < 0 or a > 5 or a == 0:
    print("Yanlış Sayı!")

for i in range(len(okunuslar)):
    if i+1 == a:
        print(okunuslar[i])