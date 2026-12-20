




from barresi_mojod_bodan import barresi
from dar_amad import salary
from forosh import sell
from gozaresh_rozane import daily_report
from mohasebe_hazine_tolid import hazine_tolid
from tolid import creat


while True:
    print("welcome")
    while True:
        mene_factory_system=input("1.tolid    2.forosh    3.barresi mojod bodan    4.mohasebe dar amad    5.mohasebe hazine tolid    6.gozaresh rozane    7.exit :")
        match mene_factory_system:
            case"1":
                tedad_tolid=int(input("chand ta mikhay besazi? :"))
                creat(creat=tedad_tolid)
            case"2":
                tedad_forosh=int(input("chand ta mikhay befroshi? :"))
                sell(sell=tedad_forosh)
            case"3":
                mojodi=int(input("chand ta mahsol dar anbar dari? :"))
                barresi(mojod_bodan=mojodi)
            case"4":
                salary()
            case"5":
                hazine_tolid()
            case"6":
                daily_report()
            case"7":
                break
            case _:
                print("dorost entekhab kon")
                continue
    break

