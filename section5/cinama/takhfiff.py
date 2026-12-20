



import etelaat

def eemal_takhfif():
    if etelaat.tedad_blit_adi_kharidari_shode>=5 or etelaat.tedad_blit_VIP_kharidari_shode>=5:
        etelaat.total-=etelaat.total*(15/100)
        print(f"mablagh factor shoma barabar ast ba:{etelaat.total}")
    elif etelaat.tedad_blit_adi_kharidari_shode<5 or etelaat.tedad_blit_VIP_kharidari_shode<5:
        print("shoma shamel takhfif nemibashid")