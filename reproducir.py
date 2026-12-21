#!/usr/bin/env python3
"""Reproduce frequencywords/es_words_50k.txt desde el archivo original de FrequencyWords.

Uso:  python3 reproducir.py es_50k.txt salida.txt
Origen: https://raw.githubusercontent.com/hermitdave/FrequencyWords/525f9b560de45753a5ea01069454e72e9aa541c6/content/2018/es/es_50k.txt
"""
import hashlib, sys

SHA_ORIGEN = "dcff3ad4316192f4dc4ff7d26e637c6ff314ef1ca0f3f720c5649018a71056c0"
SHA_LISTA = "e569f1a0b9882d049e1fb288aa645c989a48601d0562818d83623ef526ecf020"

if len(sys.argv) != 3:
    sys.exit(__doc__)
origen = open(sys.argv[1], "rb").read()
if hashlib.sha256(origen).hexdigest() != SHA_ORIGEN:
    sys.exit("El archivo de origen no es el es_50k.txt indicado")
palabras = set()
for linea in origen.decode("utf-8").splitlines():
    partes = linea.split()
    if partes and len(partes[0]) >= 2 and all(c.isalpha() for c in partes[0]):  # 1) sin frecuencia  2) solo letras, 2 o mas
        palabras.add(partes[0])
salida = ("\n".join(sorted(palabras)) + "\n").encode("utf-8")              # 3) orden por codigo Unicode, fin de linea LF
if hashlib.sha256(salida).hexdigest() != SHA_LISTA:
    sys.exit("La lista generada no coincide con es_words_50k.txt")
open(sys.argv[2], "wb").write(salida)
print("OK:", len(palabras), "palabras")
