"""
1. Ejercicios para el tipo de dato int (entero)
 
Empresa: "LogiExpress" — Empresa de envíos nacionales
Situación:
El departamento de operaciones necesita calcular la cantidad total de paquetes procesados en una jornada.
Ejercicio:
Pide al usuario ingresar:
Cantidad de paquetes enviados en la mañana
 
 
Cantidad de paquetes enviados en la tarde
 
 
Cantidad de paquetes enviados en la noche
 
 
Objetivo:
Suma los valores y muestra el total de paquetes procesados."""
""

cantidad_manana = input("Ingrese la cantidad de paquetes enviados en la mañana: ")
cantidad_manana = int(cantidad_manana)

cantidad_tarde = input("Ingrese la cantidad de paquetes enviados en la tarde: ")
cantidad_tarde = int(cantidad_tarde)

cantidad_noche = input("Ingrese la cantidad de paquetes enviados en la noche: ")
cantidad_noche = int(cantidad_noche)

total_paquetes = cantidad_manana + cantidad_tarde + cantidad_noche
print("Total de paquetes procesados en la jornada: =", total_paquetes)


