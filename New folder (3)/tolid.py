

mojodi_karkhane=50
tedad_mahsol=[]
gheimat_kol=[]


def tolidd(tedadd:int):
     
    global mojodi_karkhane
    global tedad_mahsol
    global gheimat_kol
    gheimat=tedadd*50
    if gheimat>mojodi_karkhane:
       print("mojodi nakafi")
    else:
       print(f"gheimat sakhat:{gheimat}")
       mojodi_karkhane-=gheimat
       tedad_mahsol.append(tedadd)
       gheimat_kol.append(gheimat)
       print(f"mojodi mahsolat:{tedad_mahsol}\nmojodi karkhane:{mojodi_karkhane}")