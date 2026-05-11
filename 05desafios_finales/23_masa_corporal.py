peso=float(input("Ingrese peso en kg: "))
estatura=float(input("Ingreese estatura en metros: "))
imc=peso/(estatura**2)
print(f"Tu IMC es: {imc:.2f}")

if imc<18.5:
    print("Bajo peso")
elif 18.5<=imc < 25:
    print("Normal")
else:
    print("Sobre peso")