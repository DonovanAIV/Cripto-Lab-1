#!/usr/bin/env python3
import sys
from scapy.all import rdpcap, ICMP
from colorama import Fore, Style

def extraer_mensaje(pcap_file):
    """
    Extrae el mensaje de los paquetes ICMP en el pcapng.
    Asume que el caracter está en la posición después de los 8 bytes fijos de payload.
    """
    paquetes = rdpcap(pcap_file)
    chars = []

    for pkt in paquetes:
        if pkt.haslayer(ICMP) and pkt[ICMP].type == 8:  # Echo Request
            raw = bytes(pkt[ICMP].payload.load)
            if len(raw) > 8:  # aseguramos que tenga espacio para el caracter
                chars.append(chr(raw[8]))  # caracter en posición 8
    return "".join(chars)


def cesar_descifrar(texto, corrimiento):
    """
    Aplica un corrimiento César inverso (descifrado).
    """
    resultado = []
    for char in texto:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            resultado.append(chr((ord(char) - base - corrimiento) % 26 + base))
        else:
            resultado.append(char)
    return "".join(resultado)


def estimar_mas_probable(textos):
    """
    Heurística muy simple:
    devuelve el índice del texto que contiene más espacios y letras comunes en español.
    """
    puntuaciones = []
    comunes = "eaosnrlutd"
    for t in textos:
        score = sum(t.count(c) for c in comunes) + t.count(" ")
        puntuaciones.append(score)
    return puntuaciones.index(max(puntuaciones))


def main():
    if len(sys.argv) != 2:
        print(f"Uso: sudo python3 {sys.argv[0]} archivo.pcapng")
        sys.exit(1)

    pcap_file = sys.argv[1]
    mensaje = extraer_mensaje(pcap_file)

    print(f"\nMensaje interceptado (cifrado César): {mensaje}\n")
    posibles = [cesar_descifrar(mensaje, k) for k in range(26)]

    idx_mejor = estimar_mas_probable(posibles)

    for i, t in enumerate(posibles):
        if i == idx_mejor:
            print(Fore.GREEN + f"[{i}] {t}" + Style.RESET_ALL)
        else:
            print(f"[{i}] {t}")


if __name__ == "__main__":
    main()