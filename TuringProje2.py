class TuringMakinesi:

    def __init__(self, giris_metni):

        # Bant oluştur
        self.bant = list(giris_metni) + ['_']

        # Okuma kafası
        self.kafa = 0

        # Başlangıç durumu
        self.durum = 'q0'

        # Kabul ve red durumları
        self.kabul_durumu = 'q7'
        self.red_durumu = 'q_red'

        # Geçiş fonksiyonları
        # Her durumda hangi karakter türünün beklendiği
        self.gecisler = {
            'q0': 'RAKAM',
            'q1': 'RAKAM',
            'q2': 'HARF',
            'q3': 'HARF',
            'q4': 'RAKAM',
            'q5': 'RAKAM',
            'q6': 'RAKAM'
        }

        # Sonraki durumlar
        self.sonraki_durumlar = {
            'q0': 'q1',
            'q1': 'q2',
            'q2': 'q3',
            'q3': 'q4',
            'q4': 'q5',
            'q5': 'q6',
            'q6': 'q7'
        }

    # Karakter türü belirleme
    def karakter_turu(self, karakter):

        if '0' <= karakter <= '9':
            return 'RAKAM'

        elif 'A' <= karakter <= 'Z':
            return 'HARF'

        else:
            return 'GECERSIZ'

    # Bant görüntüsü
    def bant_yazdir(self):

        bant_metni = ''.join(self.bant)

        kafa_gostergesi = ' ' * self.kafa + '^'

        print("Bant :", bant_metni)
        print("       " + kafa_gostergesi)

    # Adım bilgisi
    def adim_yazdir(self, sembol):

        print(f"Durum: {self.durum}")

        print(f"Okunan Sembol: {sembol}")

        print("Kafa Hareketi: R")

        self.bant_yazdir()

        print("-" * 40)

    # Turing makinesini çalıştır
    def calistir(self):

        while True:

            sembol = self.bant[self.kafa]

            # Kabul durumu kontrolü
            if self.durum == self.kabul_durumu:

                self.adim_yazdir(sembol)

                # Fazladan karakter kontrolü
                if sembol == '_':
                    print("SONUÇ: KABUL")
                else:
                    print("SONUÇ: RED")

                return

            # Red durumu kontrolü
            if self.durum == self.red_durumu:

                print("SONUÇ: RED")
                return

            # Beklenen karakter türü
            beklenen_tur = self.gecisler[self.durum]

            # Okunan karakter türü
            okunan_tur = self.karakter_turu(sembol)

            # Adım bilgisi yazdır
            self.adim_yazdir(sembol)

            # Geçiş fonksiyonu
            if beklenen_tur == okunan_tur:

                # Sonraki duruma geç
                self.durum = self.sonraki_durumlar[self.durum]

                # Kafayı sağa hareket ettir
                self.kafa += 1

            else:

                # Hata varsa red durumuna geç
                self.durum = self.red_durumu


# Kullanıcıdan plaka al
plaka = input("Plaka giriniz: ")

# Girdiyi banda yazdır
print("\nGirdi banda yerleştiriliyor...")
print("Bant İçeriği:")

bant_gorunumu = list(plaka) + ['_']

print(''.join(bant_gorunumu))

print("\nTuring Makinesi Başlatılıyor...\n")

# Turing makinesi oluştur
makine = TuringMakinesi(plaka)

# Çalıştır
makine.calistir()