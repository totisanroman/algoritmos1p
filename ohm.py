#este programa calcula la ley de ohm
print("Ley de Ohm")
print("Selecciona la opción:")
opcion = int(input("1 = voltaje, 2 = corriente, 3 = resistencia: "))
try:
    if opcion == 1:
        resistencia = float(input("Ingresa la resistencia (ohm): "))
        corriente = float(input("Ingresa la corriente (amperios): "))
        voltaje = resistencia * corriente
        print("El voltaje es:", voltaje, "voltios")
    elif opcion == 2:
        voltaje = float(input("Ingresa el voltaje (voltios): "))
        resistencia = float(input("Ingresa la resistencia (ohm): "))
        corriente = voltaje / resistencia
        print("La corriente es:", corriente, "amperios")
    elif opcion == 3:
        voltaje = float(input("Ingresa el voltaje (voltios): "))
        corriente = float(input("Ingresa la corriente (amperios): "))
        resistencia = voltaje / corriente
        print("La resistencia es:", resistencia, "ohmios")
    else:
        print("Opción no válida.")
except Exception as e:
    print("Error en los datos ingresados:", e)