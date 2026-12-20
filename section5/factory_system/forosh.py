



import etelaat

def sell(sell:int):
    gheimat_forosh=sell*80
    if sell>etelaat.mojodi_mahsolat:
        print(f"{sell} ta mohsol nadari \n tedad mahsolat {etelaat.mojodi_mahsolat} ast")
    else:
        print(f"forosh {sell} ta mahsol ba movafaghiat anjam shod")
        etelaat.kif_pol+=gheimat_forosh
        etelaat.mojodi_mahsolat-=sell
        etelaat.total_forokhte_shode+=gheimat_forosh
        etelaat.total_tedad_forokhte_shode+=sell
