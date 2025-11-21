"""2. Ejercicios para el tipo de dato float (decimal)
Empresa: "AquaPure" — Purificadora de agua
Situación:
El laboratorio debe registrar la cantidad de litros purificados en distintos tanques.
Ejercicio:
Pide al usuario:
Litros purificados en el tanque A
 
 
Litros purificados en el tanque B
 
 
Objetivo:
Calcular la producción total con decimales.
"""
litros_tanque_A = input("Ingrese los litros purificados en el tanque A: ")
litros_tanque_A = float(litros_tanque_A)

litros_tanque_B = input("Ingrese los litros purificados en el tanque B: ")
litros_tanque_B = float(litros_tanque_B)

produccion_total = litros_tanque_A + litros_tanque_B
print("Producción total de litros purificados: =", produccion_total)