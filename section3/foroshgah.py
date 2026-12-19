






sabad_kharid=""
kif_pol=500
tedad_shir_mojod=10
tedad_dogh_mojod=10
tedad_mast_mojod=10
tedad_noshabe_mojod=10

gheimat_kol=0


while True:
    print("welcome")
    while True:
        menu_foroshgah=input("1.mahsolat    2.sabad_kharid    3.mojodi    4.exit :")
        match menu_foroshgah:
            case"1":
                menu_foroshgah_mahsolat=input("1.shir 50    2.dogh 40    3.mast 60    4.noshabe 50    5.exit :")
                match menu_foroshgah_mahsolat:
                    case"1":
                        tedad_shir=int(input("chand ta mikhay? :"))
                        gheimat_shir=tedad_shir*50
                        if tedad_shir>tedad_shir_mojod:
                            print("bishtar az 10 ta nadadrim")
                            continue
                        else:
                            if gheimat_shir>kif_pol:
                                print("mojodi kafi nist")
                                continue
                            else:
                                print("ok dg chi mikhay?")
                                sabad_kharid+="shir,"
                                gheimat_kol+=gheimat_shir
                                kif_pol-=gheimat_shir
                                tedad_shir_mojod-=tedad_shir
                                print(f"baghi mande kif pol barabar ast ba:{kif_pol}")
                                print(f"sabad_kharid shoma barabar ast ba:{sabad_kharid}")

                    case"2":
                        tedad_dogh=int(input("chand ta mikhay? :"))
                        gheimat_dogh=tedad_dogh*40
                        if tedad_dogh>tedad_dogh_mojod:
                            print("bishtar az 10 ta nadadrim")
                            continue
                        else:
                            if gheimat_dogh>kif_pol:
                                print("mojodi kafi nist")
                                continue
                            else:
                                print("ok dg chi mikhay?")
                                sabad_kharid+="dogh,"
                                gheimat_kol+=gheimat_dogh
                                kif_pol-=gheimat_dogh
                                tedad_dogh_mojod-=tedad_dogh
                                print(f"baghi mande kif pol barabar ast ba:{kif_pol}")
                                print(f"sabad_kharid shoma barabar ast ba:{sabad_kharid}")

                    case"3":
                        tedad_mast=int(input("chand ta mikhay? :"))
                        gheimat_mast=tedad_mast*60
                        if tedad_mast>tedad_mast_mojod:
                            print("bishtar az 10 ta nadadrim")
                            continue
                        else:
                            if gheimat_mast>kif_pol:
                                print("mojodi kafi nist")
                                continue
                            else:
                                print("ok dg chi mikhay?")
                                sabad_kharid+="mast,"
                                gheimat_kol+=gheimat_mast
                                kif_pol-=gheimat_mast
                                tedad_mast_mojod-=tedad_mast
                                print(f"baghi mande kif pol barabar ast ba:{kif_pol}")
                                print(f"sabad_kharid shoma barabar ast ba:{sabad_kharid}")

                    case"4":
                        tedad_noshabe=int(input("chand ta mikhay? :"))
                        gheimat_noshabe=tedad_noshabe*50
                        if tedad_noshabe>tedad_noshabe_mojod:
                            print("bishtar az 10 ta nadadrim")
                            continue
                        else:
                            if gheimat_noshabe>kif_pol:
                                print("mojodi kafi nist")
                                continue
                            else:
                                print("ok dg chi mikhay?")
                                sabad_kharid+="noshabe,"
                                gheimat_kol+=gheimat_noshabe
                                kif_pol-=gheimat_noshabe
                                tedad_noshabe_mojod-=tedad_noshabe
                                print(f"baghi mande kif pol barabar ast ba:{kif_pol}")
                                print(f"sabad_kharid shoma barabar ast ba:{sabad_kharid}")
                    case"5":
                        break
                    case _:
                        print("dorost entekhab kon")
                        continue

            case"2":
                print(f"sabad_kharid shoma barabar ast ba:{sabad_kharid}")
                print(f"mojmoe_kharid shoma barabar ast ba:{gheimat_kol}")

            case"3":
                print(f"mojmoe_kharid shoma barabar ast ba:{gheimat_kol}")
                print(f"kif_pol shoma barabar ast ba:{kif_pol}")

            case"4":
                break
            
            case _:
                print("dorost entekhab kon")
                continue

    break










        











        
