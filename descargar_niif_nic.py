#!/usr/bin/env python3
"""
Script para descargar todas las NIIF y NIC del MEF (Perú)
"""

import requests
import os
import re
from urllib.parse import urljoin

# Lista de PDFs de NIIF 2025 del MEF
NIIF_2025_PDFS = [
    # NIIF 1
    "https://cdn.www.gob.pe/uploads/document/file/9033925/7426440-niif1-adopcion-por-primera-vez-de-las-normas-internacionales-de-informacion-financiera.pdf?v=1763748281",
    # NIIF 2
    "https://cdn.www.gob.pe/uploads/document/file/9033926/7426441-niif2-pagos-basados-en-acciones.pdf?v=1763748285",
    # NIIF 3
    "https://cdn.www.gob.pe/uploads/document/file/9033927/7426391-niif3-combinaciones-de-negocios.pdf?v=1763747552",
    # NIIF 5
    "https://cdn.www.gob.pe/uploads/document/file/9033928/7426442-niif5-activos-no-corrientes-mantenidos-para-la-venta-y-operaciones-discontinuadas.pdf?v=1763748289",
    # NIIF 6
    "https://cdn.www.gob.pe/uploads/document/file/9033715/7426299-niif6-exploracion-y-evaluacion-de-recursos-minerales.pdf?v=1763746626",
    # NIIF 7
    "https://cdn.www.gob.pe/uploads/document/file/9033929/7426443-niif7-instrumentos-financieros-informacion-a-revelar.pdf?v=1763748292",
    # NIIF 8
    "https://cdn.www.gob.pe/uploads/document/file/9033930/7426444-niif8-segmentos-de-operacion.pdf?v=1763748295",
    # NIIF 9
    "https://cdn.www.gob.pe/uploads/document/file/9033931/7426445-niif9-instrumentos-financieros.pdf?v=1763748298",
    # NIIF 10
    "https://cdn.www.gob.pe/uploads/document/file/9033932/7426446-niif10-estados-financieros-consolidados.pdf?v=1763748301",
    # NIIF 11
    "https://cdn.www.gob.pe/uploads/document/file/9033933/7426447-niif11-acuerdos-conjuntos.pdf?v=1763748304",
    # NIIF 12
    "https://cdn.www.gob.pe/uploads/document/file/9033934/7426448-niif12-informacion-a-revelar-sobre-participaciones-en-otras-entidades.pdf?v=1763748307",
    # NIIF 13
    "https://cdn.www.gob.pe/uploads/document/file/9033935/7426449-niif13-medicion-del-valor-razonable.pdf?v=1763748310",
    # NIIF 14
    "https://cdn.www.gob.pe/uploads/document/file/9033936/7426450-niif14-salidas-de-instrumentos-de-patrimonio.pdf?v=1763748313",
    # NIIF 15
    "https://cdn.www.gob.pe/uploads/document/file/9033937/7426451-niif15-ingresos-procedentes-de-contratos-con-clientes.pdf?v=1763748316",
    # NIIF 16
    "https://cdn.www.gob.pe/uploads/document/file/9033938/7426452-niif16-arrendamientos.pdf?v=1763748319",
    # NIIF 17
    "https://cdn.www.gob.pe/uploads/document/file/9033939/7426453-niif17-activos-por-impuestos-diferidos.pdf?v=1763748322",
]

