



cart=5000000
shomare_cart_jadid=1234
cart_jadid=0


while True:
    print("welcome")   
    while True:
        menu_bank=input("1.moshahede-mojodi   2.variz   3.bardasht   4.enteghal   5.exit :")
        match menu_bank:
 
            case"1":
                print(cart)
                continue
            case"2":
                variz=int(input("mablagh ra be m vared konid :"))
                cart+=variz
                print(f"mablagh{variz} be hesab shoma variz shod.\n mojodi feali brabar ba:{cart}")
                continue
            case"3":
                bardasht=int(input("mablagh ra be m vared konid :"))
                if bardasht>cart:
                    print("mojodi kafi nemibashad.")
                    continue
                else:
                    cart-=bardasht
                    print(f"mablagh{bardasht} az hesab shoma casr shod.\n mojodi feali brabar ba:{cart}")
                    continue
            case"4":
                shomare_cart=int(input("shomare cart 4 raghami ra vared konid :"))
                if shomare_cart!=1234:
                    print("shomare cart eshtebah ast")
                    continue
                else:
                    if shomare_cart==shomare_cart_jadid:
                        mablagh=int(input("mablagh ra be m vared konid :"))
                        if mablagh>cart:
                            print("mojodi nakafi")
                            continue
                        else:
                            cart-=mablagh 
                            cart_jadid+=mablagh
                            print(f"enteghal ba movafaghiat anjam shod.\n mojodi feali cart khod barabar ba:{cart}\n va mojodi cart moghabel barabar ba:{cart_jadid} mibashad")
                            continue
            case"5":
                break
            case _:
                print("dorost entekhab kon")
                continue
            
            
    break
                                               
                
                                               
                
