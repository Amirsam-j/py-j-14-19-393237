



import etelaat

def bardashte(bardashte:int):
    if bardashte>etelaat.cart:
        print("mojodi kafi nemibashad.")
    else:
        etelaat.cart-=bardashte
        print(f"mablagh{bardashte} az hesab shoma casr shod.\n mojodi feali brabar ba:{etelaat.cart}")
