







emtiaz=[]
rotbe=[]
while True:
    print("welcome")
    while True:
        menu_azmon_estekhdami=input("1.start    2.natije    3.restart    4.exit :")
        match menu_azmon_estekhdami:
            case"1":
                menu_azmon_estekhdami_start=input("1.Q1    2.Q2    3.Q3    4.Q4    5.Q5    6.Q6    7.Q7    8.Q8    9.Q9    10.Q10    11.Q11    12.Q12    13.Q13    14.Q14    15.Q15 :")
                match menu_azmon_estekhdami_start:
                    case"1":
                        Q1=input("paytakht iran? (1.shiraz    2.tehran    3.tabriz    4.mashhad) :")
                        match Q1:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:tehran")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                        
                            case"3":
                                print("javab eshtebah ast , gozine dorost:tehran ")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:tehran")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"2":
                        Q2=input("2*8=? (1.14    2.15    3.16    4.17) :")
                        match Q2:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:16")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"1":
                                print("javab eshtebah ast , gozine dorost:16")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:16")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"3":
                        Q3=input("vazife asli bank? (1.amozesh    2.negahdari pol    3.darman    4.keshavarzi) :")
                        match Q3:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:negahdari pol")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:negahdari pol")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:negahdari pol")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"4":
                        Q4=input("kodam vasile ertebati ast? (1.miz    2.sandali    3.mobile    4.komod) :")
                        match Q4:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:mobile")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab eshtebah ast , gozine dorost:mobile")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:mobile")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"5":
                        Q5=input("tedad roz haye hafte? (1.6    2.7    3.8    4.9) :")
                        match Q5:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:7")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:7")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:7")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"6":
                        Q6=input("paytakhat france? (1.paris    2.rom    3.london    4.berlin) :")
                        match Q6:
                            case"1":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"2":
                                print("javab eshtebah ast , gozine dorost:paris")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:paris")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:paris")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"7":
                        Q7=input("kodam felez ast? (1.ahahn    2.chob    3.pelastik    4.plastik) :")
                        match Q7:
                            case"1":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"2":
                                print("javab eshtebah ast , gozine dorost:ahahn")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:ahahn")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:ahahn")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"8":
                        Q8=input("20/4=? (1.3    2.4    3.5    4.6) :")
                        match Q8:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:5")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab eshtebah ast , gozine dorost:5")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:5")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"9":
                        Q9=input("kodam braye neveshtan ast? (1.livan    2.medad    3.boshghab    4.ghashogh) :")
                        match Q9:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:medad")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:medad")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:medad")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"10":
                        Q10=input("rang parcham iran? (1.ghermez     2.ghermez,sefid,sabz    3.sefid    4.sabz) :")
                        match Q10:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:ghermez,sefid,sabz")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:ghermez,sefid,sabz")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:ghermez,sefid,sabz")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"11":
                        Q11=input("kodam fasl garm ast? (1.zemestan    2.tabestan    3.paeez    4.bahar) :")
                        match Q11:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:tabestan")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            
                            case"3":
                                print("javab eshtebah ast , gozine dorost:tabestan ")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:tabestan")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"12":
                        Q12=input("1h chand daghighe ast? (1.45    2.55    3.60    4.50) :")
                        match Q12:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:60")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"1":
                                print("javab eshtebah ast , gozine dorost:60")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:60")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"13":
                        Q13=input("vazife atash neshan? (1.amozesh    2.khamosh kardan atash    3.darman    4.ranandegi) :")
                        match Q13:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:khamosh kardan atash")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:khamosh kardan atash")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:khamosh kardan atash")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"14":
                        Q14=input("kodam system amel computer ast? (1.google    2.telegram    3.windows    4.whatsapp) :")
                        match Q14:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:windows")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab eshtebah ast , gozine dorost:windows")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"3":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:windows")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case"15":
                        Q15=input("20*10=? (1.20    2.200    3.2000    4.20000) :")
                        match Q15:
                            case"1":
                                print("javab eshtebah ast , gozine dorost:200")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"2":
                                print("javab doroste")
                                emtiaz.append(+2)
                                rotbe.append("dorost")
                                continue
                            case"3":
                                print("javab eshtebah ast , gozine dorost:200")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                            case"4":
                                print("javab eshtebah ast , gozine dorost:200")
                                emtiaz.append(-1)
                                rotbe.append("ghalat")
                                continue
                    case _:
                        print("dorost entekhab kon")
                        continue
            case"2":
                a=sum(emtiaz)
                if a>=20:
                    print(f"tabrik,shoma ba nomre: {a} ghabol shodid \n natije azmon shoma be shekl zir ast: \n {rotbe}")
                elif 15<=a<20:
                    print(f"emtiaz shoma ba nomre: {a} niazmand barresi ast \n natije azmon shoma be shekl zir ast: \n {rotbe}")
                else:
                    print(f"shoma ba nomre: {a} rad shodin \n natije azmon shoma be shekl zir ast: \n {rotbe}")
            case"3":
                emtiaz=[]
                rotbe=[]
                print("rotbe va emtiaz ba movafaghiat reset shod")
                
            case"4":
                break
            case _:
                print("dorost entekhab kon")
                continue
    break
                        
                        
                        
                        
                        
                        
                        
                        
                        
                        
                        
                        
                         