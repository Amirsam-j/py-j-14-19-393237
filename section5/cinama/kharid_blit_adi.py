



import etelaat

def blit_normal(tedad_blit_normal:int):
    gheimat_blit_adi=tedad_blit_normal*100
    etelaat.tedad_blit_adi_kharidari_shode+=tedad_blit_normal
    etelaat.total+=gheimat_blit_adi
    if etelaat.tedad_blit_adi_kharidari_shode>=5:
        print("kharid ba movafaghiat anjam shod \n shoma mashmol 15% takhfif shodid \n baray eemal takhfif be menu takhfif beravid")
        print(f"gheimat bdone takhfi:{gheimat_blit_adi}")
    else:
        print(f"kharid ba movafaghiat anjam shod")
