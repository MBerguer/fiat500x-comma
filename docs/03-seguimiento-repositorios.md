# 03 — Seguimiento de Repositorios Públicos (openpilot, opendbc, CommaGuide y OBDb)

> **Fecha de auditoría:** 30 de diciembre de 2026.
> **Modo de verificación:** Consulta pasiva de solo lectura a repositorios públicos y listados oficiales.

---

## 1. Estado actual verificado por fuente

### A. `commaai/openpilot` (`docs/CARS.md`) y `comma.ai/vehicles`

- **URLs:**
  - <https://comma.ai/vehicles>
  - <https://github.com/commaai/openpilot/blob/master/docs/CARS.md>
- **Estado para Fiat:** **No existe ninguna entrada para Fiat.**
- **Marcas FCA / Stellantis presentes oficialmente en `docs/CARS.md`:**
  - **Chrysler:** Pacifica (2017–2023), Pacifica Hybrid (2017–2025) — longitudinal `Stock`, arnés `FCA connector`.
  - **Dodge:** Durango (2020–2021) — longitudinal `Stock`, arnés `FCA connector`.
  - **Jeep:** **Únicamente Grand Cherokee (2016–2018 y 2019–2021)** con ACC de fábrica — longitudinal `Stock`, velocidad mínima de dirección `9 mph` (2016–18) y `39 mph` (2019–21), arnés `FCA connector`.
  - **Ram:** Ram 1500 (2019–2024) con ACC de fábrica — longitudinal `Stock`, velocidad mínima de dirección `32 mph`, arnés `Ram connector`.
