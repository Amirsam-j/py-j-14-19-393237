



rotbe=[]
emtiaz=[]

while True:
    print("welcome")
    while True:
        mene_azmon_ranandegi=input("1.stat    2.natije    3.exit :")
        match mene_azmon_ranandegi:
            case"1":
                mene_azmon_ranandegi_start=input("1.Q1    2.Q2    3.Q3    4.Q4    5.Q5    6.Q6    7.Q7    8.Q8    9.Q9    10.Q10 :")
                match mene_azmon_ranandegi_start:
                    case"1":
                        Q1=input("cheragh ghermez be che mana ast? (1.obor azad    2.tavaghof kamel    3.sorat bishtar    4.ehtiat) :")
                        match Q1:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:tavaghof kamel")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue

                            case"3":
                                print("javab eshtebah ast , gozine dorost:tavaghof kamel")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:tavaghof kamel")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                    case"2":
                        Q2=input("hokm estefade az kamarband emeni dar hengam ranandegi? (1.ekhtiari    2.faghat dar jadde    3.elzami    4.faghat baray afrad taze kar) :")
                        match Q2:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:elzami")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"1":
                                print("javab eshtebah ast , gozine dorost:elzami")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:elzami")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                    case"3":
                        Q3=input("mafhom tablo STOP? (1.kahesh sorat    2.tavaghof kamel    3.park mamnoe    4.sebghat azad) :")
                        match Q3:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:tavaghof kamel")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:tavaghof kamel")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:tavaghof kamel")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                    case"4":
                        Q4=input("hengam nazdik shodan be khat aber piade che bayad kard? (1.afzayesh sorat    2.bogh zadan    3.kahesh sorat    4.sebghat gereftan) :")
                        match Q4:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:kahesh sorat")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab eshtebah ast , gozine dorost:kahesh sorat")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:kahesh sorat")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                    case"5":
                        Q5=input("koja sebghat mamnoe ast? (1.jade mostaghim    2.pich ha ba did mahdod    3.bozorg rah    4.masir khalvat) :")
                        match Q5:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:pich ha ba did mahdod")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:pich ha ba did mahdod")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:pich ha ba did mahdod")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                    case"6":
                        Q6=input("fasele ba khodro jelo dar havay barani? (1.bishtar shavad    2.kamtar shavad    3.sabet bemanad    4.mohem nist) :")
                        match Q6:
                            case"1":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"2":
                                print("javab eshtebah ast , gozine dorost:bishtar shavad")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:bishtar shavad")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:bishtar shavad")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                    case"7":
                        Q7=input("cheragh zard be che mana ast? (1.amade tavaghof bashid    2.harakat sarie tar    3.park konid    4.obor azad ast) :")
                        match Q7:
                            case"1":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"2":
                                print("javab eshtebah ast , gozine dorost:amade tavaghof bashid")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:amade tavaghof bashid")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:amade tavaghof bashid")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                    case"8":
                        Q8=input("hokm ranandegi pas az masti? (1.mojaz ast    2.faghat dar shab mamnoe ast    3.mamnoe    4.mojaz dar masir kotah) :")
                        match Q8:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:mamnoe")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab eshtebah ast , gozine dorost:mamnoe")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:mamnoe")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                    case"9":
                        Q9=input("vazife asli ayne hay khodro? (1.zibaei    2.didan atraf va posht khodro    3.tanzim sorat    4.roshan kardan cheragh ha) :")
                        match Q9:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:didan atraf va posht khodro")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:didan atraf va posht khodro")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:didan atraf va posht khodro")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                    case"10":
                        Q10=input("hengam shenidan azhir ambulance che bayad kard? (1.afzayesh sorat    2.rah dadan be ambulance    3.harekat posht an    4.bi tavajohi) :")
                        match Q10:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:rah dadan be ambulance")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:rah dadan be ambulance")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:rah dadan be ambulance")
                                emtiaz.append(-2)
                                rotbe.append("ghalat")
                                continue
                    case _:
                        print("dorost entekhab kon")
                        continue
            case"2":
                a=sum(emtiaz)
                if a>=14:
                    print(f"tabrik,shoma ba nomre{a}ghabol shodid \n natije azmon shoma be shekl zir ast: \n {rotbe}")
                else:
                    print(f"shoma ba nomre{a}rad shodin \n natije azmon shoma be shekl zir ast: \n {rotbe}")
            case"3":
                break
            case _:
                print("dorost entekhab kon")
                continue
    break





                                



                            


