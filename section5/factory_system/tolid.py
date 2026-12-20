



import etelaat

def creat(creat:int):
    gheimat=creat*50
    if gheimat>etelaat.kif_pol:
        print("mojodi nakafi")
    else:
        print(f"tolid {creat} ta mahsol ba movafaghiat anjam shod")
        etelaat.kif_pol-=gheimat
        etelaat.mojodi_mahsolat+=creat
        etelaat.total_tolid_shode+=gheimat
        etelaat.total_tedad_tolid_shode+=creat
