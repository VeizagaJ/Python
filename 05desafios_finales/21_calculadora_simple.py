a=float(input("Ingrese primer numero: "))
b=float(input("Ingrese segundo numero: "))
op=input("operacion(+,-,*,/) ")
if op== "+":
    print(f"Resulado: {a+b}")
elif op=="-":
    print (f"Resultado: {a-b}")
elif op=="*":
    print (f"Resultado: {a*b}")
elif op=="/":
    if b!=0:
        print(f"Resultado: {a/b}")
    else:
        print("Error: No se puede dividir entre cero.")
else:print("Operacion valida")