urunler = [40, 60, 100, 150, 200]

denge = 200

print("Ürünler:", urunler)

birinci_urun = int(input("Birinci ürünün index numarasını giriniz: "))
ikinci_urun = int(input("İkinci ürünün index numarasını giriniz: "))

toplam = urunler[birinci_urun] + urunler[ikinci_urun]

print("Seçilen ürünlerin toplamı:", toplam)

if toplam > denge:
    print("Arz-talep dengesi aşılmıştır.")

elif toplam < denge:
    print("Arz-talep dengesine ulaşılamamıştır.")

else:
    print("Arz-talep dengesi tam olarak sağlanmıştır.")
