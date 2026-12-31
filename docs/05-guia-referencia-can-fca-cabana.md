# 05 — Guía de Referencia CAN FCA para Análisis Pasivo en Cabana (Fiat 500X 2019)

> **Alcance estrictamente pasivo (solo lectura):** Esta guía sirve para **decodificar logs CAN grabados en modo silencioso (`read-only`)** usando Cabana, tomando como referencia los DBCs públicos ya presentes en `commaai/opendbc` para arquitecturas hermanas de FCA/Fiat. No contiene instrucciones para inyectar tramas ni puentear protecciones de seguridad.

---

## 1. Hallazgos confirmados en la unidad Fiat 500X 2019 4x4 (Uruguay)

A partir de las pruebas funcionales en ruta con el equipamiento de fábrica (sin intervención electrónica), se confirmaron cuatro datos técnicos clave:

| Comportamiento observado | Valor / Detalle | Significado técnico para el port |
| --- | --- | --- |
| **LaneSense en blanco → verde** | Activa por encima de **~63 km/h** (`~39 mph`) | Coincide exactamente con el piso de velocidad de **`39 mph` (62,8 km/h)** documentado en `opendbc` para EPS FCA MY2019+ (Grand Cherokee 2019–21, Pacifica 2019–25). En esos modelos el límite lo impone el firmware de la `EPS` o la lógica de activación de `HALF`. |
| **Corrección en el borde del carril** | Ícono naranja / parpadeo + *forceback* hacia el centro | Confirma que la cámara frontal (`HALF`) envía comandos de **torque activo** hacia la `EPS` sobre `C-CAN`. El hecho de que de fábrica solo corrija al pisar la línea (y no centre continuamente) es el comportamiento normal de FCA LaneSense; `openpilot` justamente reemplaza ese pulso por centrado continuo. |
| **Aviso de manos en el volante** | A los **5–10 segundos** sin tocar el volante, alerta visual + sonora | Confirma que la `EPS` publica activamente la señal de **torque del conductor (`DRIVER_TORQUE`)** y que la cámara (`HALF`) publica mensajes de **HUD / alertas** en el bus. |
| **Control Crucero Adaptativo (ACC)** | Se activa desde **~30 km/h (19 mph)** y se desactiva solo cerca de **~15 km/h (~9–10 mph)** | Confirma ACC sin *Stop & Go* por hardware/calibración del radar (`DASM`). En modo longitudinal `Stock`, `openpilot` delega aceleración y freno a este ACC original. |

---

## 2. Mapa de referencia: las 3 familias CAN de FCA en `commaai/opendbc`

Al analizar tus primeros logs pasivos del Fiat 500X 2019 en **Cabana**, no arrancás de cero. En `commaai/opendbc` existen hoy **tres familias FCA** que comparten ADN directo con Fiat Italia y Jeep:

