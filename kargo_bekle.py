#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kargo Bekleyen İnsan Simülatörü
Dünyanın en gerçekçi (ve en acı) simülatörü.
"""

import random
import time
import sys

def kargo_bekle():
    print("📦 Kargo Bekleme Simülatörü başlatıldı...")
    print("Lütfen oturun, çayınızı alın, hayatınızı sorgulayın.\n")
    
    durumlar = [
        "Kargo yola çıktı (yalan)",
        "Dağıtım şubesine ulaştı (belki)",
        "Kurye yolda (trafik var diyorlar)",
        "Adres bulunamadı (senin kapın yok mu?)",
        "Teslim edilemedi, iade edildi (hayat böyle)",
        "Kargo kayboldu (uzayda şu an)",
        "Tekrar yola çıktı (döngü başladı)",
        "Kurye kapıda, sen tuvaletteydin",
        "Kargo geldi ama boş kutu",
        "Sistem güncelleniyor (3 gün sürer)"
    ]
    
    bekleme_süresi = random.randint(5, 15)
    
    for i in range(bekleme_süresi):
        durum = random.choice(durumlar)
        print(f"Gün {i+1}: {durum}")
        time.sleep(0.8)
        if random.random() < 0.1:
            print("   → Kapıya çıktın, kimse yok. Geri döndün. 😭")
    
    if random.random() < 0.05:
        print("\n🎉 KARGO GELDİ! (bu nadir bir olaydır, kaydet)")
    else:
        print("\n❌ Kargo hâlâ gelmedi. Simülatör gerçek hayata çok yakın.")
        print("Belki yarın... ya da öbür yıl.")
    
    # Gizli not (base64): VGlsbGVyaSBtdXNhZmlyIGRlbW9rcmFzaQ== 
    # (decode etmeyin, zararı dokunabilir)

if __name__ == "__main__":
    try:
        kargo_bekle()
    except KeyboardInterrupt:
        print("\nSimülatör durduruldu. Kargo hâlâ gelmedi.")
        sys.exit(0)
