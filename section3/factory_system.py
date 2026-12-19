



kif_pol=50
mojodi_mahsolat=0
total_tolid_shode=0
total_forokhte_shode=0
total_tedad_tolid_shode=0
total_tedad_forokhte_shode=0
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
                    mojodi_mahsolat+=tedad_tolid
                    total_tolid_shode+=gheimat
                    total_tedad_tolid_shode+=tedad_tolid
                    continue
            case"2":
                tedad_forosh=int(input("chand ta mikhay befroshi? :"))
                gheimat_forosh=tedad_forosh*80
                if tedad_forosh>mojodi_mahsolat:
                    print(f"{tedad_forosh} ta mohsol nadari \n tedad mahsolat {mojodi_mahsolat} ast")
                    continue
                else:
                    print(f"forosh {tedad_forosh} ta mahsol ba movafaghiat anjam shod")
                    kif_pol+=gheimat_forosh
                    mojodi_mahsolat-=tedad_forosh
                    total_forokhte_shode+=gheimat_forosh
                    total_tedad_forokhte_shode+=tedad_forosh
                    continue
            case"3":
                mojodi=int(input("chand ta mahsol dar anbar dari? :"))
                if mojodi==mojodi_mahsolat:
                    print(f"daghighan \n {mojodi_mahsolat} ta mahsol dar anbar dari")
                else:
                    print(f"eshtebahe \n tedad mahsolat barabar ast ba:{mojodi_mahsolat}")
            case"4":
                dar_amad=total_forokhte_shode-total_tolid_shode
                print(f"dar amad shoma barabar ast ba:{dar_amad}")
            case"5":
                print(f"dar majmoe {total_tolid_shode}t hazine tolid dadi")
            case"6":
                print(f"gozaresh rozane shoma be sharh zir ast: \n tedad mahsolat tolid shode:{total_tedad_tolid_shode} \n tedad mahsolat forokhte shode:{total_tedad_forokhte_shode} \n dar amad emroz{dar_amad} \n tedad mahsolat:{mojodi_mahsolat}")

            case"7":
                break
            case _:
                print("dorost entekhab kon")
                continue
    break

