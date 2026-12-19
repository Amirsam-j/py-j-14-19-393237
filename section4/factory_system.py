



kif_pol=50
mojodi_mahsolat=[]
total_tolid_shode=[]
total_forokhte_shode=[]
total_tedad_tolid_shode=[]
total_tedad_forokhte_shode=[]
while True:
    print("welcome")
    while True:
        mene_factory_system=input("1.tolid    2.forosh    3.barresi mojod bodan    4.mohasebe dar amad    5.mohasebe hazine tolid    6.gozaresh rozane    7.exit :")
        match mene_factory_system:
            case"1":
                tedad_tolid=int(input("chand ta mikhay besazi? :"))
                gheimat=tedad_tolid*50
                if gheimat>kif_pol:
                    print("mojodi nakafi")
                    continue
                else:
                    print(f"tolid {tedad_tolid} ta mahsol ba movafaghiat anjam shod")
                    kif_pol-=gheimat
                    mojodi_mahsolat.append(tedad_tolid)
                    total_tolid_shode.append(gheimat)
                    total_tedad_tolid_shode.append(tedad_tolid)
                    continue
            case"2":
                tedad_forosh=int(input("chand ta mikhay befroshi? :"))
                gheimat_forosh=tedad_forosh*80
                a=sum(mojodi_mahsolat)
                if tedad_forosh>a:
                    print(f"{tedad_forosh} ta mohsol nadari \n tedad mahsolat {mojodi_mahsolat} ast")
                    continue
                else:
                    print(f"forosh {tedad_forosh} ta mahsol ba movafaghiat anjam shod")
                    kif_pol+=gheimat_forosh
                    mojodi_mahsolat.remove(tedad_forosh)
                    total_forokhte_shode.append(gheimat_forosh)
                    total_tedad_forokhte_shode.append(tedad_forosh)
                    continue
            case"3":
                mojodi=int(input("chand ta mahsol dar anbar dari? :"))
                a=sum(mojodi_mahsolat)
                if mojodi==a:
                    print(f"daghighan \n {a} ta mahsol dar anbar dari")
                else:
                    print(f"eshtebahe \n tedad mahsolat barabar ast ba:{a}")
            case"4":
                b=sum(total_forokhte_shode)
                c=sum(total_tolid_shode)
                dar_amad=b-c
                print(f"dar amad shoma barabar ast ba:{dar_amad}")
            case"5":
                print(f"dar majmoe {c}t hazine tolid dadi")
            case"6":
                d=sum(total_tedad_tolid_shode)
                e=sum(total_tedad_forokhte_shode)
                a=sum(mojodi_mahsolat)
                print(f"gozaresh rozane shoma be sharh zir ast: \n tedad mahsolat tolid shode:{d} \n tedad mahsolat forokhte shode:{e} \n dar amad emroz{dar_amad} \n tedad mahsolat:{a}")

            case"7":
                break
            case _:
                print("dorost entekhab kon")
                continue
    break

