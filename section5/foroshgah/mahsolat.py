



import etelaat


def milk(tedad_milk:int):
    gheimat_shir=tedad_milk*50
    if tedad_milk>etelaat.tedad_shir_mojod:
        print("bishtar az 10 ta nadadrim")
    else:
        if gheimat_shir>etelaat.kif_pol:
            print("mojodi kafi nist")
        else:
            print("ok dg chi mikhay?")
            etelaat.sabad_kharid.append("shir")
            etelaat.gheimat_kol+=gheimat_shir
            etelaat.kif_pol-=gheimat_shir
            etelaat.tedad_shir_mojod-=tedad_milk
            print(f"baghi mande kif pol barabar ast ba:{etelaat.kif_pol}")
            print(f"sabad_kharid shoma barabar ast ba:{etelaat.sabad_kharid}")

def doogh(tedad_doogh:int):
    gheimat_dogh=tedad_doogh*40
    if tedad_doogh>etelaat.tedad_dogh_mojod:
        print("bishtar az 10 ta nadadrim")
    else:
        if gheimat_dogh>etelaat.kif_pol:
            print("mojodi kafi nist")
        else:
            print("ok dg chi mikhay?")
            etelaat.sabad_kharid.append("dogh")
            etelaat.gheimat_kol+=gheimat_dogh
            etelaat.kif_pol-=gheimat_dogh
            etelaat.tedad_dogh_mojod-=tedad_doogh
            print(f"baghi mande kif pol barabar ast ba:{etelaat.kif_pol}")
            print(f"sabad_kharid shoma barabar ast ba:{etelaat.sabad_kharid}")

def yougert(tedad_yougert:int):
    gheimat_mast=tedad_yougert*60
    if tedad_yougert>etelaat.tedad_mast_mojod:
        print("bishtar az 10 ta nadadrim")
    else:
        if gheimat_mast>etelaat.kif_pol:
            print("mojodi kafi nist")
        else:
            print("ok dg chi mikhay?")
            etelaat.sabad_kharid.append("mast")
            etelaat.gheimat_kol+=gheimat_mast
            etelaat.kif_pol-=gheimat_mast
            etelaat.tedad_mast_mojod-=tedad_yougert
            print(f"baghi mande kif pol barabar ast ba:{etelaat.kif_pol}")
            print(f"sabad_kharid shoma barabar ast ba:{etelaat.sabad_kharid}")

def soda(tedad_soda:int):
    gheimat_noshabe=tedad_soda*50
    if tedad_soda>etelaat.tedad_noshabe_mojod:
        print("bishtar az 10 ta nadadrim")
    else:
        if gheimat_noshabe>etelaat.kif_pol:
            print("mojodi kafi nist")
        else:
            print("ok dg chi mikhay?")
            etelaat.sabad_kharid.append("shir")
            etelaat.gheimat_kol+=gheimat_noshabe
            etelaat.kif_pol-=gheimat_noshabe
            etelaat.tedad_noshabe_mojod-=tedad_soda
            print(f"baghi mande kif pol barabar ast ba:{etelaat.kif_pol}")
            print(f"sabad_kharid shoma barabar ast ba:{etelaat.sabad_kharid}")

    
