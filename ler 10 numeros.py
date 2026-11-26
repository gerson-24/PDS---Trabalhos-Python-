import os
os.system("cls")  # limpar o ecra

# Ler 4 numeros e calcular a media
soma=0
for i in range(1,5):
    numero = int(input(f"introduza o {i}º numero: "))
    soma+=numero 

    media = soma / 4 
    print(media) 