def cifrar_cesar(texto, shift):
    
    resultado = ""

    for caracter in texto:
        if caracter.isalpha():  # Verifica si el caracter es una letra
            ascii_offset = 65 if caracter.isupper() else 97  # Ajuste según mayúscula o minúscula
            resultado += chr((ord(caracter) - ascii_offset + shift) % 26 + ascii_offset)
        else:
            resultado += caracter  # Mantiene caracteres no alfabéticos sin cambio

    return resultado


def descifrar_cesar(texto, shift):
    
    return cifrar_cesar(texto, -shift)


# Ejemplo de uso
mensaje = "Ciberseguridad"
shift = 3  # Número de posiciones a desplazar

cifrado = cifrar_cesar(mensaje, shift)
print(f"Texto cifrado: {cifrado}")

descifrado = descifrar_cesar(cifrado, shift)
print(f"Texto descifrado: {descifrado}")