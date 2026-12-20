




from natije import res
from reset import reset0
from soalat import Question1, Question10, Question11, Question12, Question13, Question14, Question15, Question2, Question3, Question4, Question5, Question6, Question7, Question8, Question9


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
                        Question1(q1=Q1)
                    case"2":
                        Q2=input("2*8=? (1.14    2.15    3.16    4.17) :")
                        Question2(q2=Q2)
                    case"3":
                        Q3=input("vazife asli bank? (1.amozesh    2.negahdari pol    3.darman    4.keshavarzi) :")
                        Question3(q3=Q3)
                    case"4":
                        Q4=input("kodam vasile ertebati ast? (1.miz    2.sandali    3.mobile    4.komod) :")
                        Question4(q4=Q4)
                    case"5":
                        Q5=input("tedad roz haye hafte? (1.6    2.7    3.8    4.9) :")
                        Question5(q5=Q5)
                    case"6":
                        Q6=input("paytakhat france? (1.paris    2.rom    3.london    4.berlin) :")
                        Question6(q6=Q6)
                    case"7":
                        Q7=input("kodam felez ast? (1.ahahn    2.chob    3.pelastik    4.plastik) :")
                        Question7(q7=Q7)
                    case"8":
                        Q8=input("20/4=? (1.3    2.4    3.5    4.6) :")
                        Question8(q8=Q8)
                    case"9":
                        Q9=input("kodam braye neveshtan ast? (1.livan    2.medad    3.boshghab    4.ghashogh) :")
                        Question9(q9=Q9)
                    case"10":
                        Q10=input("rang parcham iran? (1.ghermez     2.ghermez,sefid,sabz    3.sefid    4.sabz) :")
                        Question10(q10=Q10)
                    case"11":
                        Q11=input("kodam fasl garm ast? (1.zemestan    2.tabestan    3.paeez    4.bahar) :")
                        Question11(q11=Q11)
                    case"12":
                        Q12=input("1h chand daghighe ast? (1.45    2.55    3.60    4.50) :")
                        Question12(q12=Q12)
                    case"13":
                        Q13=input("vazife atash neshan? (1.amozesh    2.khamosh kardan atash    3.darman    4.ranandegi) :")
                        Question13(q13=Q13)
                    case"14":
                        Q14=input("kodam system amel computer ast? (1.google    2.telegram    3.windows    4.whatsapp) :")
                        Question14(q14=Q14)
                    case"15":
                        Q15=input("20*10=? (1.20    2.200    3.2000    4.20000) :")
                        Question15(q15=Q15)
                    case _:
                        print("dorost entekhab kon")
                        continue
            case"2":
                res()
            case"3":
                reset0()
            case"4":
                break
            case _:
                print("dorost entekhab kon")
                continue
    break
                        
                        
                        
                        
                        
                        
                        
                        
                        
                        
                        
                        
                        