# 02 — Revisión Documental: Arquitectura Electrónica del Fiat 500X 2019 (Fase 2) y Diferencias UY vs USDM

> **Nota metodológica:** Este análisis se basa exclusivamente en documentación técnica pública de la plataforma FCA Small Wide 4x4 (Type 334), manuales de propietario/servicio públicos, registros diagnósticos de `OBDb/FIAT-500X` y fichas técnicas de lanzamiento en Uruguay (`Autoblog Uruguay` / Sevel) y EE. UU. (FCA US Media / Mopar). No implica pruebas intrusivas sobre el vehículo.

---

## 1. Plataforma y arquitectura de buses CAN

El **Fiat 500X (proyecto Type 334)** está construido sobre la arquitectura **FCA Small Wide 4x4** (derivada de SCCS), compartida en su base electrónica y de chasis con el **Jeep Renegade (BU/BV)** y, parcialmente, con el Jeep Compass (MP). Es una arquitectura **distinta** a las plataformas soportadas actualmente en `commaai/opendbc` dentro de FCA/Stellantis:

- **Grand Cherokee WK2 (2016–2021) / Durango WD:** Plataforma más grande de origen Mercedes-Benz/FCA con arquitectura PowerNet.
- **Chrysler Pacifica RU (2017–2025):** Plataforma RU.
- **Jeep Cherokee KL (2019–2023):** Plataforma CUSW (*Compact US Wide*).
- **Ram 1500 DT / HD:** Plataformas de camionetas full-size.

### Redes multiplexadas confirmadas en Fiat 500X 2019 (Fase 2)

El Fiat 500X utiliza buses **CAN clásicos (ISO 11898)** —no FlexRay cerrado— divididos por dominio y velocidad, con una mezcla de nomenclatura europea Fiat (`C-CAN`, `B-CAN`) y norteamericana Chrysler (`CAN-C`, `CAN-IHS`):

| Bus | Velocidad nominal | Protocolo / Direccionamiento | Módulos principales conectados |
| --- | --- | --- | --- |
| **C-CAN / CAN-C** (segmentos `C-CAN1` / `C-CAN2` según configuración) | **500 kbps** (Alta velocidad) | CAN 2.0B (diagnóstico UDS ISO 15765-4 con **IDs extendidos de 29 bits**, p. ej. `18DA10F1` para ECM y `18DA18F1` para TCM) | `ECM/PCM` (motor), `TCM` (caja ZF 9HP), `ABS/ESC/BSM` (frenos), `EPS` (dirección asistida eléctrica *Dual Drive*), `DTCM` (tracción 4x4), `ORC` (airbags), `DASM` (radar ACC/FCW) y `HALF` (cámara/feedback háptico de carril). |
| **B-CAN / CAN-IHS** | **50 kbps** (B-CAN tolerante a fallos en arquitectura Fiat) / subredes de confort | CAN de baja velocidad | `BCM` (Body Computer Module), `IPC` (tablero de instrumentos), `ETM/RRM` (Uconnect), `HVAC` (climatizador bizona), `RFH` (acceso sin llave), `PAM` (sensores de estacionamiento), `LBSS/RBSS` (radares traseros de punto ciego). |
| **Puerto OBD-II (DLC)** | Aislado mediante **SGW** | ISO 15765-4 (solo lectura pasiva sin desbloqueo) | Enrutado a través del **Security Gateway Module (SGW)** hacia las redes internas `C-CAN` y `B-CAN`. |

> **¿Utiliza CAN-FD?** En el Fiat 500X MY2019 (Fase 2), la red principal de chasis y tren motriz sigue siendo **CAN de alta velocidad de 500 kbps** (CAN 2.0, no CAN-FD ni FlexRay). El principal obstáculo de conectividad no es el medio físico sino el **firewall SGW**, la ausencia de documentación abierta de tramas ADAS/EPS (DBC de control) y la inexistencia de un arnés validado para la cámara/radar de esta plataforma.

---

## 2. Topología lógica y rol del Security Gateway (SGW)

Desde el año modelo **2018** (consolidado en el rediseño Fase 2), FCA incorporó el **Security Gateway Module (SGW)** en la línea Fiat 500X / Jeep Renegade, ubicado físicamente detrás de la parte inferior del tablero, sobre la zona de los pedales / junto al BCM.

```mermaid
flowchart TD
    DLC["Puerto OBD-II (DLC)"] --> SGW["Security Gateway Module (SGW)<br/>Firewall desde MY2018<br/>(Bloquea escritura sin autenticación)"]
    SGW -->|C-CAN 500 kbps| CCAN["Red C-CAN (Tren motriz, chasis y ADAS)"]
    SGW -->|B-CAN 50 kbps| BCAN["Red B-CAN (Carrocería y confort)"]

    CCAN --- ECM["ECM / PCM (Motor)"]
    CCAN --- TCM["TCM (Caja ZF 9HP)"]
    CCAN --- ABS["ABS / ESC (Frenos)"]
    CCAN --- EPS["EPS (Dirección asistida eléctrica)"]
    CCAN --- DTCM["DTCM (Tracción 4x4)"]
    CCAN --- DASM["DASM (Radar frontal: ACC / FCW / AEB)"]
    CCAN --- HALF["HALF / Cámara frontal (LaneSense / LKAS)"]

    BCAN --- BCM["BCM (Body Computer)"]
    BCAN --- IPC["IPC (Tablero)"]
    BCAN --- UCON["Uconnect (ETM / RRM)"]
    BCAN --- BSW["LBSS / RBSS (Punto ciego)"]
```

