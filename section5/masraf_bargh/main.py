




from hazine import bill
from sabt_masraf_brgh import masraf_bargh
from vazeiat_masraf import vazeiat

while True:
    print("welcome")
    while True:
        menu_masraf_bargh=input("1.sabt_masraf_bargh    2.hazine    3.vazeiat_masraf    4.exit :")
        match menu_masraf_bargh:
            case"1":
                menu_sabt_masraf_bargh=int(input("dar 2 mah akhir chand kw bargh masraf kardi? :"))
                masraf_bargh(sabt_masraf_bargh=menu_sabt_masraf_bargh)
            case"2":
                bill()
            case"3":
                vazeiat()
            case"4":
                break
            case _:
                print("dorost entekhab kon")
                continue

    break

                    

                    