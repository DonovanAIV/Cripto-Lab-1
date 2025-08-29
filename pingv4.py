#!/usr/bin/env python3
import sys
import time
import os
from scapy.all import IP, ICMP, send

def main():
    if len(sys.argv) != 2:
        print(f"Uso: sudo python3 {sys.argv[0]} \"mensaje a enviar\"")
        sys.exit(1)

    mensaje = sys.argv[1]
    destino = "8.8.8.8"  # o la IP que quieras usar

    # Parámetros coherentes
    ip_id = int(time.time()) & 0xFFFF   # identificación basada en timestamp
    icmp_id = os.getpid() & 0xFFFF      # id de ICMP (constante para todo el envío)
    seq = 1                             # número de secuencia inicial

    # Payload fijo para simular ping real
    payload_fijo = b"\x08\x00\xf7\xff\x00\x01\x00\x01"  # 8 bytes
    payload_extra = bytes(range(0x10, 0x37))           # desde 0x10 a 0x37

    for char in mensaje:
        # construir payload: fijo + caracter + extra
        payload = payload_fijo + char.encode() + payload_extra

        paquete = IP(dst=destino, id=ip_id)/ICMP(type=8, id=icmp_id, seq=seq)/payload
        send(paquete, verbose=0)

        print("sent 1 packet")

        seq += 1
        ip_id += 1     # mantener identificación coherente
        time.sleep(0.2)  # pequeño delay para simular ping real

if __name__ == "__main__":
    main()