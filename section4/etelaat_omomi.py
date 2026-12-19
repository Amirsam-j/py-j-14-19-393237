

rotbe=[]

emtiaz=[]

while True:
    print("welcome")
    while True:
        menu_mosabeghe=input("1.start    2.emtiaz    3.rotbe    4.exit :")
        match menu_mosabeghe:
            case"4":
                break
            case"1":
                menu_mosabeghe_start=input("1.tarikh    2.joghrafia    3.exit :")
                match menu_mosabeghe_start:
                    case"1":
                        menu_mosabeghe_start_tarikh=input("1.q1    2.q2    3.q3    4.q4    5.q5    6.exit :")
                        match menu_mosabeghe_start_tarikh:
                            case"1":
                                q1=input("avlin padshah hakhamanesh k bod? (1.dariush    2.kourosh    3.khashayarsha    4.ardeshir) :")
                                match q1:
                                    case"1":
                                        print("javab eshtebah ast , gozine dorost:kourosh")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"2":
                                        print("javab doroste")
                                        emtiaz.append(+10)
                                        rotbe.append("dorost")
                                        continue
                                    case"3":
                                        print("javab eshtebah ast , gozine dorost:kourosh")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"4":
                                        print("javab eshtebah ast , gozine dorost:kourosh")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                            case"2":           
                                q2=input("ww2 dar che sali b paian resid? (1.1939    2.1941    3.1945    4.1950) :")
                                match q2:
                                    case"1":
                                        print("javab eshtebah ast , gozine dorost:1945")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"2":
                                        print("javab eshtebah ast , gozine dorost:1945")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"3":
                                        print("javab doroste")
                                        emtiaz.append(+10)
                                        rotbe.append("dorost")
                                        continue
                                    case"4":
                                        print("javab eshtebah ast , gozine dorost:1945")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                            case"3":
                                q3=input("takht jamshid dar zaman kodam selsele sakhte shod? (1.sasanian    2.safavian    3.ghajarian    4.hakhamaneshi) :")
                                match q3:
                                    case"1":
                                        print("javab eshtebah ast , gozine dorost:hakhamaneshi")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"2":
                                        print("javab eshtebah ast , gozine dorost:hakhamaneshi")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"3":
                                        print("javab eshtebah ast , gozine dorost:hakhamaneshi")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"4":
                                        print("javab doroste")
                                        emtiaz.append(+10)
                                        rotbe.append("dorost")
                                        continue
                            case"4":
                                q4=input("paytakhat iran dar zaman safavian? (1.esfahan  2.tehran    3.shiraz    4.tabriz) :")
                                match q4:
                                    case"1":
                                        print("javab doroste")
                                        emtiaz.append(+10)
                                        rotbe.append("dorost")
                                        continue
                                    case"2":
                                        print("javab eshtebah ast , gozine dorost:esfahan")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"3":
                                        print("javab eshtebah ast , gozine dorost:esfahan")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue          
                                    case"4":
                                        print("javab eshtebah ast , gozine dorost:esfahan")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue 
                            case"5":                     
                                q5=input("che kasi divar chin ra sakhte ast? (1.iranian    2.romian    3.chinian    4.yonanian) :")
                                match q5:
                                    case"1":
                                        print("javab eshtebah ast , gozine dorost:chinian")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"2":
                                        print("javab eshtebah ast , gozine dorost:chinian")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"3":
                                        print("javab doroste")
                                        emtiaz.append(+10)
                                        rotbe.append("dorost")
                                        continue
                                    case"4":
                                        print("javab eshtebah ast , gozine dorost:chinian")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                            case"6":
                                continue
                            case _:
                                print("dorost entekhab kon")
                                continue

                    case"2":
                        menu_mosabeghe_start_joghrafia=input("1.Q1    2.Q2    3.Q3    4.Q4    5.Q5    6.exit :")
                        match menu_mosabeghe_start_joghrafia:
                            case"1":
                                Q1=input("bozorgtarin oqianos jahan? (1.atlas    2.aram    3.hend    4.monjamed shomali) :")
                                match Q1:
                                    case"1":
                                        print("javab eshtebah ast , gozine dorost:aram")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"2":
                                        print("javab doroste")
                                        emtiaz.append(+10)
                                        rotbe.append("dorost")
                                        continue
                                    case"3":
                                        print("javab eshtebah ast , gozine dorost:aram")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"4":
                                        print("javab eshtebah ast , gozine dorost:aram")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                            case"2":
                                Q2=input("paytakht iran? (1.tehran  2.esfahan    3.shiraz    4.tabriz) :")
                                match Q2:
                                    case"1":
                                        print("javab doroste")
                                        emtiaz.append(+10)
                                        rotbe.append("dorost")
                                        continue
                                    case"2":
                                        print("javab eshtebah ast , gozine dorost:tehran")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"3":
                                        print("javab eshtebah ast , gozine dorost:tehran")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue          
                                    case"4":
                                        print("javab eshtebah ast , gozine dorost:tehran")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                            case"3":
                                Q3=input("bolandtarin koh jahan? (1.damavand    2.everest    3.alp    4.kelimanjaro) :")
                                match Q3:
                                    case"1":
                                        print("javab eshtebah ast , gozine dorost:everest")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"2":
                                        print("javab doroste")
                                        emtiaz.append(+10)
                                        rotbe.append("dorost")
                                        continue
                                    case"3":
                                        print("javab eshtebah ast , gozine dorost:everest")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"4":
                                        print("javab eshtebah ast , gozine dorost:everest")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                            case"4":
                                Q4=input("mesr dar kodam qare ast? (1.asia    2.eurupe    3.africa    4.america) :")
                                match Q4:
                                    case"1":
                                        print("javab eshtebah ast , gozine dorost:africa")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"2":
                                        print("javab eshtebah ast , gozine dorost:africa")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"3":
                                        print("javab doroste")
                                        emtiaz.append(+10)
                                        rotbe.append("dorost")
                                        continue
                                    case"4":
                                        print("javab eshtebah ast , gozine dorost:africa")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                            case"5":
                                Q5=input("kodam darya dar shomal iran ast? (1.oman    2.khazar    3.sorkh    4.meditarane) :")
                                match Q5:
                                    case"1":
                                        print("javab eshtebah ast , gozine dorost:khazar")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"2":
                                        print("javab doroste")
                                        rotbe.append("dorost")
                                        emtiaz.append(+10)
                                        continue
                                    case"3":
                                        print("javab eshtebah ast , gozine dorost:khazar")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                                    case"4":
                                        print("javab eshtebah ast , gozine dorost:khazar")
                                        emtiaz.append(-10)
                                        rotbe.append("ghalat")
                                        continue
                            case"6":
                                continue
                            case _:
                                print("dorost entekhab kon")
                                continue
                    case"3":
                        continue
                    case _:
                        print("dorost entekhab kon")
                        continue

            case"2":
                print(f"emtiaz shoma barabar ast ba:{sum(emtiaz)}")
            case"3":
                print(f"rotbe shoma barabar ast ba:{rotbe}")
            case _:
                print("dorost entekhab kon")
                continue
    break


        





















                                    
