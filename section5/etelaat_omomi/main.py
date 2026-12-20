


from emtiaz import emtiazz
from rotbe import rotbee
from start import Question1, Question10, Question2, Question3, Question4, Question5, Question6, Question7, Question8, Question9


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
                                Question1(Q1=q1)
                            case"2":           
                                q2=input("ww2 dar che sali b paian resid? (1.1939    2.1941    3.1945    4.1950) :")
                                Question2(Q2=q2)
                            case"3":
                                q3=input("takht jamshid dar zaman kodam selsele sakhte shod? (1.sasanian    2.safavian    3.ghajarian    4.hakhamaneshi) :")
                                Question3(Q3=q3)
                            case"4":
                                q4=input("paytakhat iran dar zaman safavian? (1.esfahan  2.tehran    3.shiraz    4.tabriz) :")
                                Question4(Q4=q4)
                            case"5":                     
                                q5=input("che kasi divar chin ra sakhte ast? (1.iranian    2.romian    3.chinian    4.yonanian) :")
                                Question5(Q5=q5)
                            case"6":
                                continue
                            case _:
                                print("dorost entekhab kon")
                                continue

                    case"2":
                        menu_mosabeghe_start_joghrafia=input("1.q6    2.q7    3.q8    4.q9    5.q10    6.exit :")
                        match menu_mosabeghe_start_joghrafia:
                            case"1":
                                q6=input("bozorgtarin oqianos jahan? (1.atlas    2.aram    3.hend    4.monjamed shomali) :")
                                Question6(Q6=q6)
                            case"2":
                                q7=input("paytakht iran? (1.tehran  2.esfahan    3.shiraz    4.tabriz) :")
                                Question7(Q7=q7)
                            case"3":
                                q8=input("bolandtarin koh jahan? (1.damavand    2.everest    3.alp    4.kelimanjaro) :")
                                Question8(Q8=q8)
                            case"4":
                                q9=input("mesr dar kodam qare ast? (1.asia    2.eurupe    3.africa    4.america) :")
                                Question9(Q9=q9)
                            case"5":
                                q10=input("kodam darya dar shomal iran ast? (1.oman    2.khazar    3.sorkh    4.meditarane) :")
                                Question10(Q10=q10)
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
                emtiazz()
            case"3":
                rotbee()
            case _:
                print("dorost entekhab kon")
                continue
    break