- **Nota relevante en `docs/CARS.md`:** Aunque `opendbc` incluye código interno para `Jeep Cherokee 2019-23` (plataforma CUSW, PR [`commaai/openpilot#30630`](https://github.com/commaai/openpilot/pull/30630)) y `Ram 2500/3500`, **ninguno de esos modelos comparte plataforma con el Fiat 500X / Jeep Renegade** (*Small Wide 4x4*), y tampoco figuran en la tabla principal de `docs/CARS.md` como soporte oficial plug-and-play para Fiat.

### B. `commaai/opendbc`

- **URL:** <https://github.com/commaai/opendbc>
- **Última actividad verificada (`pushed_at`):** `2026-12-30` (rama `master`).
- **Directorios de marcas en `opendbc/car/`:** `byd`, `chrysler`, `ford`, `gm`, `honda`, `hyundai`, `mazda`, `mg`, `nissan`, `psa`, `rivian`, `subaru`, `tesla`, `toyota`, `volkswagen`.
  - `opendbc/car/psa` corresponde a plataformas **PSA** (EMP2/CMP: Peugeot/Citroën/Opel), **no** a la plataforma Fiat Small Wide 4x4.
  - `opendbc/car/chrysler/values.py` agrupa únicamente Chrysler Pacifica, Dodge Durango, Jeep Cherokee 5th Gen (CUSW), Jeep Grand Cherokee (WK2) y Ram 1500/HD.
- **PRs abiertos relacionados con otras plataformas FCA/Stellantis (ninguno para 500X/Renegade):**
  - [`commaai/opendbc#4061`](https://github.com/commaai/opendbc/pull/4061) — *FCA Atlantis platform and Ram ProMaster port* (abierto).
  - [`commaai/opendbc#1251`](https://github.com/commaai/opendbc/pull/1251) — *FCA Giorgio: Alfa Romeo Stelvio* (abierto).
- **Resultado de búsqueda para `500X` / `Renegade` / `Fiat 500X`:** **0 ports oficiales o experimentales** en `commaai/opendbc`.

### C. `CommaGuide`

- **URL:** <https://commaguide.com/cars/>
- **Estado verificado:** No lista a **Fiat** ni documenta ports comunitarios en funcionamiento para **Fiat 500X** o **Jeep Renegade**. Dentro del grupo FCA/Stellantis solo refleja los mismos modelos base que `comma.ai` (Jeep Grand Cherokee 2016–2021, Chrysler Pacifica, Dodge Durango 2020–2021 y Ram 1500/2500/3500 con arnés FCA/Ram).

### D. `OBDb/FIAT-500X`

- **URL:** <https://github.com/OBDb/FIAT-500X>
- **Última actividad verificada (`pushed_at`):** `2026-12-28` (rama `main`, licencia `CC-BY-SA-4.0`).
- **Contenido real verificado:**
  - `generations.yaml`: describe el Fiat 500X Type 334 (2014–2018 y Facelift 2018–2019).
  - `signalsets/v3/default.json`: **65 comandos de lectura diagnóstica OBD-II / UDS**, distribuidos en tres cabeceras de 29 bits:
    - `DA10` (50 comandos): módulo de motor (`ECM`), incluyendo RPM, temperatura de refrigerante, posición VGT, contadores y temperaturas de regeneración/hollín del DPF.
    - `DA18` (14 comandos): módulo de transmisión (`TCM`), incluyendo temperatura de aceite de caja.
    - `DA40` (1 comando): módulo de carrocería/chasis.
  - `tests/test_cases/`: casos de prueba pasivos para años modelo `2016`, `2019`, `2021` y `2022`.
- **Alcance y limitación:** Es **estrictamente un catálogo de lectura diagnóstica** (telemetría OBD/UDS). No contiene tramas de bus CAN en tiempo real para control de dirección (`EPS`), radar (`DASM`) ni mantenimiento de carril (`HALF`), por lo que **no habilita soporte de `openpilot`**.
- **Aviso obligatorio de los mantenedores (Clutch Engineering / Pelican):**
  - El `README.md` del repositorio indica explícitamente que cualquiera que reutilice datos de OBDb en un proyecto o producto debe **contactar antes del lanzamiento** a **`obdb@clutch.engineering`** (o `support@clutch.engineering`), registrarse en [`portal.obdb.clutch.engineering`](https://portal.obdb.clutch.engineering) y sumarse al **Pelican Discord** (<https://discord.gg/AdJNJqF5vC>), ya que los datos son mantenidos por voluntarios y sujetos a correcciones.
  - Este estudio **no redistribuye** el archivo `signalsets/v3/default.json` ni lo incorpora en ningún producto.

---

## 2. Procedimiento de monitoreo pasivo periódico

Para detectar automáticamente si en el futuro aparece soporte oficial o comunitario validado (por ejemplo, una nueva marca `fiat` en `opendbc/car`, una entrada en `commaai/openpilot/docs/CARS.md`, un PR en `opendbc`/`openpilot` mencionando `500X` o `Renegade`, o actualizaciones en `OBDb/FIAT-500X`), se incluye el script de solo lectura:

- [`scripts/check_compatibility_status.py`](../scripts/check_compatibility_status.py)

### Ejecución

```bash
python3 scripts/check_compatibility_status.py
```

El script realiza únicamente peticiones `GET` a la API pública de GitHub y al archivo `docs/CARS.md` oficial, sin credenciales obligatorias ni modificación local. Si se alcanza el límite de tasa sin autenticar de GitHub (60 req/h por IP), puede pasarse opcionalmente un token de solo lectura en la variable de entorno `GITHUB_TOKEN`.

### Criterios que justificarían reevaluar el Fiat 500X

Solo tendría sentido reabrir una evaluación técnica (siempre pasiva al principio) si se cumplen **todas** estas condiciones:

1. Aparición de un **PR fusionado en `commaai/opendbc`** para `Fiat 500X` o `Jeep Renegade` (plataforma *Small Wide 4x4* MY2019+) con pruebas de seguridad (`safety_chrysler` o equivalente) aprobadas por comma.ai.
2. Disponibilidad comercial de un **arnés dedicado validado** (en `comma.ai/shop`) compatible con el conector de cámara/gateway del 500X Fase 2 sin comprometer AEB/FCW.
3. Confirmación física previa mediante el [Checklist 01](01-checklist-visual-500x-2019.md) de que la unidad concreta en Uruguay equipa **LaneSense activo (torque en EPS) + ACC de fábrica**.
