while True:
    mail = input("Mail adresinizi giriniz: ")

    if "@" in mail and "." in mail:
        print("Geçerli mail adresi")
        break
    else:
        print("Hatalı mail, tekrar giriniz")
    
