c=float(input("Total de la compra"))
if  c>100:
    t=c*0.90
    print(f"descuento aplicado. El total es: {t} Bs")
else:
    print(f"precio normal. total es :{c} bs")