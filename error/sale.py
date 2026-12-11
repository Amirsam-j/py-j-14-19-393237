

mojodi_karkhane=50
tedad_mahsol=[]
gheimat_kol=[]


def froshgah(tedad_foroshh:int):
    global mojodi_karkhane
    global tedad_mahsol
    global gheimat_kol
    
    a=sum(tedad_mahsol)
    gheimat_forosh=a*80
    
    if tedad_foroshh>a:
        print(f"tedad bish az mojodi mahsolat ast \n tedad mahsolat:{tedad_mahsol}")
    else:
        print(f"gheimat forosh:{gheimat_forosh}")
        tedad_mahsol.remove(tedad_foroshh)
        gheimat_kol.append(gheimat_forosh)
        print(f"mojodi mahsolat:{tedad_mahsol}\nmojodi karkhane:{mojodi_karkhane}")