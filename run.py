"""Punto de entrada para ejecucion directa y empaquetado con PyInstaller.

Mantenerlo en la raiz garantiza que el paquete ``app`` sea importable tanto
en desarrollo como dentro del ejecutable.
"""
from app.main import run

if __name__ == "__main__":
    run()
