






sabad_kharid=[]
kif_pol=500
tedad_shir_mojod=[10]
tedad_dogh_mojod=[10]
tedad_mast_mojod=[10]
tedad_noshabe_mojod=[10]

gheimat_kol=[]


while True:
    print("welcome")
    while True:
        menu_foroshgah=input("1.mahsolat    2.sabad_kharid    3.mojodi    4.exit :")
        match menu_foroshgah:

            case"4":
                break
            case"1":
                menu_foroshgah_mahsolat=input("1.shir 50    2.dogh 40    3.mast 60    4.noshabe 50    5.exit :")
                match menu_foroshgah_mahsolat:
                    case"1":
                        tedad_shir=int(input("chand ta mikhay? :"))
                        gheimat_shir=tedad_shir*50
                        if tedad_shir>sum(tedad_shir_mojod):
                            print("bishtar az 10 ta nadadrim")
                            continue
                        else:
                            if gheimat_shir>kif_pol:
                                print("mojodi kafi nist")
                                continue
                            else:
                                print("ok dg chi mikhay?")
                                sabad_kharid.append("shir")
                                gheimat_kol.append(gheimat_shir)
                                kif_pol-=gheimat_shir
                                print(f"baghi mande kif pol barabar ast ba:{kif_pol}")
                                print(f"sabad_kharid shoma barabar ast ba:{sabad_kharid}")

                    case"2":
                        tedad_dogh=int(input("chand ta mikhay? :"))
                        gheimat_dogh=tedad_dogh*40
                        if tedad_dogh>sum(tedad_dogh_mojod):
                            print("bishtar az 10 ta nadadrim")
                            continue
                        else:
                            if gheimat_dogh>kif_pol:
                                print("mojodi kafi nist")
                                continue
                            else:
                                print("ok dg chi mikhay?")
                                sabad_kharid.append("dogh")
                                gheimat_kol.append(gheimat_dogh)
                                kif_pol-=gheimat_dogh
                                print(f"baghi mande kif pol barabar ast ba:{kif_pol}")
                                print(f"sabad_kharid shoma barabar ast ba:{sabad_kharid}")

                    case"3":
                        tedad_mast=int(input("chand ta mikhay? :"))
                        gheimat_mast=tedad_mast*60
                        if tedad_mast>sum(tedad_mast_mojod):
                            print("bishtar az 10 ta nadadrim")
                            continue
                        else:
                            if gheimat_mast>kif_pol:
                                print("mojodi kafi nist")
                                continue
                            else:
                                print("ok dg chi mikhay?")
                                sabad_kharid.append("mast")
                                gheimat_kol.append(gheimat_mast)
                                kif_pol-=gheimat_mast
                                print(f"baghi mande kif pol barabar ast ba:{kif_pol}")
                                print(f"sabad_kharid shoma barabar ast ba:{sabad_kharid}")

                    case"4":
                        tedad_noshabe=int(input("chand ta mikhay? :"))
                        gheimat_noshabe=tedad_noshabe*50
                        if tedad_noshabe>sum(tedad_noshabe_mojod):
                            print("bishtar az 10 ta nadadrim")
                            continue
                        else:
                            if gheimat_noshabe>kif_pol:
                                print("mojodi kafi nist")
                                continue
                            else:
                                print("ok dg chi mikhay?")
                                sabad_kharid.append("noshabe")
                                gheimat_kol.append(gheimat_noshabe)
                                kif_pol-=gheimat_noshabe
                                print(f"baghi mande kif pol barabar ast ba:{kif_pol}")
                                print(f"sabad_kharid shoma barabar ast ba:{sabad_kharid}")
                    case"5":
                        continue
                    case _:
                        print("dorost entekhab kon")
                        continue

            case"2":
                print(f"sabad_kharid shoma barabar ast ba:{sabad_kharid}")
                print(f"mojmoe_kharid shoma barabar ast ba:{sum(gheimat_kol)}")

            case"3":
                print(f"mojmoe_kharid shoma barabar ast ba:{sum(gheimat_kol)}")
                print(f"baghi mande kif_pol shoma barabar ast ba:{kif_pol}")
            case _:
                print("dorost entekhab kon")
                continue

    break










        
