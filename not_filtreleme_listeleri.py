notlar = [45, 85, 30, 92, 50, 78, 49, 60, 100, 95, 24]
gecenler = []
kalannublar = []

for i in range(len(notlar)):
    if notlar[i] >= 50:
        gecenler.append(notlar[i])
    elif notlar[i] < 50 and notlar[i] >= 0:
        kalannublar.append(notlar[i])
print("-- SONUÇ --","\nGeçen kişi sayısı:",len(gecenler),"\nKalan kişi sayısı:",len(kalannublar))