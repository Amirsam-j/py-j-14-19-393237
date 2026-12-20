



import etelaat

def vazeiat():
    if etelaat.vazeiat<100:
        print("shoma jozve moshtarakan kam masrf bodid")
        etelaat.vazeiat_masraf.append("kam masraf")
    elif 100<=etelaat.vazeiat<300:
        print("shoma jozve moshtarakan adi bodid")
        etelaat.vazeiat_masraf.append("adi")
    else:
        print("shoma jozve moshtarakan por masraf bodid")
        etelaat.vazeiat_masraf.append("por masraf")
