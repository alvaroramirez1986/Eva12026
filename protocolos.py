while True:

    protocolo = input("Ingrese distancia administrativa: ")

    if protocolo == "20":
        print(f"Valor de distancia adminitsrativa {protocolo} corresponde a BGP.")
    elif protocolo == "90":
        print(f"Valor de distancia adminitsrativa {protocolo} corresponde a a EIGRP.")
    elif protocolo == "110":
        print(f"Valor de distancia adminitsrativa {protocolo} corresponde a a OSPF.")
    elif protocolo == "120":
        print(f"Valor de distancia adminitsrativa {protocolo} corresponde a a RIP.")
    else:
        print("Valor de distancia administrativa no existe. Intente con 20,90,110,120.")

    continuar = input("¿Desea ingresar otro valor? (si/no): ").strip().lower()
    if continuar == "no":
        print("Programa finalizado.")
        break