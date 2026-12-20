





 
from bardasht import bardashte
from enteghal import transfer
from moshahede_mojodi import mojodi
from variz import varizi


while True:
    print("welcome")   
    while True:
        menu_bank=input("1.moshahede-mojodi   2.variz   3.bardasht   4.enteghal   5.exit :")
        match menu_bank:
 
            case"1":
                mojodi()
            case"2":
                variz=int(input("mablagh ra be m vared konid :"))
                varizi(varizi=variz)
            case"3":
                bardasht=int(input("mablagh ra be m vared konid :"))
                bardashte(bardashte=bardasht)
            case"4":
                shomare_cart=int(input("shomare cart 4 raghami ra vared konid :"))
                transfer(id_cart=shomare_cart)
            case"5":
                break
            case _:
                print("dorost entekhab kon")
                continue
            
    break
                                               
                