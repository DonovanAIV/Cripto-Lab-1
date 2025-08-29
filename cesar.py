import sys

def cifrar_cesar(texto, corrimiento):
    resultado = ""
    
    for char in texto:
        if char.isalpha():
            # Determinar el inicio de la letra (mayúscula o minúscula)
            inicio = 65 if char.isupper() else 97
            # Desplazar el carácter y asegurarse de que se mantenga dentro de los límites del alfabeto
            resultado += chr((ord(char) - inicio + corrimiento) % 26 + inicio)
        else:
            # Si no es una letra, añadirlo tal cual al resultado
            resultado += char

    return resultado

def main():
    # Verificar que haya 3 argumentos: el nombre del script, el texto y el corrimiento
    if len(sys.argv) != 3:
        print("Uso: python3 cesar.py <texto> <corrimiento>")
        sys.exit(1)

    # Obtener el texto y el corrimiento de los argumentos
    texto_a_cifrar = sys.argv[1]
    corrimiento = int(sys.argv[2])

    # Cifrar el texto
    texto_cifrado = cifrar_cesar(texto_a_cifrar, corrimiento)

    # Mostrar el texto cifrado
    print(f"Texto original: {texto_a_cifrar}")
    print(f"Texto cifrado: {texto_cifrado}")

if __name__ == "__main__":
    main()