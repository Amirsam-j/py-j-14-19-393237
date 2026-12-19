


tabaghe=0
harakat=0

while True:
    print("welcome")
    while True:
        menu_asansor=input("1.entekhab tabaghe    2.namayesh tabaghe feli    3.tabaghe 0    4.tedad harakat    5.exit :")
        match menu_asansor:
            case"1":
                menu_asansor_tabaghat=int(input("kodom tabaghe mikhay beri? (bein 1 ta 10) :"))
                match menu_asansor_tabaghat:
                    case 1:
                        tabaghe+=1
                        harakat+=1
                        print("shoma dar tabagh 1 hastid")
                        continue
                    case 2:
                        menu_asansor_tabaghat-=tabaghe
                        harakat+=menu_asansor_tabaghat
                        tabaghe+=menu_asansor_tabaghat
                        print("shoma dar tabagh 2 hastid")
                        continue
                    case 3:
                        menu_asansor_tabaghat-=tabaghe
                        harakat+=menu_asansor_tabaghat
                        tabaghe+=menu_asansor_tabaghat
                        print("shoma dar tabagh 3 hastid")
                        continue
                    case 4:
                        menu_asansor_tabaghat-=tabaghe
                        harakat+=menu_asansor_tabaghat
                        tabaghe+=menu_asansor_tabaghat
                        print("shoma dar tabagh 4 hastid")
                        continue
                    case 5:
                        menu_asansor_tabaghat-=tabaghe
                        harakat+=menu_asansor_tabaghat
                        tabaghe+=menu_asansor_tabaghat
                        print("shoma dar tabagh 5 hastid")
                        continue
                    case 6:
                        menu_asansor_tabaghat-=tabaghe
                        harakat+=menu_asansor_tabaghat
                        tabaghe+=menu_asansor_tabaghat
                        print("shoma dar tabagh 6 hastid")
                        continue
                    case 7:
                        menu_asansor_tabaghat-=tabaghe
                        harakat+=menu_asansor_tabaghat
                        tabaghe+=menu_asansor_tabaghat
                        print("shoma dar tabagh 7 hastid")
                        continue
                    case 8:
                        menu_asansor_tabaghat-=tabaghe
                        harakat+=menu_asansor_tabaghat
                        tabaghe+=menu_asansor_tabaghat
                        print("shoma dar tabagh 8 hastid")
                        continue
                    case 9:
                        menu_asansor_tabaghat-=tabaghe
                        harakat+=menu_asansor_tabaghat
                        tabaghe+=menu_asansor_tabaghat
                        print("shoma dar tabagh 9 hastid")
                        continue
                    case 10:
                        menu_asansor_tabaghat-=tabaghe
                        harakat+=menu_asansor_tabaghat
                        tabaghe+=menu_asansor_tabaghat
                        print("shoma dar tabagh 10 hastid")
                        continue
                    case _:
                        print("bein 1 ta 10 varek kon!!")
                        continue

            case"2":
                print(f"shoma dar tabaghe {tabaghe} hastid")

            case"3":
                tabaghe=0
                harakat=0
                print(f"shoma dar hal hazer dar tabaghe {tabaghe} hastid")
            case"4":
                print(f"tedad harakat barabar ast ba: {harakat}")
            case"5":
                break
            case _:
                print("dorost entekhab kon")
                continue
    break