#!/usr/bin/env python3
"""
Script para convertir el documento de investigación de Markdown a PDF
"""

from fpdf import FPDF
import os

class PDFInvestigacion(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Proceso de Investigacion y Descarga de NIIF/NIC', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Pagina {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 7, body)
        self.ln()

def crear_pdf():
    pdf = PDFInvestigacion()
    pdf.add_page()

    # Título principal
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'Proceso de Investigacion y Descarga de NIIF/NIC', 0, 1, 'C')
    pdf.ln(5)

    pdf.set_font('Arial', '', 11)
    pdf.cell(0, 7, 'Fecha: 14 de diciembre de 2026', 0, 1, 'C')
    pdf.ln(10)

    # Objetivo
    pdf.chapter_title('Objetivo')
    pdf.chapter_body('Investigar y descargar las Normas Internacionales de Informacion Financiera (NIIF) y Normas Internacionales de Contabilidad (NIC) para organizarlas en el repositorio de contabilidad.')

    # Fuentes Investigadas
    pdf.chapter_title('Fuentes Investigadas')

    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 7, '1. Sitio Oficial IFRS Foundation', 0, 1)
    pdf.set_font('Arial', '', 11)
    pdf.chapter_body('URL: https://www.ifrs.org\nEstado: Los PDFs individuales requieren suscripcion o registro. Solo disponibles gratis las versiones consolidadas actuales en ingles.\nConclusion: No viable para descarga automatizada de normas individuales en espanol.')

    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 7, '2. Ministerio de Economia y Finanzas del Peru (MEF)', 0, 1)
    pdf.set_font('Arial', '', 11)
    pdf.chapter_body('URL: https://www.gob.pe/institucion/mef\nEstado: Tiene PDFs individuales disponibles, pero con proteccion anti-bot (error 403).\nURLs directas disponibles:\n- Pattern: https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_[NOMBRE]_BV2024_IRACH.pdf\n- Pattern: https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_[NOMBRE]_BV2024_IRACH.pdf\nConclusion: URLs directas accesibles pero requieren headers de navegador.')

    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 7, '3. Instituto de Contabilidad y Auditoria de Cuentas (ICAC) - Espana', 0, 1)
    pdf.set_font('Arial', '', 11)
    pdf.chapter_body('URL: https://icac.gob.es/index.php/publicaciones/niif\nEstado: Tiene actualizaciones completas en PDF (NIIF ACTUALIZACION COMPLETA)\nConclusion: Buenos recursos consolidados, pero no normas individuales.')

    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 7, '4. Solocontabilidad.com', 0, 1)
    pdf.set_font('Arial', '', 11)
    pdf.chapter_body('URL: https://www.solocontabilidad.com\nEstado: Tiene PDFs individuales de NIIF/NIC en espanol\nConclusion: Fuente alternativa viable.')

    # PDFs Descargados
    pdf.chapter_title('PDFs Ya Descargados Exitosamente')

    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 7, 'NIIF 3 - Combinaciones de Negocios', 0, 1)
    pdf.set_font('Arial', '', 11)
    pdf.chapter_body('Archivo: NIIF_03_BV2011.pdf\nUbicacion: docs/niif/niif-03-combinaciones-negocios/\nFuente: Descargas locales del usuario\nDocumentacion: resumen.md creado con explicacion detallada')

    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 7, 'NIIF 6 - Exploracion y Evaluacion de Recursos Minerales', 0, 1)
    pdf.set_font('Arial', '', 11)
    pdf.chapter_body('Archivo: 7426299-niif6-exploracion-y-evaluacion-de-recursos-minerales.pdf\nUbicacion: docs/niif/niif-06-exploracion-recursos-minerales/\nFuente: MEF Peru (CDN)\nDocumentacion: resumen.md creado con explicacion detallada')

    # Script de Descarga
    pdf.chapter_title('Script de Descarga Creado')
    pdf.set_font('Arial', '', 11)
    pdf.chapter_body('Se creo descargar_mef.py - Script Python para descargar NIIF y NIC del MEF Peru.\nResultado: Algunos PDFs se descargaron exitosamente, otros fueron bloqueados por el servidor del MEF.')

    # Estructura del Repositorio
    pdf.chapter_title('Estructura del Repositorio')
    pdf.set_font('Courier', '', 9)
    pdf.multi_cell(0, 5, '''Contable/
  docs/
    niif/
      niif-03-combinaciones-negocios/
        NIIF_03_BV2011.pdf
        resumen.md
      niif-06-exploracion-recursos-minerales/
        7426299-niif6-exploracion-y-evaluacion-de-recursos-minerales.pdf
        resumen.md
      [otros PDFs de NIIF]
    nic/
      [PDFs de NIC]
    investigacion/
      proceso_investigacion.md
      capturas/
  presentaciones/
    css/
    js/
  descargar_mef.py''')
    pdf.ln()

    # Contenido de Resumenes
    pdf.chapter_title('Contenido de Resumenes Creados')
    pdf.set_font('Arial', '', 11)
    pdf.chapter_body('NIIF 3 - Combinaciones de Negocios:\n- Objetivo y alcance\n- Metodo de la adquisicion\n- Principios de reconocimiento y medicion\n- Calculo de plusvalia (goodwill) con formula completa\n- Ejemplo practico numerico\n- Combinaciones por etapas\n\nNIIF 6 - Exploracion y Evaluacion de Recursos Minerales:\n- Objetivo y alcance\n- Reconocimiento de activos\n- Elementos del costo\n- Medicion inicial y posterior\n- Deterioro del valor\n- Indicadores de deterioro\n- Informacion a revelar')

    # Proximos Pasos
    pdf.chapter_title('Proximos Pasos')
    pdf.set_font('Arial', '', 11)
    pdf.chapter_body('1. Completar la descarga de todas las NIIF y NIC disponibles\n2. Crear resumenes para cada norma\n3. Desarrollar presentacion HTML/CSS/JS con ejemplos comparativos\n4. Crear README.md del repositorio\n5. Hacer commit y push al repositorio GitHub')

    # Referencias
    pdf.chapter_title('Referencias')
    pdf.set_font('Arial', '', 11)
    pdf.chapter_body('- IFRS Foundation: https://www.ifrs.org\n- MEF Peru: https://www.gob.pe/institucion/mef\n- ICAC Espana: https://icac.gob.es\n- Solocontabilidad: https://www.solocontabilidad.com')

    # Guardar PDF
    output_path = r"C:\Users\octavio\OneDrive\Desktop\carpet devin\Contable\docs\investigacion\proceso_investigacion.pdf"
    pdf.output(output_path)
    print(f"PDF creado exitosamente: {output_path}")

if __name__ == "__main__":
    crear_pdf()
