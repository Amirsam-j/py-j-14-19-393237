




from os import system

data=["senjab","09121111111","0152345896","1452637895","senjab2491","usr2491"]
list_info=[]


while True:
    print("welcome")
    while True:
        name=input("name ro bezan khare :")
        if name=="" or name.isspace()==True or name.isdigit()==True:
            system("cls")
            print("chert nazan")
            continue

        else:
            print("ok")
            list_info.append(name)
            while True:
                phone=input("shomare ra bezan :")
                if phone.startswith("09")!=True or len(phone)!=11 or phone.isalpha()==True:
                    system("cls")
                    print("chert nazan")
                    continue
                
                else:
                    print("ok")
                    list_info.append(phone)
                    while True:
                        kod_melli=input("kod mellito bezan :")
                        if kod_melli.isalpha()==True or len(kod_melli)!=10:
                            system("cls")
                            print("chert nazan")
                            continue
                        else:
                            print("ok")
                            list_info.append(kod_melli)
                            while True:
                                kod_posti=input("kod posti ro bezan :")
                                if len(kod_posti)!=10:
                                    system("cls")
                                    print("chert nazan")
                                    continue
                                else:
                                    print("ok")
                                    list_info.append(kod_posti)
                                    while True:
                                        user_name=input("user name ro bezan :")
                                        if user_name.isdigit()==True and user_name.isspace()==True and user_name=="":
                                            print("eshtebahe")
                                            continue
                                        else:
                                            print("ok")
                                            list_info.append(user_name)
                                            while True:
                                                password=input("password ro bezan :")
                                                if user_name.isspace()==True and user_name=="":
                                                        print("eshtebahe")
                                                        continue
                                                else:
                                                    print("ok")
                                                    list_info.append(user_name)
                                                   
                                                    print(list_info)
                                                    data.append(list_info)
                                                    print("*"*30)
                                                    print(data)
                                                    break
                                            break
                                    break
                            break
                    break
            break
    break

            