NIC_2025_PDFS = [
    # NIC 1
    "https://cdn.www.gob.pe/uploads/document/file/9033589/7426290-nic1-presentacion-de-estados-financieros.pdf?v=1763745997",
    # NIC 2
    "https://cdn.www.gob.pe/uploads/document/file/9033590/7426291-nic2-inventarios.pdf?v=1763746000",
    # NIC 7
    "https://cdn.www.gob.pe/uploads/document/file/9033591/7426292-nic7-estados-de-flujos-de-efectivo.pdf?v=1763746003",
    # NIC 8
    "https://cdn.www.gob.pe/uploads/document/file/9033592/7426293-nic8-politicas-contables-cambios-en-las-estimaciones-contables-y-errores.pdf?v=1763746006",
    # NIC 10
    "https://cdn.www.gob.pe/uploads/document/file/9033593/7426294-nic10-hechos-ocurridos-despues-del-periodo-sobre-el-que-se-informa.pdf?v=1763746009",
    # NIC 12
    "https://cdn.www.gob.pe/uploads/document/file/9033594/7426295-nic12-impuesto-a-las-ganancias.pdf?v=1763746012",
    # NIC 16
    "https://cdn.www.gob.pe/uploads/document/file/9033595/7426296-nic16-propiedades-planta-y-equipo.pdf?v=1763746015",
    # NIC 19
    "https://cdn.www.gob.pe/uploads/document/file/9033596/7426297-nic19-beneficios-a-los-empleados.pdf?v=1763746018",
    # NIC 20
    "https://cdn.www.gob.pe/uploads/document/file/9033597/7426298-nic20-contabilizacion-de-las-subvenciones-del-gobierno-e-informacion-a-revelar-sobre-ayudas-gubernamentales.pdf?v=1763746021",
    # NIC 21
    "https://cdn.www.gob.pe/uploads/document/file/9033598/7426299-nic21-efectos-de-las-variaciones-en-las-tasas-de-cambio-de-la-moneda-extranjera.pdf?v=1763746024",
    # NIC 23
    "https://cdn.www.gob.pe/uploads/document/file/9033599/7426300-nic23-costos-por-prestamos.pdf?v=1763746027",
    # NIC 24
    "https://cdn.www.gob.pe/uploads/document/file/9033600/7426301-nic24-informacion-a-revelar-sobre-partes-relacionadas.pdf?v=1763746030",
    # NIC 26
    "https://cdn.www.gob.pe/uploads/document/file/9033601/7426302-nic26-evaluacion-y-presentacion-de-participaciones-en-plan-de-beneficios-definidos.pdf?v=1763746033",
    # NIC 27
    "https://cdn.www.gob.pe/uploads/document/file/9033602/7426303-nic27-estados-financieros-consolidados-y-separados.pdf?v=1763746036",
    # NIC 28
    "https://cdn.www.gob.pe/uploads/document/file/9033603/7426304-nic28-inversiones-en-asociadas-y-negocios-conjuntos.pdf?v=1763746039",
    # NIC 29
    "https://cdn.www.gob.pe/uploads/document/file/9033604/7426305-nic29-informacion-financiera-en-economias-hiperinflacionarias.pdf?v=1763746042",
    # NIC 32
    "https://cdn.www.gob.pe/uploads/document/file/9033605/7426306-nic32-instrumentos-financieros-presentacion.pdf?v=1763746045",
    # NIC 33
    "https://cdn.www.gob.pe/uploads/document/file/9033606/7426307-nic33-ganancias-por-accion.pdf?v=1763746048",
    # NIC 34
    "https://cdn.www.gob.pe/uploads/document/file/9033607/7426308-nic34-informacion-financiera-intermedia.pdf?v=1763746051",
    # NIC 36
    "https://cdn.www.gob.pe/uploads/document/file/9033608/7426309-nic36-deterioro-del-valor-de-los-activos.pdf?v=1763746054",
    # NIC 37
    "https://cdn.www.gob.pe/uploads/document/file/9033609/7426310-nic37-provisiones-pasivos-contingentes-y-activos-contingentes.pdf?v=1763746057",
    # NIC 38
    "https://cdn.www.gob.pe/uploads/document/file/9033610/7426311-nic38-activos-intangibles.pdf?v=1763746060",
    # NIC 40
    "https://cdn.www.gob.pe/uploads/document/file/9033611/7426312-nic40-propiedades-de-inversion.pdf?v=1763746063",
    # NIC 41
    "https://cdn.www.gob.pe/uploads/document/file/9033612/7426313-nic41-agricultura.pdf?v=1763746066",
]

def download_pdf(url, destination_folder):
    """Descarga un PDF desde una URL y lo guarda en la carpeta de destino"""
    try:
        # Extraer el nombre del archivo de la URL
        filename = url.split('/')[-1].split('?')[0]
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
        print(f"  [ERROR] Descargando {url}: {e}")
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
    print("Descargando NIIF 2025...")
    print("=" * 60)
    for url in NIIF_2025_PDFS:
        download_pdf(url, niif_dir)

    print("\n" + "=" * 60)
    print("Descargando NIC 2025...")
    print("=" * 60)
    for url in NIC_2025_PDFS:
        download_pdf(url, nic_dir)

    print("\n" + "=" * 60)
    print("¡Descarga completada!")
    print("=" * 60)

if __name__ == "__main__":
    main()
