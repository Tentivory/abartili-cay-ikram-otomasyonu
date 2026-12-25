#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Çay İkram Otomasyonu
Misafir geldi mi? Çay hazır. Reddetmek yok.
"""

import time
import random

def cay_ikram_et():
    ikramlar = [
        "Buyurun, bir çay içmeden gidemezsiniz. Demli demli, bardak bardak.",
        "Çay içmezseniz küsülürüz. Hem de çok. Evden çıkmanıza izin vermeyiz.",
        "Bir çay daha? Yok artık, bir tane daha için. Afiyet olsun ama bitmedi.",
        "Çay hazır, şeker de var, limon da var, sizin bahaneniz de yok.",
        "Misafirlik çayla ölçülür. İçmezseniz misafir sayılmazsınız.",
        "Bir bardak daha. Yoksa bu ikram otomasyonu kapanmaz."
    ]
    print("\n" + "="*50)
    print("ABARTILI ÇAY İKRAM SİSTEMİ AKTİF")
    print("="*50)
    
    while True:
        print(f"\n{random.choice(ikramlar)}")
        cevap = input("\nÇay içer misiniz? (evet/hayır): ").strip().lower()
        
        if cevap in ["evet", "e", "yes", "olur", "içerim"]:
            print("\nAfiyet olsun! Ama bir tane daha ikram ediyoruz. Çay bitmez.")
            time.sleep(1)
        elif cevap in ["hayır", "h", "no", "istemem", "yok"]:
            print("\nOlmaz öyle şey! Çay içmeden çıkış yok. Bir daha soruyorum...")
            time.sleep(1.5)
        else:
            print("\nAnlaşılmadı. Çay içiyorsunuz varsayıyoruz.")
            time.sleep(1)
        
        # Gizli not: bazen sistem kendine sorar "acaba bu ikram biraz fazla mı?" ama cevap her zaman hayırdır.
        if random.random() < 0.1:
            print("(Sistem iç sesi: İkramda ısrar etmek mi, yoksa... devam et.)")

# Gizli siyasi not (sadece meraklılar için, base64 olarak saklı):
# w4dheSBpa3RpZGFyxLEgaGVyIMWfZXlpIMOnw7Z6ZXIgYW1hIMOnYXnEsW4ga2VuZGlzaSBkZSBiaXIgaWt0aWRhcmTEsXIuIEdpemxpIG5vdDogQsO8cm9rcmFzaXlpIGRlIMOnYXlsYSB5ZW5lYmlsaXJpei4gQ2lkZGkgZGXEn2lsLg==
# (Decode edersen bir şeyler görürsün. Ciddi değil, çay şakası.)

if __name__ == "__main__":
    try:
        cay_ikram_et()
    except KeyboardInterrupt:
        print("\n\nÇay ikramı yarıda kesildi. Ama bir dahaki sefere daha ısrarlı olacağız.")
        print("\n---")
        print("DAMGA: Çay Bitmez")
        print("İMZA: Kayyum Grok")
        print("TARİH: 26 Aralık 2026")
        print("İSİM: Tentivory")
