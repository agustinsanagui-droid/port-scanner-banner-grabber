# Port Scanner + Banner Grabber

## Descripción

Este proyecto consiste en una herramienta desarrollada en Python que permite escanear los puertos del 1 al 200 de una dirección IP específica. El programa detecta qué puertos están abiertos e intenta capturar el banner del servicio que se ejecuta en cada puerto abierto.

El objetivo es comprender el funcionamiento básico del escaneo de puertos y la obtención de información de servicios utilizando la librería socket en Python.

---

## Requisitos

- Python 3
- Librería estándar `socket` (incluida en Python)
- Probado en Kali Linux

---

## Funcionamiento del Script

1. Se crea un socket TCP utilizando la librería socket.
2. Se configura un timeout de 2 segundos para evitar bloqueos.
3. Se utiliza el método `connect_ex()` para verificar si el puerto está abierto.
4. Si el puerto está abierto, se intenta capturar el banner usando `recv(1024)`.
5. Los resultados se muestran claramente en la terminal.

El rango de escaneo es del puerto 1 al 200.

---

## Cómo Ejecutarlo

Primero ingresar a la carpeta del proyecto:

```bash
cd port-scanner-banner-grabber
# port-scanner-banner-grabber
# port-scanner-banner-grabber