1. **`fca_giorgio.dbc`** (en `master` + PR [`#1251`](https://github.com/commaai/opendbc/pull/1251), Alfa Romeo Stelvio/Giulia — ingeniería Fiat/Alfa Italia).
2. **`fca_atlantis.dbc`** (en PR [`#4061`](https://github.com/commaai/opendbc/pull/4061), Ram ProMaster / Fiat Ducato / Jeep Renegade 2022+ / Fiat Fastback).
3. **`chrysler_cusw.dbc`** (en `master`, Jeep Cherokee 2019–2023 — plataforma CUSW).

### Tabla comparativa de IDs CAN clave a buscar en Cabana

| Señal / Función | `fca_giorgio.dbc` (Alfa / FCA Italia) | `fca_atlantis.dbc` (PR #4061 — Renegade/Ducato) | `chrysler_cusw.dbc` (Jeep Cherokee CUSW) | Qué verificar en tu log pasivo del 500X |
| --- | --- | --- | --- | --- |
| **Comando lateral (`HALF` → `EPS`)** | **`0x1F6`** (`LKA_COMMAND`, len 8, `LKA_TORQUE` `7\|11@0+ (1,-1024)`) | **`0x1F6`** (`LKA_COMMAND`, len 4, `7\|11@0+ (1,-1024)`) y **`0x117`** (`LKA_COMMAND_2`, len 4, `7\|12@0+ (1,-2048)`) | **`0x1F6`** (`LKAS_COMMAND`, len 4, `STEERING_TORQUE` `7\|11@0+ (1,-1024)`, `LKAS_CONTROL_BIT` bit 12) | **Primer ID a inspeccionar:** `0x1F6` aparece en **las tres** arquitecturas FCA. Buscar si cambia justo cuando LaneSense aplica *forceback*. |
| **Ángulo y velocidad de volante (`EPS`)** | **`0x0DE`** (`EPS_1`, len 6, `STEERING_ANGLE` `5\|14@0+ (0.1,-716.8)`) | **`0x0DE`** (`EPS_1`, len 6, idéntico a Giorgio) | **`0x1EE`** (`STEERING`, len 6, `STEER_ANGLE` `5\|14@0+ (0.1,-720)`) | Mover el volante parado en contacto/`MAR` o a baja velocidad: te dice de inmediato si tu 500X usa numeración **Giorgio/Atlantis (`0x0DE`)** o **CUSW (`0x1EE`)**. |
| **Torque del conductor (`EPS`)** | **`0x106`** (`EPS_2`, len 7, `DRIVER_TORQUE` `23\|11@0+ (1,-1024)`) + **`0x122`** (`EPS_3`, len 4, `EPS_TORQUE`) | **`0x106`** (`EPS_2`, len 7, idéntico a Giorgio) | **`0x1EC`** (`EPS_STATUS`, len 8, `TORQUE_DRIVER`, `TORQUE_MOTOR`, `LKAS_STATE`, `LKAS_FAULT`) | Aplicar fuerza suave al volante a izquierda y derecha y verificar el salto simétrico alrededor de `0` (offset `-1024`). |
| **Velocidad de las 4 ruedas (`ABS`)** | **`0x0EE`** (`ABS_1`, len 8, 4 ruedas `0.017 m/s`) | **`0x0EE`** (`ABS_1`, len 8, 4 ruedas `0.017361 m/s`) | **`0x2E6`** (delanteras) y **`0x2E4`** (traseras) (`0.0087`) | Contrastar la curva contra la velocidad GPS del recorrido. |
| **Freno / Pedal de freno (`ABS`)** | **`0x0FA`** (`ABS_3`, `BRAKE_PEDAL_SWITCH`) + **`0x101`** (`ABS_6`, `VEHICLE_SPEED`, presión) | **`0x0FA`** (`ABS_3`, brake + señaleros) + **`0x101`** (`ABS_6`, `ACC_BRAKE`, velocidad) | **`0x1E4`** (`BRAKE_1`), **`0x2E2`** (`BRAKE_2`), **`0x1E8`** (`BRAKE_3`) | Pisar y soltar el freno repetidamente para validar el bit de interruptor de freno humano. |
| **Pedal de acelerador (`ECM`)** | **`0x0FC`** (`ENGINE_1`, `ACCEL_PEDAL` `20\|8@0+ (0.4,0)`) | **`0x0FC`** (`ENGINE_1`) y **`0x0DC`** (`ENGINE_2`, `ACCEL_PEDAL_USER`) | **`0x1FE`** (`ACCEL_GAS`, `GAS_HUMAN`, `ACC_ACTIVE`) | Pisar el acelerador progresivamente en recta. |
| **Botones de crucero / ACC** | **`0x2FA`** (len 3) | **`0x2FA`** (`ACC_BUTTON`, len 4) | **`0x2FA`** (`CRUISE_BUTTONS`, len 3) | **`0x2FA` también se repite en las tres familias.** Presionar `ACC ON/OFF`, `SET+`, `SET-`, `CANC`, `RES` y distancia. |
| **Estado del ACC y HUD** | **`0x5A2`** (`ACC_1`, `HUD_SPEED`, `CRUISE_STATUS`) | **`0x4AF`** (`ACC_3`), **`0x5E4`** (`ACC_4`, `CRUISE_ENGAGED`, `ACC_SET_SPEED_KPH`) | **`0x3EE`** (`ACC_HUD`), **`0x2EC`** (`ACC_CONTROL`), **`0x5DC`** (`DAS_6`), **`0x5E4`** (`LKAS_HEARTBIT`) | Activar ACC > 30 km/h, subir/bajar velocidad objetivo y dejar que cancele a ~15 km/h. |
| **HUD / Alertas de LaneSense** | **`0x4AE`** (`LKA_HUD_1`), **`0x547`** (`LKA_HUD_2`) | **`0x547`** (`LKA_HUD_2`), **`0x5A2`** (`LKA_HUD_3`, `HANDS_OFF_WHEEL`, `LANE_CENTER_*`) | **`0x5DC`** (`DAS_6`, `LKAS_ICON_COLOR`, `LKAS_LANE_LINES`, `LKAS_ALERTS`) | Observar transiciones blanco → verde (~63 km/h) → naranja → aviso de manos (5–10 s). |
| **Señaleros / Guiños (`BCM`)** | **`0x73E`** (`BCM_1`, bits 16 y 17) | **`0x73E`** (`BCM_1`) y **`0x0FA`** (`ABS_3`, bits 8 y 9) | **`0x4F0`** (`STEERING_LEVERS`, `TURN_SIGNALS`) | Activar guiño izquierdo y derecho (toque rápido y trabado). |

---

## 3. Algoritmos de Checksum (CRC-8) y Contadores en FCA

Todos los mensajes críticos (`EPS`, `ABS`, `ECM`, `LKA_COMMAND`) en estas tres arquitecturas incluyen en sus últimos bytes un **contador de 4 bits (`COUNTER`, `0..15`)** y un **checksum de 8 bits (`CHECKSUM`)** basado en **CRC-8 SAE J1850** (polinomio `0x1D`):

1. **Variante Chrysler / CUSW (`chrysler_checksum` en `opendbc/car/chrysler/chryslercan.py`):**
   - `CRC-8 SAE J1850` estándar: `init = 0xFF`, `final XOR = 0xFF`.
2. **Variante FCA Giorgio / Italia (`fca_giorgio_checksum` en `opendbc/car/chrysler/chryslercan.py`):**
   - `CRC-8 SAE J1850` con `init = 0x00` y **XOR final específico por ID de mensaje**:
     - `0x0DE` → `crc ^ 0x10`
     - `0x106` → `crc ^ 0xF6`
     - `0x122` → `crc ^ 0xF1`
     - Resto por defecto → `crc ^ 0x0A`

Cuando captures tu primer log pasivo en Cabana, probar cuál de estas dos variantes valida el byte final de `0x0DE` / `0x106` / `0x1F6` te confirmará inmediatamente la familia exacta de checksum que usa tu 500X.

---

## 4. Plan de prueba para tu primera captura pasiva (en Cabana)

Cuando tengas el hardware en modo **solo lectura** conectado al bus `C-CAN` (sin transmitir ninguna trama), grabá una secuencia corta (~5–10 minutos) ejecutando eventos claros y separados para facilitar el etiquetado en Cabana:

1. **En parado (contacto `MAR` o motor regulando en `P`):**
   - Girar el volante 90° a izquierda, centro, 90° a derecha (identifica `STEERING_ANGLE` y `DRIVER_TORQUE`).
   - Pisar y soltar el pedal de freno 3 veces (identifica `BRAKE_PEDAL_SWITCH` y presión).
   - Activar guiño izquierdo, centro, guiño derecho (identifica `BCM_1` / `STEERING_LEVERS`).
   - Presionar botones del volante de ACC (`ON/OFF`, distancia) y el botón de LaneSense de la palanca izquierda.
2. **En ruta despejada (> 65 km/h):**
   - Encender ACC a 70–80 km/h, subir +5 km/h, bajar -5 km/h, cancelar y retomar (`RES`).
   - Con LaneSense en **verde (> 63 km/h)**, acercarse controladamente a la línea izquierda y luego a la derecha para provocar el *forceback* naranja: eso hará "saltar" en Cabana exactamente la señal de torque en **`0x1F6`** (o su equivalente) y los estados de **`LKA_HUD`**.
   - Dejar de aplicar torque 5–10 s (con las manos listas cerca del volante en tramo recto y seguro) para registrar el bit de **alerta de manos** en el HUD.

---

## 5. Próximos puntos de investigación documental antes de tocar cables

1. **Esquema eléctrico / pinout del conector de la cámara `HALF` (Fiat 500X Type 334 MY2019):**
   Confirmar cantidad de pines, alimentación (`+12V` / `GND`) y pares `C-CAN High / Low` que entran y salen de la cámara frontal para saber si coincide con el conector **FCA estándar**, el **FCA modificado de `commaai/hardware#34`** (2 pines reubicados en PR `#4061`) o el **`VW_A`** usado en Alfa Romeo Giorgio (`#1251`).
2. **Comprobar en el log pasivo si el umbral de ~63 km/h (39 mph) lo impone la cámara `HALF` o la `EPS`:**
   En los logs pasivos podrás ver si por debajo de 63 km/h la `EPS` reporta un bit de estado (`LKAS_STATE` / disponibilidad) en `0` o si simplemente la cámara `HALF` deja de solicitar torque debajo de 63 km/h.
