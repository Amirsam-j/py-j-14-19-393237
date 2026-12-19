



total=0
vazeiat_masraf=[]

while True:
    print("welcome")
    while True:
        menu_masraf_bargh=input("1.sabt_masraf_bargh    2.hazine    3.vazeiat_masraf    4.exit :")
        match menu_masraf_bargh:
            case"1":
                menu_sabt_masraf_bargh=int(input("dar 2 mah akhir chand kw bargh masraf kardi? :"))
                if menu_sabt_masraf_bargh<100:
                    print("ghabz bargh shoma moadel 500t ast")
                    total+=500
                    continue
                elif 100<=menu_sabt_masraf_bargh<300:
                    print("ghabz bargh shoma moadel 1000t ast")
                    total+=1000
                    continue
                else:
                    print("ghabz bargh shoma moadel 1500t ast")
                    total+=1500
                    continue
            case"2":
                print(f"ghabz masrf bargh shoma dar 2 mah akhir barabar ast ba:{total} ")
                continue
            case"3":
                if menu_sabt_masraf_bargh<100:
                    print("shoma jozve moshtarakan kam masrf bodid")
                    vazeiat_masraf.append("kam masraf")
                    continue
                elif 100<=menu_sabt_masraf_bargh<300:
                    print("shoma jozve moshtarakan adi bodid")
                    vazeiat_masraf.append("adi")
                    continue
                else:
                    print("shoma jozve moshtarakan por masraf bodid")
                    vazeiat_masraf.append("por masraf")
                    continue
            case"4":
                break
            case _:
                print("dorost entekhab kon")
                continue

    break

                    

                    