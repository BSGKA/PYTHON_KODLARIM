fiyatlar = []
toplam = 0
while True:
    cevap = input("Fiyatı gir: ")
    if cevap.lower() == "son":
        print("İyi günler!")
        break
    elif float(cevap) <= 0:
        print("Yanlış sayı girdiniz.")
        continue
    else:
        fiyatlar.append(float(cevap))


for i in range(len(fiyatlar)):
    print("Fiyat",i+1,":",fiyatlar[i])
    toplam = toplam + float(fiyatlar[i])


print(len(fiyatlar),"tane ürün girilmiştir.")
print("Fiyatların toplamı: ",toplam)