urunler = [40, 60, 100, 150, 200]
denge = 200


def urun_indeksi_al(mesaj):
    while True:
        try:
            indeks = int(input(mesaj))
        except ValueError:
            print("Lütfen geçerli bir sayı giriniz.")
            continue

        if 0 <= indeks < len(urunler):
            return indeks

        print(f"Lütfen 0 ile {len(urunler) - 1} arasında bir index giriniz.")


def main():
    print("Ürünler:", urunler)

    birinci_urun = urun_indeksi_al("Birinci ürünün index numarasını giriniz: ")
    ikinci_urun = urun_indeksi_al("İkinci ürünün index numarasını giriniz: ")

    toplam = urunler[birinci_urun] + urunler[ikinci_urun]
    print("Seçilen ürünlerin toplamı:", toplam)

    if toplam > denge:
        print("Arz-talep dengesi aşılmıştır.")
    elif toplam < denge:
        print("Arz-talep dengesine ulaşılamamıştır.")
    else:
        print("Arz-talep dengesi tam olarak sağlanmıştır.")


if __name__ == "__main__":
    main()
