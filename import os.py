import os 
os.system("cls") #limpar o ecrã do terminal (funciona no windows)


num1 = int(input("introduza o primeiro numero: "))
num2 = int(input("introduza o segundo numero: "))

if num1 > num2:
        print(f"o maior numero é: {num1}")
else:
         print(f"o maior numero é: {num2}")        