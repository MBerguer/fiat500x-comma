# 06 — Guía de Inspección del Conector de Cámara Frontal (`HALF`) y Esquemas de Referencia

> **Objetivo:** Identificar de forma segura y no destructiva el **modelo exacto de cámara frontal (`HALF`)** y su **conector físico** detrás del espejo retrovisor del Fiat 500X 2019, para saber si coincide con los conectores ya documentados en `commaai/hardware` (**FCA**, **FCA ProMaster/Atlantis** o **VW_A / Bosch MPC2**).

---

## 1. Esquemas oficiales descargados en este repositorio

Se descargaron los tres planos oficiales de `commaai/hardware` para comparación visual directa (están en [`docs/assets/`](assets/)):

| Candidato | Archivo local | Conector lado cámara (`TO CAMERA`) | Forma física rápida para reconocerlo a simple vista |
| --- | --- | --- | --- |
| **1. FCA estándar** (Pacifica / Grand Cherokee / Cherokee CUSW) | [`FCA_Harness.pdf`](assets/FCA_Harness.pdf) | **Molex `034824-0124`** (12 pines) | **Asimétrico (4 arriba + 8 abajo):** fila superior con 2 pines a la izquierda, traba al centro, 2 pines a la derecha (`1..4`); fila inferior continua de 8 pines (`5..12`). |
| **2. FCA Atlantis / ProMaster** (PR `commaai/hardware#34` / `opendbc#4061`) | [`FCA_Promaster_Harness.pdf`](assets/FCA_Promaster_Harness.pdf) | **Molex `034824-0124`** (12 pines) | **Mismo conector físico** que FCA estándar, pero con **2 señales intercambiadas** (`IGN` y `CAN2_H`). |
| **3. VW / Bosch MPC2** (usado en Alfa Romeo Stelvio/Giulia PR `#1251`) | [`VW_Harness.pdf`](assets/VW_Harness.pdf) | **VW `8Z0-972-112`** (12 pines, terminales TE `5-928999-1`) | **Simétrico rectangular (2 filas de 6 pines):** `1..6` abajo y `7..12` arriba, sin "hueco" asimétrico de 4+8. |

> **ADVERTENCIA ELÉCTRICA CRÍTICA:** Como `FCA_Harness` y `FCA_Promaster_Harness` usan el **mismo conector físico Molex 12 pines** pero tienen **`IGN (+12V)` y `CAN_H` en cavidades distintas**, **NUNCA** enchufes un arnés comercial FCA a la cámara del 500X sin medir primero con multímetro qué pin es `GND`, cuál es `+12V IGN` y cuáles son el par trenzado `C-CAN High / Low`. Invertir `+12V` sobre una línea CAN puede dañar permanentemente la cámara o el adaptador.

---

## 2. Instrucciones paso a paso para destapar la carcasa detrás del espejo retrovisor

### Materiales necesarios
- 1 palanca plástica de desmontaje de tapizados (*plastic trim tool*). **No usar destornilladores metálicos** (pueden rajar el parabrisas o marcar los plásticos).
- Linterna / luz del celular.
- Celular para sacar fotos en macro.

### Procedimiento seguro
1. **Contacto completamente APAGADO (`OFF`)** y llave fuera del vehículo (esperar 2–3 minutos a que los módulos entren en reposo).
2. **Ubicar la costura de la carcasa plástica** que envuelve el soporte del espejo retrovisor y la cámara frontal contra el parabrisas.
   - En el Fiat 500X con cámara ADAS, la carcasa suele estar formada por **dos mitades encastradas** (divididas verticalmente al centro o en tapa superior + collar inferior alrededor del brazo del espejo).
3. **Separar las trabas plásticas con suavidad:**
   - Insertar la palanca plástica en la unión central (o en el borde superior donde toca el tapizado del techo) y hacer palanca suave hacia afuera para destrabar los clips a presión.
   - No tirar con fuerza hacia abajo ni hacia atrás si ofrece resistencia: revisar con linterna dónde queda una traba agarrada.
4. **Retirar la tapa sin tocar la lente ni mover el soporte metálico de la cámara:**
   - **Importante:** No aflojar ni mover la cámara de su soporte pegado al vidrio (si se desalinea, requiere calibración de cámara `HALF` en taller).
   - Solo buscás **exponer visualmente** la etiqueta de la cámara y el conector eléctrico que entra en ella.
   - Si querés ver los pines internos, desconectá el enchufe presionando su traba plástica únicamente con el contacto en `OFF` (nunca pongas contacto con la cámara desconectada para evitar grabar códigos de falla en el tablero).

---

## 3. Checklist de fotos clave para identificar todo al 100 %

Sacá **4 fotos nítidas** (buena luz / enfoque macro) y pasámelas cuando las tengas:

1. **Foto 1 — Etiqueta de la cámara (`HALF`):**
   Que se lea el **número de parte Mopar/Fiat** (p. ej. `68445456AA`, `68589073AA`, `52061988`, `52130429` o similar) y el fabricante (Bosch, Continental, TRW/ZF, Mobileye, etc.).
2. **Foto 2 — Vista del conector enchufado + colores de cables:**
   Tomada desde el lado por donde entran los cables al conector, para contar cuántos cables están poblados y ver **qué par está trenzado** (los cables de `C-CAN` siempre vienen trenzados entre sí; típicamente en FCA son colores claros/finos trenzados, mientras que `+12V` y `GND` suelen ser ligeramente más gruesos o de color liso/negro).
3. **Foto 3 — Frente del conector (si lo desconectás en `OFF`) o zócalo de la cámara:**
   Para contar exactamente las cavidades (ej. `4+8` asimétrico vs `6+6` simétrico vs 8 pines) y ver las guías plásticas (*keying*).
4. **Foto 4 — Vista general de la zona del espejo sin tapa:**
   Para ver si hay un solo conector en la cámara o un segundo conector para el sensor de lluvia/luz y espejo fotocromático.

---

## 4. Verificación eléctrica pasiva (opcional, solo con multímetro)

Si además querés confirmar el pinout exacto de alimentación y CAN con un multímetro (sin conectar nada externo al bus):

1. **Con contacto en `OFF` y conector desconectado (midiendo del lado del cableado del auto):**
   - **Continuidad a masa (`GND`):** medir continuidad entre cada pin y un tornillo metálico de carrocería (debería dar `< 1 Ω` en el pin de masa).
   - **Resistencia del bus `C-CAN`:** medir resistencia (`Ω`) entre los dos cables **trenzados** del conector (con la cámara desconectada, un bus CAN terminado en ambos extremos marca **~60 Ω**, o **~120 Ω** si la cámara es uno de los nodos terminadores).
2. **Con contacto en `MAR` (solo si el conector está desconectado, sin tocar pines entre sí):**
   - Medir voltaje DC respecto a masa en el cable más grueso no trenzado para confirmar **`+12V IGN`** (0 V en `OFF`, ~12–12,5 V en `MAR`).
   - En los cables trenzados `C-CAN`, un multímetro DC suele leer aproximadamente **~2,5 V** (`CAN-H` ~2,6–2,8 V y `CAN-L` ~2,2–2,4 V).

Con las 4 fotos + esas 3 lecturas de multímetro podemos confirmar en minutos:
- Qué conector exacto lleva tu Fiat 500X 2019.
- Si existe un arnés de `comma.ai` compatible directo (o con remapeo de pines como en `FCA_Promaster_Harness.pdf`).
- Si te conviene empezar la captura pasiva en Cabana desde el conector de la cámara `HALF` (en línea, evitando el SGW del puerto OBD-II).
