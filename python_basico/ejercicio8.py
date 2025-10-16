invitados = ["juan", "jose", "angello", "fernando"]
nombre= input("digite nombre a buscar: ")
if nombre in invitados:
    print(f"{nombre} esta invitado(a) a la fiesta")
else:
    print(f"{nombre} no esta invitado(a) la fiesta")
