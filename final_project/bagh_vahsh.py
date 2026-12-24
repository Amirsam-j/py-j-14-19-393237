



#heivanat gosht khar yek bagh vahsh dar tol roz 200k gosht va 1000l ab masraf mikonand va gheimat har kilo gosht 30 ast va agar 200 bilit forokhte shavad sod be amal mi ayad
#heivanat giah khar yek bagh vahsh dar tol roz 400k yonje va 1000l ab masraf mikonand va gheimat har kilo yonje 10 ast va agar 100 bilit forokhte shavad sod be amal mi ayad
#dar kol baraye inke sod ijad shavad bayed had aghal 300  ilit forokhte shavad ke rozane 12000m sarf heivanat mishad

herbivorous_animals=["fil","khargosh","meimon"]
carnivorous_animals=["shir","temsah","babr"]
kif_pol=500
factor=[]
tedad_bilit_forokhte_shode=0
mablagh_forosh=0

while True:
    print("welcome to the zoo")
    while True:
        menu_bagh_vahsh=input("1.moshahede_mojodi    2.afzayesh_mojodi    3.namayesh_heivanat    4.kharid_bilit    5.mohasebe_sod_zian    6.factor    7.exit :")
        match menu_bagh_vahsh:
            case"1":
                print(f"mojodi kif_pol shoma barabar ast ba: {kif_pol}")
                continue
            case"2":
                afzayesh_mojodi=input("mablagh mored nazar ra vared konid :")
                if afzayesh_mojodi.isdigit()==True:
                    afzayesh_mojodi=int(afzayesh_mojodi)
                    kif_pol+=afzayesh_mojodi
                    print(f"mablagh {afzayesh_mojodi} be kif_pol shoma ezafe shod")
                    continue
                else:
                    print("chert nazan")
                    continue
            case"3":
                print(f"heivanat mojod: \n giah_kharan: {herbivorous_animals} \n gosht_kharan: {carnivorous_animals}")
                print("agar heivani mored nazar shoma hast ke dar in 2 list vojod nadarad be meno kharid bilit beravid va esm an ra vared konid")
                continue
            case"4":
                menu_kharid_bilit=input("che heivani ro mikhay bebini? :")
                if menu_kharid_bilit.isalpha()==True:
                    if menu_kharid_bilit in herbivorous_animals:
                        tedad_blit_herbivorous=input("chand ta bilit mikhay? :")
                        if tedad_blit_herbivorous.isdigit()==True:
                            tedad_blit_herbivorous=int(tedad_blit_herbivorous)
                            gheimat_herbivorous=tedad_blit_herbivorous*60
                            if gheimat_herbivorous>kif_pol:
                                print("mojpdi nakafi")
                                continue
                            else:
                                factor.append(menu_kharid_bilit)
                                factor.append(tedad_blit_herbivorous)
                                factor.append(gheimat_herbivorous)
                                kif_pol-=gheimat_herbivorous
                                tedad_bilit_forokhte_shode+=tedad_blit_herbivorous
                                mablagh_forosh+=gheimat_herbivorous
                                print(f"kharid ba movafaghiat anjam shod")
                                continue
                        else:
                            print("chert nazan")
                            continue
                    elif menu_kharid_bilit in carnivorous_animals:
                        tedad_blit_carnivorous=input("chand ta bilit mikhay? :")
                        if tedad_blit_carnivorous.isdigit()==True:
                            tedad_blit_carnivorous=int(tedad_blit_carnivorous)
                            gheimat_carnivorous=tedad_blit_carnivorous*80
                            if gheimat_carnivorous>kif_pol:
                                print("mojpdi nakafi")
                                continue
                            else:
                                factor.append(menu_kharid_bilit)
                                factor.append(tedad_blit_carnivorous)
                                factor.append(gheimat_carnivorous)
                                kif_pol-=gheimat_carnivorous
                                tedad_bilit_forokhte_shode+=tedad_blit_carnivorous
                                mablagh_forosh+=gheimat_carnivorous
                                print(f"kharid ba movafaghiat anjam shod")
                                continue
                    else:
                        c_h=input("che noe heivai ast?  1.gosht_khar    2.giah_khar    3.exit :")
                        match c_h:
                            case"1":
                                carnivorous_animals.append(menu_kharid_bilit)
                                tedad_blit_carnivorous=int(input("chand ta bilit mikhay? :"))
                                gheimat_carnivorous=tedad_blit_carnivorous*80
                                if gheimat_carnivorous>kif_pol:
                                    print("mojpdi nakafi")
                                    continue
                                else:
                                    factor.append(menu_kharid_bilit)
                                    factor.append(tedad_blit_carnivorous)
                                    factor.append(gheimat_carnivorous)
                                    kif_pol-=gheimat_carnivorous
                                    mablagh_forosh+=gheimat_carnivorous
                                    print(f"kharid ba movafaghiat anjam shod")
                                    continue
                            case"2":
                                herbivorous_animals.append(menu_kharid_bilit)
                                tedad_blit_herbivorous=int(input("chand ta bilit mikhay? :"))
                                gheimat_herbivorous=tedad_blit_herbivorous*60
                                if gheimat_herbivorous>kif_pol:
                                    print("mojpdi nakafi")
                                    continue
                                else:
                                    factor.append(menu_kharid_bilit)
                                    factor.append(tedad_blit_herbivorous)
                                    factor.append(gheimat_herbivorous)
                                    kif_pol-=gheimat_herbivorous
                                    mablagh_forosh+=gheimat_herbivorous
                                    print(f"kharid ba movafaghiat anjam shod")
                                    continue
                            case"3":
                                continue
                            case _:
                                print("chert nazan")
                else:
                    print("chert nazan")
            case"5":
                if tedad_bilit_forokhte_shode>300:
                    sod=mablagh_forosh-12000
                    print(f"tabrik,sod emroz barabar ast ba: {sod}")
                    continue
                else:
                    zian=12000-mablagh_forosh
                    print(f"moteasefam,zian emroz barabar ast ba: {zian}")
                    continue
            case"6":
                print(f"factor shoma be sharh zir ast: \n {factor}")
            case"7":
                break
            case _:
                print("chert nazan")
                continue
    break




