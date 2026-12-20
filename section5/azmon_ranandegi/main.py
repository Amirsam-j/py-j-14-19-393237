





from natije import res
from soalat import Question1, Question10, Question2, Question3, Question4, Question5, Question6, Question7, Question8, Question9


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
                        Question1(q1=Q1)
                    case"2":
                        Q2=input("hokm estefade az kamarband emeni dar hengam ranandegi? (1.ekhtiari    2.faghat dar jadde    3.elzami    4.faghat baray afrad taze kar) :")
                        Question2(q2=Q2)
                    case"3":
                        Q3=input("mafhom tablo STOP? (1.kahesh sorat    2.tavaghof kamel    3.park mamnoe    4.sebghat azad) :")
                        Question3(q3=Q3)
                    case"4":
                        Q4=input("hengam nazdik shodan be khat aber piade che bayad kard? (1.afzayesh sorat    2.bogh zadan    3.kahesh sorat    4.sebghat gereftan) :")
                        Question4(q4=Q4)
                    case"5":
                        Q5=input("koja sebghat mamnoe ast? (1.jade mostaghim    2.pich ha ba did mahdod    3.bozorg rah    4.masir khalvat) :")
                        Question5(q5=Q5)
                    case"6":
                        Q6=input("fasele ba khodro jelo dar havay barani? (1.bishtar shavad    2.kamtar shavad    3.sabet bemanad    4.mohem nist) :")
                        Question6(q6=Q6)
                    case"7":
                        Q7=input("cheragh zard be che mana ast? (1.amade tavaghof bashid    2.harakat sarie tar    3.park konid    4.obor azad ast) :")
                        Question7(q7=Q7)
                    case"8":
                        Q8=input("hokm ranandegi pas az masti? (1.mojaz ast    2.faghat dar shab mamnoe ast    3.mamnoe    4.mojaz dar masir kotah) :")
                        Question8(q8=Q8)
                    case"9":
                        Q9=input("vazife asli ayne hay khodro? (1.zibaei    2.didan atraf va posht khodro    3.tanzim sorat    4.roshan kardan cheragh ha) :")
                        Question9(q9=Q9)
                    case"10":
                        Q10=input("hengam shenidan azhir ambulance che bayad kard? (1.afzayesh sorat    2.rah dadan be ambulance    3.harekat posht an    4.bi tavajohi) :")
                        Question10(q10=Q10)
                    case _:
                        print("dorost entekhab kon")
                        continue
            case"2":
                res()
            case"3":
                break
            case _:
                print("dorost entekhab kon")
                continue
    break





                                



                            


