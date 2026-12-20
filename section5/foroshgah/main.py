





from mahsolat import doogh, milk, soda, yougert
from mojodi import inventory
from sabad_kharid import basket


while True:
    print("welcome")
    while True:
        menu_foroshgah=input("1.mahsolat    2.sabad_kharid    3.mojodi    4.exit :")
        match menu_foroshgah:
            case"1":
                menu_foroshgah_mahsolat=input("1.shir 50    2.dogh 40    3.mast 60    4.noshabe 50    5.exit :")
                match menu_foroshgah_mahsolat:
                    case"1":
                        tedad_shir=int(input("chand ta mikhay? :"))
                        milk(tedad_milk=tedad_shir)

                    case"2":
                        tedad_dogh=int(input("chand ta mikhay? :"))
                        doogh(tedad_doogh=tedad_dogh)
                    case"3":
                        tedad_mast=int(input("chand ta mikhay? :"))
                        yougert(tedad_yougert=tedad_mast)

                    case"4":
                        tedad_noshabe=int(input("chand ta mikhay? :"))
                        soda(tedad_soda=tedad_noshabe)
                    case"5":
                        break
                    case _:
                        print("dorost entekhab kon")
                        continue

            case"2":
                basket()
            case"3":
                inventory()
            case"4":
                break
            
            case _:
                print("dorost entekhab kon")
                continue

    break










        
