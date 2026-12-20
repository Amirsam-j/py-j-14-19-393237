



import etelaat

def blit_VIP(tedad_blit_vip:int):
    gheimat_blit_VIP=tedad_blit_vip*200
    etelaat.tedad_blit_VIP_kharidari_shode+=tedad_blit_vip
    etelaat.total+=gheimat_blit_VIP
    if etelaat.tedad_blit_VIP_kharidari_shode>=5:
        print("kharid ba movafaghiat anjam shod \n shoma mashmol 15% takhfif shodid \n baray eemal takhfif be menu takhfif beravid")
        print(f"gheimat bdone takhfi:{gheimat_blit_VIP}")
    else:
        print(f"kharid ba movafaghiat anjam shod")
