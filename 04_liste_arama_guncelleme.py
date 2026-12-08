haritalar = ["mirage", "inferno", "nuke", "dust2", "ancient", "cobblestone"]
cevap = input("Bir CS haritası girin:").lower()

if cevap in haritalar:
    print("Var, siliyoz şimdi")
    haritalar.remove(cevap)
else:
    print("Listede bulunamadı, sonuna ekleniyor...")
    haritalar.append(cevap)

for i in range(len(haritalar)):
    print(i+1,"numaralı harita:",haritalar[i])


print("Toplam harita sayısı:",len(haritalar))