# Atividade 10 – Conversão de Unidades
# Peça ao usuário um valor em metros.
# Converta e mostre o resultado em centímetros e milímetros.

altura = float(input("Qual a sua altura em metros? "))
cm = (altura * 100)
mm = (altura * 1000)
print("Sua altura em centímetros é:", cm, "e em milímetros é:", mm)