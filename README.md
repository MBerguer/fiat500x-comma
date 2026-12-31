# Fiat 500X 2019 4x4 (Uruguay) — Estudio Documental de Arquitectura Electrónica y Compatibilidad con openpilot

> **Alcance estrictamente pasivo y de solo lectura:** Este repositorio documenta la arquitectura electrónica pública y el estado de compatibilidad con `openpilot` (`comma.ai` / `opendbc`) para un **Fiat 500X año modelo 2019, tracción 4x4, mercado Uruguay**. No contiene instrucciones para modificar el vehículo, puentear módulos de seguridad ni inyectar comandos en los buses de dirección, frenado o aceleración.

---

## Resumen Ejecutivo (diciembre 2026)

| Dimensión | Estado verificado |
| --- | --- |
| **Soporte oficial en `comma.ai` (`openpilot`)** | **No soportado.** La marca **Fiat** no figura en la lista oficial ([`commaai/openpilot/docs/CARS.md`](https://github.com/commaai/openpilot/blob/master/docs/CARS.md) / [comma.ai/vehicles](https://comma.ai/vehicles)). Dentro de FCA/Stellantis solo aparecen modelos específicos de Chrysler, Dodge, Jeep y Ram. |
| **Soporte comunitario / `CommaGuide`** | **Sin ports validados** para Fiat 500X ni Jeep Renegade (plataforma *Small Wide 4x4*). |
| **Arquitectura y bloqueos clave** | Plataforma **FCA Small Wide 4x4 (Type 334)** con **C-CAN** (500 kbps) + **B-CAN** (50 kbps), direccionamiento diagnóstico extendido de 29 bits (ISO 15765-4) y **Security Gateway Module (SGW)** desde MY2018 que restringe escrituras desde el puerto OBD-II. |
| **Riesgo de equipamiento real en Uruguay** | El 500X importado por **Sevel Uruguay** desde Melfi (Italia) difiere del USDM 2019: en plaza local convivieron lotes **Cross Plus 4x4** (nov. 2018, con ACC/FCW/AEB/BSW) y **Cross** (jun. 2019, sin ACC). Además, el ACC del 500X opera desde **19 mph (~30 km/h)** sin *Stop & Go*, y la presencia de **LaneSense (LKAS)** debe verificarse físicamente en la unidad. |
| **Repositorios públicos (`OBDb/FIAT-500X`)** | Solo recopila **65 comandos OBD/UDS de lectura diagnóstica** (headers `DA10`, `DA18`, `DA40`, licencia `CC-BY-SA-4.0`), orientados a motor/transmisión/DPF; no incluye mensajes de control ADAS/EPS. |
| **Recomendación práctica** | No intervenir los buses críticos de seguridad del Fiat 500X 2019. Para usar `openpilot` en Uruguay de forma segura y con arnés validado, evaluar un vehículo con soporte oficial verificado en plaza (ver [Entregable 4](docs/04-matriz-vehiculos-uruguay-comma.md)). |

---

## Índice de Entregables

1. **[Checklist visual no invasivo](docs/01-checklist-visual-500x-2019.md)**
   Guía paso a paso sin desarme ni conexión a buses para confirmar el equipamiento real de la unidad (palanca izquierda de LaneSense, radar frontal, cámara de parabrisas, botones del volante, menú Uconnect/tablero y decodificación de VIN `ZFA334`).
2. **[Revisión documental de arquitectura electrónica (Fase 2 / MY2019)](docs/02-arquitectura-electronica-500x.md)**
   Topología de buses CAN (`C-CAN` / `B-CAN`), módulos clave (`BCM`, `SGW`, `EPS`, `DASM`, `HALF`), diagrama de arquitectura y comparativa técnica detallada entre el Fiat 500X 2019 de **Uruguay (Sevel / Italia)** y la versión **norteamericana (USDM 2019)**.
3. **[Seguimiento de repositorios públicos](docs/03-seguimiento-repositorios.md)**
   Auditoría actualizada de `commaai/opendbc`, `commaai/openpilot`, `CommaGuide` y `OBDb/FIAT-500X`, notas de licencia y contacto de mantenedores, más el script pasivo [`scripts/check_compatibility_status.py`](scripts/check_compatibility_status.py) para re-ejecutar verificaciones periódicas.
4. **[Matriz comparativa de vehículos disponibles en Uruguay con soporte oficial en comma.ai](docs/04-matriz-vehiculos-uruguay-comma.md)**
   Evaluación de alternativas seguras comercializadas en Uruguay (0 km y usados habituales) contrastando la lista oficial de `openpilot` contra el equipamiento ADAS real entregado en el mercado uruguayo/Mercosur.
5. **[Guía de referencia CAN FCA para análisis pasivo en Cabana](docs/05-guia-referencia-can-fca-cabana.md)**
   Mapeo comparativo de IDs CAN, señales y checksums CRC-8 SAE J1850 de las tres familias FCA en `commaai/opendbc` (`fca_giorgio.dbc`, `fca_atlantis.dbc` PR `#4061` y `chrysler_cusw.dbc`) junto con los hallazgos reales validados en ruta en la unidad 2019 4x4.
6. **[Guía de inspección del conector de cámara frontal (`HALF`) y esquemas](docs/06-inspeccion-conector-camara-half.md)**
   Instrucciones paso a paso para retirar la carcasa plástica del espejo retrovisor sin dañar trabas ni calibración, checklist de fotos clave y esquemas oficiales descargados en [`docs/assets/`](docs/assets/) (`FCA_Harness.pdf`, `FCA_Promaster_Harness.pdf` y `VW_Harness.pdf`).

---

## Uso del monitor pasivo de repositorios

Para volver a consultar la API pública de GitHub en modo solo lectura (sin dependencias externas, solo biblioteca estándar de Python 3):

```bash
python3 scripts/check_compatibility_status.py
```
