#!/usr/bin/env python3
"""
Script para descargar NIIF y NIC del MEF Perú usando URLs directas
"""

import requests
import os

# URLs del MEF Perú - patrón directo
MEF_NIIF_URLS = [
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_1_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_2_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_3_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_5_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_6_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_7_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_8_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_9_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_10_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_11_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_12_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_13_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_14_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_15_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_16_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_17_BV2024_IRACH.pdf",
]

MEF_NIC_URLS = [
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_1_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_2_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_7_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_8_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_10_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_12_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_16_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_19_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_20_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_21_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_23_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_24_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_26_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_27_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_28_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_29_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_32_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_33_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_34_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_36_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_37_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_38_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_40_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_41_BV2024_IRACH.pdf",
]

def download_pdf(url, destination_folder):
    """Descarga un PDF desde una URL y lo guarda en la carpeta de destino"""
    try:
        # Extraer el nombre del archivo de la URL
        filename = url.split('/')[-1]
        filepath = os.path.join(destination_folder, filename)

        # Si el archivo ya existe, saltar
        if os.path.exists(filepath):
            print(f"  [OK] Ya existe: {filename}")
            return True

        print(f"  Descargando: {filename}")

        # Headers para simular un navegador
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'application/pdf, application/x-pdf, application/octet-stream',
            'Accept-Language': 'es-ES,es;q=0.9,en;q=0.8',
        }

        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"  [OK] Descargado: {filename}")
        return True
    except Exception as e:
        print(f"  [ERROR] {filename}: {e}")
        return False

def main():
    # Directorio base del repositorio
    base_dir = r"C:\Users\octavio\OneDrive\Desktop\carpet devin\Contable\docs"

    # Crear carpetas
    niif_dir = os.path.join(base_dir, "niif")
    nic_dir = os.path.join(base_dir, "nic")

    os.makedirs(niif_dir, exist_ok=True)
    os.makedirs(nic_dir, exist_ok=True)

    print("=" * 60)
    print("Descargando NIIF del MEF...")
    print("=" * 60)
    niif_success = 0
    for url in MEF_NIIF_URLS:
        if download_pdf(url, niif_dir):
            niif_success += 1

    print(f"\nNIIF descargadas: {niif_success}/{len(MEF_NIIF_URLS)}")

    print("\n" + "=" * 60)
    print("Descargando NIC del MEF...")
    print("=" * 60)
    nic_success = 0
    for url in MEF_NIC_URLS:
        if download_pdf(url, nic_dir):
            nic_success += 1

    print(f"\nNIC descargadas: {nic_success}/{len(MEF_NIC_URLS)}")

    print("\n" + "=" * 60)
    print(f"¡Descarga completada! Total: {niif_success + nic_success} archivos")
    print("=" * 60)

if __name__ == "__main__":
    main()
