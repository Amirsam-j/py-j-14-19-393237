





from factor import bill
from kharid_bilit_VIP import blit_VIP
from kharid_blit_adi import blit_normal
from takhfiff import eemal_takhfif


while True:
    print("welcome")
    while True:
        menu_cinama=input("1.kharid_bilit_adi    2.kharid_bilit_VIP    3.takhfif    4.factor    5.exit :")
        match menu_cinama:
            case"1":
                tedad_blit_adi=int(input("chand ta blit mikhay? :"))
                blit_normal(tedad_blit_normal=tedad_blit_adi)
                
            case"2":
                tedad_blit_VIP=int(input("chand ta blit mikhay? :"))
                blit_VIP(tedad_blit_vip=tedad_blit_VIP)
            case"3":
                eemal_takhfif()
            case"4":
                bill()
            case"5":
                break
            case _:
                print("dorost entekhab kon")
                continue
    break
            



                

