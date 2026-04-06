def calcular_edad(edad,suma):
    if edad < 0:
        pass; 
    else:
        edad_final = edad + suma
    return edad_final

nombre_usuario = "Brayam"
edad_usuario = -1

edad_usuario_en_10_anios = calcular_edad(edad_usuario,10)
edad_usuario_en_20_anios = calcular_edad(edad_usuario,20)

print(f"El nombre del usuario es {nombre_usuario} y la edad es {edad_usuario}")

print(f"Hola, actualmente tienes {edad_usuario} años en 10 años tendras {edad_usuario_en_10_anios} y en 20 años tendras {edad_usuario_en_20_anios}")