### Implicancias técnicas del SGW y de los módulos ADAS

1. **Restricción del SGW:** A través del puerto OBD-II estándar, el SGW permite únicamente lecturas pasivas/genéricas (códigos OBD básicos y PIDs de solo lectura). Bloquea escrituras, pruebas bidireccionales, borrado avanzado de DTC, alineaciones PROXI y calibraciones (como la alineación de `DASM`) salvo que se utilice autenticación oficial FCA (p. ej., *AutoAuth* con equipo autorizado).
2. **Integración típica de `openpilot` vs 500X:** En vehículos soportados oficialmente, `openpilot` no inyecta dirección por el OBD-II sino mediante un **arnés dedicado en línea (man-in-the-middle)** en el conector de la cámara frontal o del gateway ADAS, preservando las protecciones originales (AEB/FCW). Para el Fiat 500X no existe tal arnés validado en `comma.ai` ni mapeo público verificado de contadores, checksums o límites de torque de la `EPS` y del módulo `HALF`/`DASM`.
3. **Límite longitudinal de fábrica:** El `DASM` (radar frontal) del 500X MY2019 solo mantiene el ACC activo por encima de **~30 km/h (19 mph)**. Incluso si existiera soporte lateral (como ocurre en otros FCA en `openpilot`, donde el control longitudinal queda en `Stock`), el vehículo no cubriría conducción asistida en tráfico lento ni frenado a cero (*Stop & Go*).

---

## 3. Comparativa técnica: Fiat 500X 2019 Uruguay (Sevel / Italia) vs USDM 2019

Dado que `comma.ai` desarrolla y valida casi toda su base sobre vehículos **USDM (mercado estadounidense)**, las divergencias entre la versión vendida en Uruguay y la norteamericana son determinantes:

| Característica | Fiat 500X 2019 — Uruguay (Sevel / Origen Italia) | Fiat 500X 2019 — Estados Unidos (USDM) | Impacto para compatibilidad ADAS / openpilot |
| --- | --- | --- | --- |
| **Versiones comercializadas** | **Cross Plus 4x4** (nov. 2018) y **Cross** (partida limitada jun. 2019, en 4x2 y 4x4). | **Pop**, **Trekking** y **Trekking Plus**. | Las calibraciones y *fingerprints* de ECU varían por mercado y paquete. |
| **Motorización** | **1.4L MultiAir Turbo** (170 cv / 250 Nm en 4x4; 150 cv en 4x2). | **1.3L FireFly MultiAir III Turbo** (177 hp / 210 lb-ft) estándar en toda la gama 2019 (reemplazó al 1.4T y 2.4L). | Distinta familia de motor y `ECM` (cambia calibración y mensajes de tren motriz). |
| **Transmisión y tracción** | Caja automática **ZF 9HP (9 marchas)** + 4x4 en Cross Plus / Cross 4x4 (y TCT 6 marchas en 4x2). | Caja automática **9 marchas** + AWD estándar en toda la gama MY2019. | Similar en arquitectura de caja en la variante 4x4, pero acoplada a distinto motor. |
| **Control Crucero Adaptativo (ACC)** | De serie en **Cross Plus 4x4** (nov. 2018); **recortado** a crucero convencional en la partida **Cross** (jun. 2019). Opera desde ~30 km/h (sin Stop & Go). | Opcional en Trekking y Trekking Plus mediante el paquete *Advanced Driver Assistance Group* (no disponible en Pop). | Debe verificarse físicamente en la unidad; sin Stop & Go en ambos mercados. |
| **LaneSense (LDW / LKAS)** | Reportado como aviso de cambio de carril en la gama europea renovada; en la ficha local del Cross Plus 2018/2019 destacan FCW+AEB, BSW y ACC, por lo que **su presencia física con torque activo en EPS no está garantizada en todas las unidades UY**. | Opcional dentro del *Advanced Driver Assistance Group* (junto con ACC, FCW+AEB y BSM). | Sin cámara frontal + `HALF`/LKAS de fábrica con torque en `EPS`, no hay base física para control lateral. |
| **Seguridad electrónica (SGW)** | Presente en unidades MY2018+/Fase 2. | Presente desde MY2018 en toda la gama FCA. | Misma barrera de escritura en OBD-II. |
| **Soporte en `comma.ai` / `opendbc`** | **No soportado.** | **No soportado.** | Ninguna variante del 500X (ni UY ni USDM) cuenta con port oficial ni comunitario validado. |

---

## 4. Conclusión documental de arquitectura

Aunque el Fiat 500X 2019 usa CAN estándar (500 kbps en `C-CAN`) y no un bus FlexRay cerrado, **cuatro factores acumulativos descartan una integración segura o viable hoy**:

1. **Sin soporte en `opendbc` / `openpilot`** para la plataforma *Small Wide 4x4* (ni Fiat 500X ni Jeep Renegade).
2. **Presencia del módulo SGW** y ausencia de documentación pública de mensajes de control ADAS/EPS (los datos públicos de `OBDb` son solo lectura diagnóstica de motor/caja).
3. **Divergencia de hardware y calibración** entre el 500X 1.4 MultiAir vendido en Uruguay y el 1.3 FireFly USDM, además del riesgo de ausencia de LaneSense o ACC según el lote (*Cross Plus* vs *Cross*).
4. **Limitación funcional de origen del ACC** (corte debajo de ~30 km/h, sin *Stop & Go*).
