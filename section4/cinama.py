



tedad_blit_adi_kharidari_shode=[]
tedad_blit_VIP_kharidari_shode=[]
total=0

while True:
    print("welcome")
    while True:
        menu_cinama=input("1.kharid_bilit_adi    2.kharid_bilit_VIP    3.takhfif    4.factor    5.exit :")
        match menu_cinama:
            case"1":
                tedad_blit_adi=int(input("chand ta blit mikhay? :"))
                gheimat_blit_adi=tedad_blit_adi*100
                tedad_blit_adi_kharidari_shode.append(tedad_blit_adi)
                total+=gheimat_blit_adi
                a=sum(tedad_blit_adi_kharidari_shode)
                if a>=5:
                    print("kharid ba movafaghiat anjam shod \n shoma mashmol 15% takhfif shodid \n baray eemal takhfif be menu takhfif beravid")
                    print(f"gheimat bdone takhfi:{gheimat_blit_adi}")
                    continue
                else:
                    print(f"kharid ba movafaghiat anjam shod")
                    continue
            case"2":
                tedad_blit_VIP=int(input("chand ta blit mikhay? :"))
                gheimat_blit_VIP=tedad_blit_VIP*200
                tedad_blit_VIP_kharidari_shode.append(tedad_blit_VIP)
                total+=gheimat_blit_VIP
                b=sum(tedad_blit_VIP_kharidari_shode)
                if b>=5:
                    print("kharid ba movafaghiat anjam shod \n shoma mashmol 15% takhfif shodid \n baray eemal takhfif be menu takhfif beravid")
                    print(f"gheimat bdone takhfi:{gheimat_blit_VIP}")
                    continue
                else:
                    print(f"kharid ba movafaghiat anjam shod")
                    continue
            case"3":
                if a>=5 or b>=5:
                    takhfif=total*(85/100)
                    print(f"mablagh factor shoma barabar ast ba:{takhfif}")
            case"4":
                if a>=5 or b>=5:
                    print(f"mablagh factor shoma barabar ast ba:{takhfif}")
                else:
                    print(f"mablagh factor shoma barabar ast ba:{total}")

            case"5":
                break
            case _:
                print("dorost entekhab kon")
                continue
    break
            



                

