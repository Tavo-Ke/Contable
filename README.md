# Contable

Repositorio para la gestión y documentación de Normas Internacionales de Información Financiera (NIIF) y Normas Internacionales de Contabilidad (NIC).

## Objetivo

Este repositorio tiene como objetivo:
- Organizar y catalogar las NIIF y NIC en español
- Proporcionar resúmenes y explicaciones detalladas de cada norma
- Crear recursos educativos y presentaciones comparativas
- Documentar el proceso de investigación y descarga de las normas

## Estructura del Repositorio

```
Contable/
├── docs/
│   ├── niif/                          # Normas NIIF
│   │   ├── niif-03-combinaciones-negocios/
│   │   │   ├── NIIF_03_BV2011.pdf
│   │   │   └── resumen.md
│   │   ├── niif-06-exploracion-recursos-minerales/
│   │   │   ├── 7426299-niif6-exploracion-y-evaluacion-de-recursos-minerales.pdf
│   │   │   └── resumen.md
│   │   └── [otras NIIF]
│   ├── nic/                          # Normas NIC
│   │   └── [PDFs de NIC]
│   └── investigacion/                # Documentación del proceso de investigación
│       ├── proceso_investigacion.md
│       ├── proceso_investigacion.pdf
│       └── capturas/
├── presentaciones/                    # Presentaciones educativas
│   ├── css/
│   └── js/
├── descargar_mef.py                  # Script para descargar NIIF/NIC del MEF Perú
└── README.md
```

## Contenido Actual

### NIIF Documentadas

#### NIIF 3 - Combinaciones de Negocios
- **Archivo**: NIIF_03_BV2011.pdf
- **Resumen**: Incluye explicación del método de adquisición, cálculo de plusvalía (goodwill), ejemplos prácticos numéricos y combinaciones por etapas.
- **Ubicación**: [docs/niif/niif-03-combinaciones-negocios/](docs/niif/niif-03-combinaciones-negocios/)

#### NIIF 6 - Exploración y Evaluación de Recursos Minerales
- **Archivo**: 7426299-niif6-exploracion-y-evaluacion-de-recursos-minerales.pdf
- **Resumen**: Incluye explicación de reconocimiento de activos, elementos del costo, medición, deterioro del valor e información a revelar.
- **Ubicación**: [docs/niif/niif-06-exploracion-recursos-minerales/](docs/niif/niif-06-exploracion-recursos-minerales/)

### Documentación de Investigación

El proceso de investigación y descarga de las NIIF/NIC está documentado en:
- [proceso_investigacion.md](docs/investigacion/proceso_investigacion.md) - Versión Markdown
- [proceso_investigacion.pdf](docs/investigacion/proceso_investigacion.pdf) - Versión PDF

**Fuentes investigadas:**
- IFRS Foundation (sitio oficial)
- Ministerio de Economía y Finanzas del Perú (MEF)
- Instituto de Contabilidad y Auditoría de Cuentas (ICAC) - España
- Solocontabilidad.com

## Scripts de Descarga

### descargar_mef.py
Script Python para descargar NIIF y NIC del MEF Perú:

```bash
python descargar_mef.py
```

**Notas:**
- El script intenta descargar las normas desde las URLs directas del MEF
- Algunos PDFs pueden estar bloqueados por protecciones anti-bot del servidor
- El script usa headers de navegador para simular una descarga manual

## Próximos Pasos

- [ ] Completar la descarga de todas las NIIF y NIC disponibles
- [ ] Crear resúmenes detallados para cada norma
- [ ] Desarrollar presentación HTML/CSS/JS con ejemplos comparativos
- [ ] Agregar ejemplos prácticos y casos de uso
- [ ] Crear índice temático de las normas

## Referencias

- [IFRS Foundation](https://www.ifrs.org) - Sitio oficial de las NIIF
- [MEF Perú](https://www.gob.pe/institucion/mef) - Ministerio de Economía y Finanzas del Perú
- [ICAC España](https://icac.gob.es) - Instituto de Contabilidad y Auditoría de Cuentas
- [Solocontabilidad](https://www.solocontabilidad.com) - Recursos de contabilidad en español

## Licencia

Este repositorio es un proyecto educativo para el estudio y referencia de las Normas Internacionales de Información Financiera.

**Nota:** Las NIIF y NIC son propiedad del IFRS Foundation. Los documentos PDFs aquí contenidos son distribuidos por los gobiernos de Perú y España bajo sus respectivas licencias oficiales.
