



import etelaat

def transfer(id_cart:int):
    if id_cart!=1234:
        print("shomare cart eshtebah ast")
    else:
        if id_cart==etelaat.shomare_cart_jadid:
            mablagh=int(input("mablagh ra be m vared konid :"))
            if mablagh>etelaat.cart:
                print("mojodi nakafi")
            else:
                etelaat.cart-=mablagh 
                etelaat.cart_jadid+=mablagh
                print(f"enteghal ba movafaghiat anjam shod.\n mojodi feali cart khod barabar ba:{etelaat.cart}\n va mojodi cart moghabel barabar ba:{etelaat.cart_jadid} mibashad")
