# Proceso de Investigación y Descarga de NIIF/NIC

## Fecha
14 de diciembre de 2026

## Objetivo
Investigar y descargar las Normas Internacionales de Información Financiera (NIIF) y Normas Internacionales de Contabilidad (NIC) para organizarlas en el repositorio de contabilidad.

## Fuentes Investigadas

### 1. Sitio Oficial IFRS Foundation
- **URL**: https://www.ifrs.org
- **Estado**: Los PDFs individuales requieren suscripción o registro. Solo disponibles gratis las versiones consolidadas actuales en inglés.
- **Conclusión**: No viable para descarga automatizada de normas individuales en español.

### 2. Ministerio de Economía y Finanzas del Perú (MEF)
- **URL**: https://www.gob.pe/institucion/mef/colecciones/85221-normas-internacionales-de-informacion-financiera-niif-2025
- **Estado**: Tiene PDFs individuales disponibles, pero con protección anti-bot (error 403).
- **URLs directas disponibles**: 
  - Pattern: `https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_[NOMBRE]_BV2024_IRACH.pdf`
  - Pattern: `https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_[NOMBRE]_BV2024_IRACH.pdf`
- **Conclusión**: URLs directas accesibles pero requieren headers de navegador.

### 3. Instituto de Contabilidad y Auditoría de Cuentas (ICAC) - España
- **URL**: https://icac.gob.es/index.php/publicaciones/niif
- **Estado**: Tiene actualizaciones completas en PDF (NIIF ACTUALIZACION COMPLETA)
- **Conclusión**: Buenos recursos consolidados, pero no normas individuales.

### 4. Solocontabilidad.com
- **URL**: https://www.solocontabilidad.com
- **Estado**: Tiene PDFs individuales de NIIF/NIC en español
- **Conclusión**: Fuente alternativa viable.

## PDFs Ya Descargados Exitosamente

### NIIF 3 - Combinaciones de Negocios
- **Archivo**: NIIF_03_BV2011.pdf
- **Ubicación**: docs/niif/niif-03-combinaciones-negocios/
- **Fuente**: Descargas locales del usuario
- **Documentación**: resumen.md creado con explicación detallada

### NIIF 6 - Exploración y Evaluación de Recursos Minerales
- **Archivo**: 7426299-niif6-exploracion-y-evaluacion-de-recursos-minerales.pdf
- **Ubicación**: docs/niif/niif-06-exploracion-recursos-minerales/
- **Fuente**: MEF Perú (CDN)
- **Documentación**: resumen.md creado con explicación detallada

## Script de Descarga Creado

### descargar_mef.py
Script Python para descargar NIIF y NIC del MEF Perú:

```python
# URLs directas del MEF
MEF_NIIF_URLS = [
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_1_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/niif/NIIF_2_BV2024_IRACH.pdf",
    # ... más NIIF
]

MEF_NIC_URLS = [
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_1_BV2024_IRACH.pdf",
    "https://www.mef.gob.pe/contenidos/conta_publ/con_nor_co/nic/NIC_2_BV2024_IRACH.pdf",
    # ... más NIC
]
```

**Resultado**: Algunos PDFs se descargaron exitosamente, otros fueron bloqueados por el servidor del MEF.

## Estructura del Repositorio

```
Contable/
├── docs/
│   ├── niif/
│   │   ├── niif-03-combinaciones-negocios/
│   │   │   ├── NIIF_03_BV2011.pdf
│   │   │   └── resumen.md
│   │   ├── niif-06-exploracion-recursos-minerales/
│   │   │   ├── 7426299-niif6-exploracion-y-evaluacion-de-recursos-minerales.pdf
│   │   │   └── resumen.md
│   │   └── [otros PDFs de NIIF]
│   ├── nic/
│   │   └── [PDFs de NIC]
│   └── investigacion/
│       ├── proceso_investigacion.md
│       └── capturas/
├── presentaciones/
│   ├── css/
│   └── js/
└── descargar_mef.py
```

## Contenido de Resúmenes Creados

### NIIF 3 - Combinaciones de Negocios
- Objetivo y alcance
- Método de la adquisición
- Principios de reconocimiento y medición
- Cálculo de plusvalía (goodwill) con fórmula completa
- Ejemplo práctico numérico
- Combinaciones por etapas

### NIIF 6 - Exploración y Evaluación de Recursos Minerales
- Objetivo y alcance
- Reconocimiento de activos
- Elementos del costo
- Medición inicial y posterior
- Deterioro del valor
- Indicadores de deterioro
- Información a revelar

## Próximos Pasos

1. Completar la descarga de todas las NIIF y NIC disponibles
2. Crear resúmenes para cada norma
3. Desarrollar presentación HTML/CSS/JS con ejemplos comparativos
4. Crear README.md del repositorio
5. Hacer commit y push al repositorio GitHub

## Capturas del Proceso

### Captura 1: Lista de NIIF 2025 en gob.pe
Página del MEF mostrando la colección de NIIF 2025 con los PDFs disponibles.

### Captura 2: PDF de NIIF 1
Visualización del PDF de NIIF 1 descargado desde el MEF.

### Captura 3: Publicaciones NIIF del ICAC
Página del ICAC de España con las actualizaciones completas de NIIF.

## Referencias

- IFRS Foundation: https://www.ifrs.org
- MEF Perú: https://www.gob.pe/institucion/mef
- ICAC España: https://icac.gob.es
- Solocontabilidad: https://www.solocontabilidad.com
