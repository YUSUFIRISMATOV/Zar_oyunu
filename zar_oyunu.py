import random
import time

class ZarOyunu:
    def __init__(self):
        self.oyuncu_skor = 0
        self.bilgisayar_skor = 0
    
    def zar_at(self):
        return random.randint(1, 6)
    
    def animasyon_goster(self):
        print("Zar atılıyor", end="")
        for i in range(3):
            time.sleep(0.5)
            print(".", end="", flush=True)
        print()
    
    def zar_gorsel(self, deger):
        zar_gorselleri = {
            1: ["┌─────┐", "│     │", "│  ●  │", "│     │", "└─────┘"],
            2: ["┌─────┐", "│ ●   │", "│     │", "│   ● │", "└─────┘"],
            3: ["┌─────┐", "│ ●   │", "│  ●  │", "│   ● │", "└─────┘"],
            4: ["┌─────┐", "│ ● ● │", "│     │", "│ ● ● │", "└─────┘"],
            5: ["┌─────┐", "│ ● ● │", "│  ●  │", "│ ● ● │", "└─────┘"],
            6: ["┌─────┐", "│ ● ● │", "│ ● ● │", "│ ● ● │", "└─────┘"]
        }
        
        for satir in zar_gorselleri[deger]:
            print(satir)
    
    def tek_el_oyunu(self):
        print("\n🎲 TEK EL OYUNU")
        
        self.animasyon_goster()
        oyuncu_zar = self.zar_at()
        print(f"\nSizin zarınız: {oyuncu_zar}")
        self.zar_gorsel(oyuncu_zar)
        
        self.animasyon_goster()
        bilgisayar_zar = self.zar_at()
        print(f"\nBilgisayarın zarı: {bilgisayar_zar}")
        self.zar_gorsel(bilgisayar_zar)
        
        if oyuncu_zar > bilgisayar_zar:
            self.oyuncu_skor += 1
            print("🎉 Bu eli siz kazandınız!")
        elif bilgisayar_zar > oyuncu_zar:
            self.bilgisayar_skor += 1
            print("😔 Bu eli bilgisayar kazandı!")
        else:
            print("🤝 Beraberlik!")
        
        print(f"\nSkor: Siz {self.oyuncu_skor} - {self.bilgisayar_skor} Bilgisayar")
    
    def tahmin_oyunu(self):
        print("\n🎯 TAHMİN OYUNU")
        print("Zarın kaç geleceğini tahmin edin (1-6):")
        
        try:
            tahmin = int(input("Tahmininiz: "))
            if tahmin < 1 or tahmin > 6:
                print("Tahmininiz 1-6 arasında olmalı!")
                return
            
            self.animasyon_goster()
            zar = self.zar_at()
            print(f"\nZar: {zar}")
            self.zar_gorsel(zar)
            
            if tahmin == zar:
                print("🎉 Tebrikler! Doğru tahmin!")
                self.oyuncu_skor += 2
            else:
                print(f"😔 Yanlış tahmin! Doğru cevap {zar} idi.")
                self.bilgisayar_skor += 1
                
        except ValueError:
            print("Lütfen geçerli bir sayı girin!")
    
    def toplam_oyunu(self):
        print("\n🎰 TOPLAM OYUNU")
        print("İki zar toplamını tahmin edin (2-12):")
        
        try:
            tahmin = int(input("Tahmininiz: "))
            if tahmin < 2 or tahmin > 12:
                print("Tahmininiz 2-12 arasında olmalı!")
                return
            
            self.animasyon_goster()
            zar1 = self.zar_at()
            zar2 = self.zar_at()
            toplam = zar1 + zar2
            
            print(f"\nZarlar: {zar1} ve {zar2}")
            print("Zar 1:")
            self.zar_gorsel(zar1)
            print("Zar 2:")
            self.zar_gorsel(zar2)
            print(f"Toplam: {toplam}")
            
            if tahmin == toplam:
                print("🎉 Tebrikler! Doğru tahmin!")
                self.oyuncu_skor += 3
            else:
                print(f"😔 Yanlış tahmin! Doğru cevap {toplam} idi.")
                self.bilgisayar_skor += 1
                
        except ValueError:
            print("Lütfen geçerli bir sayı girin!")
    
    def skorlari_sifirla(self):
        self.oyuncu_skor = 0
        self.bilgisayar_skor = 0
        print("📊 Skorlar sıfırlandı!")
    
    def calistir(self):
        print("🎲 ZAR OYUNLARI")
        print("Zar şansına hazır mısınız?")
        
        while True:
            print(f"\n📊 Mevcut Skor: Siz {self.oyuncu_skor} - {self.bilgisayar_skor} Bilgisayar")
            print("\n🎮 Oyun Seçenekleri:")
            print("1. Tek El Oyunu (Bilgisayara karşı)")
            print("2. Tahmin Oyunu (Zar değerini tahmin et)")
            print("3. Toplam Oyunu (İki zar toplamını tahmin et)")
            print("4. Skorları Sıfırla")
            print("5. Çıkış")
            
            secim = input("Seçiminiz (1-5): ")
            
            if secim == "1":
                self.tek_el_oyunu()
            elif secim == "2":
                self.tahmin_oyunu()
            elif secim == "3":
                self.toplam_oyunu()
            elif secim == "4":
                self.skorlari_sifirla()
            elif secim == "5":
                print(f"👋 Oyun bitti! Final skor: Siz {self.oyuncu_skor} - {self.bilgisayar_skor} Bilgisayar")
                break
            else:
                print("Geçersiz seçim!")

if __name__ == "__main__":
    oyun = ZarOyunu()
    oyun.calistir()
