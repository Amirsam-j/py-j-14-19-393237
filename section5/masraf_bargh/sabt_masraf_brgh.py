



import etelaat

def masraf_bargh(sabt_masraf_bargh:int):
    etelaat.vazeiat+=sabt_masraf_bargh
    if sabt_masraf_bargh<100:
        print("ghabz bargh shoma moadel 500t ast")
        etelaat.total+=500
    elif 100<=sabt_masraf_bargh<300:
        print("ghabz bargh shoma moadel 1000t ast")
        etelaat.total+=1000
    else:
        print("ghabz bargh shoma moadel 1500t ast")
        etelaat.total+=1500
