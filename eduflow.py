import json
import os
from datetime import datetime

class EduFlow:
    def __init__(self, dosya_adi="eduflow_veritabani.json"):
        self.dosya_adi = dosya_adi
        self.veriler = self.verileri_yukle()

    def verileri_yukle(self):
        varsayilan = {"dersler": [], "odevler": [], "program": {}}
        if not os.path.exists(self.dosya_adi):
            return varsayilan
        try:
            with open(self.dosya_adi, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError):
            return varsayilan

    def verileri_kaydet(self):
        with open(self.dosya_adi, "w", encoding="utf-8") as f:
            json.dump(self.veriler, f, ensure_ascii=False, indent=4)

    def harf_notu_hesapla(self, puan):
        if puan >= 90: return "AA"
        elif puan >= 85: return "BA"
        elif puan >= 80: return "BB"
        elif puan >= 75: return "CB"
        elif puan >= 70: return "CC"
        elif puan >= 50: return "DD"
        else: return "FF"

    def ders_ekle(self):
        print("\n" + "─"*30 + "\n📖 YENİ DERS KAYDI\n" + "─"*30)
        try:
            isim = input("Ders Adı: ").strip().upper()
            kredi = int(input("AKTS / Kredi: "))
            vize_orani = float(input("Vize Ağırlığı (%): ")) / 100
            vize_notu = float(input("Vize Notun: "))
            devamsizlik_hakki = int(input("Toplam Devamsızlık Hakkı: "))
            hedef_puan = float(input("Hedef Ortalama (Örn: 70): "))

            final_orani = 1 - vize_orani
            gereken_final = (hedef_puan - (vize_notu * vize_orani)) / final_orani
            
            yeni_ders = {
                "isim": isim,
                "kredi": kredi,
                "vize": vize_notu,
                "vize_orani": vize_orani,
                "gereken_final": round(gereken_final, 2),
                "hedef_harf": self.harf_notu_hesapla(hedef_puan),
                "devamsizlik": 0,
                "devamsizlik_hakki": devamsizlik_hakki
            }
            
            self.veriler["dersler"].append(yeni_ders)
            self.verileri_kaydet()
            
            print(f"\n✅ {isim} başarıyla eklendi.")
            if gereken_final > 100:
                print(f"⚠️ UYARI: Hedef için 100 üzerinden {round(gereken_final, 2)} alman lazım!")
            else:
                print(f"🎯 Hedef için finalde gereken: {max(0, round(gereken_final, 2))}")
        except ValueError:
            print("❌ Hata: Sayısal değerleri kontrol edin.")

    def devamsizlik_isleme(self):
        if not self.veriler["dersler"]:
            print("❌ Önce ders eklemelisiniz!")
            return

        self.dersleri_listele()
        try:
            secim = int(input("\nDevamsızlık eklemek istediğin ders no: ")) - 1
            if 0 <= secim < len(self.veriler["dersler"]):
                ders = self.veriler["dersler"][secim]
                ders["devamsizlik"] += 1
                kalan = ders["devamsizlik_hakki"] - ders["devamsizlik"]
                
                print(f"\n📢 {ders['isim']} güncellendi.")
                if kalan < 0:
                    print(f"🚨 KRİTİK: Devamsızlık sınırı {abs(kalan)} saat aşıldı!")
                else:
                    print(f"Kalan devamsızlık hakkın: {kalan}")
                self.verileri_kaydet()
            else:
                print("❌ Geçersiz numara.")
        except ValueError:
            print("❌ Geçerli bir sayı girin.")

    def odev_ekle(self):
        print("\n" + "─"*30 + "\n📝 YENİ ÖDEV\n" + "─"*30)
        baslik = input("Ödev Başlığı: ")
        tarih = input("Son Tarih (GG.AA.YYYY): ")
        self.veriler["odevler"].append({"baslik": baslik, "tarih": tarih, "durum": "Yapılmadı"})
        self.verileri_kaydet()
        print(f"✅ '{baslik}' eklendi!")

    def durum_ozeti(self):
        print("\n" + "═"*75)
        print(f"{'ID':<3} | {'DERS ADI':<15} | {'VİZE':<6} | {'FİNAL GEREKEN':<14} | {'HEDEF':<6} | {'DEVAM'}")
        print("─"*75)
        
        for i, d in enumerate(self.veriler["dersler"], 1):
            devam_durumu = f"{d['devamsizlik']}/{d['devamsizlik_hakki']}"
            print(f"{i:<3} | {d['isim']:<15} | {d['vize']:<6} | {d['gereken_final']:<14} | {d['hedef_harf']:<6} | {devam_durumu}")
        
        if self.veriler["odevler"]:
            print("\n--- 📌 YAKLAŞAN ÖDEVLER ---")
            for o in self.veriler["odevler"]:
                print(f"⏳ {o['baslik']} (Son Tarih: {o['tarih']})")
        print("═"*75)

    def dersleri_listele(self):
        for i, d in enumerate(self.veriler["dersler"], 1):
            print(f"{i}. {d['isim']}")

# --- PROGRAM KONTROL ---
def main():
    app = EduFlow()
    
    while True:
        print("\n🚀 EDUFLOW - AKADEMİK TAKİP")
        print("1. Yeni Ders Kaydet")
        print("2. Devamsızlık İşle")
        print("3. Ödev Ekle")
        print("4. Genel Durum Özeti")
        print("5. Çıkış")
        
        secim = input("\nİşlem seçin: ")
        
        if secim == "1": app.ders_ekle()
        elif secim == "2": app.devamsizlik_isleme()
        elif secim == "3": app.odev_ekle()
        elif secim == "4": app.durum_ozeti()
        elif secim == "5":
            print("EduFlow kapatılıyor. Başarılar!")
            break
        else:
            print("⚠️ Geçersiz seçim.")

if __name__ == "__main__":
    main()