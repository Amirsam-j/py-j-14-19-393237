



from entekhab_tabaghe import f1, f10, f2, f3, f4, f5, f6, f7, f8, f9
from namyeah_tabaghe_feli import tabaghe_feli
from tabaghe0 import f0
from tedad_harakat import t_h


while True:
    print("welcome")
    while True:
        menu_asansor=input("1.entekhab tabaghe    2.namayesh tabaghe feli    3.tabaghe 0    4.tedad harakat    5.exit :")
        match menu_asansor:
            case"1":
                menu_asansor_tabaghat=int(input("kodom tabaghe mikhay beri? (bein 1 ta 10) :"))
                match menu_asansor_tabaghat:
                    case 1:
                        f1(choice_f=menu_asansor_tabaghat)
                    case 2:
                       f2(choice_f=menu_asansor_tabaghat) 
                    case 3:
                        f3(choice_f=menu_asansor_tabaghat)
                    case 4:
                        f4(choice_f=menu_asansor_tabaghat)
                    case 5:
                        f5(choice_f=menu_asansor_tabaghat)
                    case 6:
                        f6(choice_f=menu_asansor_tabaghat)
                    case 7:
                        f7(choice_f=menu_asansor_tabaghat)
                    case 8:
                        f8(choice_f=menu_asansor_tabaghat)
                    case 9:
                        f9(choice_f=menu_asansor_tabaghat)
                    case 10:
                        f10(choice_f=menu_asansor_tabaghat)
                    case _:
                        print("bein 1 ta 10 varek kon!!")
                        continue

            case"2":
                tabaghe_feli()

            case"3":
                f0()
            case"4":
                t_h()
            case"5":
                break
            case _:
                print("dorost entekhab kon")
                continue
    break