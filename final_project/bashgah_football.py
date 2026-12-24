



import random 
barcelona=["J.Garcia","J.Kounde","P.Cubarsi","E.Garcia","G.Martin","Rodri","F.Lopez","D.Olmo","K.Adeymi","Raphinha","A.Gordon"]
overalls=[84,86,85,86,84,87,85,85,81,88,84]
realmadrid=["T.Courtois","D.Carvajal","A.Rudiger","E.Militao","F.Mendy","F.Valverde","J.Bllingham","E.Camavinga","V.Junior","K.Mbappe","Rodrygo"]
my_team=["barcelona"]
teams=["realmadrid","manchestercity","liverpool","arsenal","bayern","PSG","inter","ACmilan"]
formation=[]
matches=[]



while True:
    print("welcome to the fc barcelona")
    while True:
        menu_bashgah_football=input("1.entekhab_tarkib    2.namayesh_tarkib    3.taghir_tarkib    4.mosabeghat    5.gharardad    6.tamrin    7.exit :")
        match menu_bashgah_football:
            case"1":
                menu_bashgah_football_tarkib=input("tarkib khod ra entekhab konid:  1)4-4-2    2)4-3-3    3)3-5-2    4)exit")
                match menu_bashgah_football_tarkib:
                    case"1":
                        formation_442="""
                              raphinha    adeymi

                        gordon    fermi    olmo    rodri

                        martin    cubarsi  erik    kounde

                                      j.garcia"""
                        formation.append("tarkib 4_4_2 ast")
                        print(f"tarkib shoma be shekl zir ast: \n {formation_442}")
                        continue
                    case"2":
                        formation_433="""
                            gordon    raphinha    adeymi
                            
                                fermin  rodri  olmo
                                
                            martin  cubarsi  erik  kounde

                                      j.garcia"""
                        formation.append("tarkib 4_3_3 ast")
                        print(f"tarkib shoma be shekl zir ast: \n {formation_433}")
                        continue
                    case"3":
                        formation_352="""
                            raphinha        adeymi
                        
                        gordon  fermin  rodri  olmo  kounde

                             martin  cubarsi  eric
                             
                                    j.garcia"""
                        formation.append("tarkib 3_5_2 ast")
                        print(f"tarkib shoma be shekl zir ast: \n {formation_352}")
                        continue
                    case"4":
                        continue
            case"2":
                if "tarkib 4_4_2 ast" in formation:
                    print(formation_442)
                    continue
                elif "tarkib 4_4_3 ast" in formation:
                    print(formation_433)
                    continue
                else:
                    print(formation_352)
                    continue
            case"3":
                formation=[]
                menu_bashgah_football_tarkib=input("tarkib khod ra entekhab konid:  1)4-4-2    2)4-3-3    3)3-5-2    4)exit")
                match menu_bashgah_football_tarkib:
                    case"1":
                        formation_442="""
                              raphinha    adeymi
                
                        gordon    fermi    olmo    rodri
                
                        martin    cubarsi  erik    kounde
                
                                      j.garcia"""
                        formation.append("tarkib 4_4_2 ast")
                        print(f"tarkib shoma be shekl zir ast: \n {formation_442}")
                        continue
                    case"2":
                        formation_433="""
                            gordon    raphinha    adeymi
                            
                                fermin  rodri  olmo
                                
                            martin  cubarsi  erik  kounde
                
                                      j.garcia"""
                        formation.append("tarkib 4_3_3 ast")
                        print(f"tarkib shoma be shekl zir ast: \n {formation_433}")
                        continue
                    case"3":
                        formation_352="""
                            raphinha        adeymi
                        
                        gordon  fermin  rodri  olmo  kounde
                
                             martin  cubarsi  eric
                             
                                    j.garcia"""
                        formation.append("tarkib 3_5_2 ast")
                        print(f"tarkib shoma be shekl zir ast: \n {formation_352}")
                        continue
                    case"4":
                        continue
            case"4":
                for i in range(4):
                    a=random.choice(my_team)
                    b=random.choice(teams)
                    print(a)
                    print(b)
                    print("*"*50)
                    matches.append(a)
                    matches.append(b)
                    print(matches)
                    print("*"*50)
                continue
            case"5":
                gharardad=input("che kasi ro az team realmadrid mikhay? :")
                if gharardad in realmadrid:
                    gharardad2=input("che kasi ro az team khodet mikhay bedi be team realmadrid? :")
                    if gharardad2 in barcelona:
                        realmadrid.remove(gharardad)
                        barcelona.append(gharardad)
                        barcelona.remove(gharardad2)
                        realmadrid.append(gharardad2)
                        print(f"bazikon ha ba movafaghiat ja be ja shodand \n barca: {barcelona} \n real: {realmadrid}")
                        continue
                    else:
                        print(f"barca hamchin bazikoni nadare \n bazikon haye barca: {barcelona}")
                        continue
                else:
                    print(f"real hamchin bazikoni nadare \n bazikon haye real: {realmadrid}")
                    continue
            case"6":
                print(f"overall feli bazikon ha: {overalls}")
                for i in range(len(overalls)):
                    overalls[i]+=0.5
                    #in ravesh for ro ba AI neveshtam
                print(f"tamrin ba movafaghiat anjam shod \n bazikon hat ghavi shodan.overall bazikona be {overalls} taghir kard")
                continue
            case"7":
                break
    break








                        
