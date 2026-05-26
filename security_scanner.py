#!/usr/bin/env python3
import os
import hashlib

def scan_directory(path="."):
    print(f"Iniciando escaneo de seguridad en: {path}")
    for root, dirs, files in os.walk(path):
        for file in files:
            filepath = os.path.join(root, file)
            print(f"Archivo: {file}")

if __name__ == "__main__":
    scan_directory()
