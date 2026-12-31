# 01 — Checklist Visual No Invasivo: Fiat 500X 2019 4x4 (Uruguay)

> **Regla de seguridad:** Todas las comprobaciones de esta lista son **100 % visuales o mediante menús de fábrica**. No requiere desarmar plásticos, desconectar fichas, conectar interfaces OBD ni intervenir el cableado del vehículo.

---

## 1. Contexto crítico para unidades comercializadas en Uruguay

En Uruguay, el importador oficial (**Sevel Uruguay S.A.**) comercializó el Fiat 500X importado desde la planta de **Melfi (Italia)** en partidas acotadas con diferencias relevantes de equipamiento respecto a EE. UU. y entre lotes locales:

- **Lote Cross Plus 4x4 (lanzamiento nov. 2018 / MY2019):** Motor 1.4 MultiAir Turbo 170 cv + caja automática ZF de 9 marchas (AT9) + tracción 4x4. Incluía **ACC**, **FCW con AEB** y **BSW** (punto ciego).
- **Lote Cross (partida limitada jun. 2019):** Incorporó variantes 4x2 (150 cv TCT) y 4x4 (170 cv AT9), pero con **recortes de seguridad activa** (en particular, crucero convencional en lugar de ACC en las variantes sin el paquete completo).

Por esta razón, **no debe asumirse** que toda unidad 2019 4x4 en Uruguay posee LaneSense o ACC solo por el año modelo.

---

## 2. Checklist de inspección visual y de cabina

Complete cada casilla observando directamente el vehículo (con el motor detenido y contacto en `MAR` únicamente para revisar el tablero y Uconnect):

### A. Dirección activa y mantenimiento de carril (LaneSense / LKAS)

- [ ] **Botón en la punta de la palanca izquierda (señalero/luces):**
  Observar el extremo de la palanca multifunción izquierda en la columna de dirección.
  - **Con LaneSense:** Tiene un pulsador físico en la punta con el ícono de un auto entre dos líneas de carril.
  - **Sin LaneSense:** La punta de la palanca es ciega (sin botón) o carece del ícono de carril.
- [ ] **Cámara frontal en el parabrisas (detrás del espejo retrovisor):**
  Mirar desde el exterior hacia la zona superior central del parabrisas (detrás del retrovisor interior).
  - **Con cámara ADAS (módulo HALF / cámara frontal):** Se distingue un recorte trapezoidal/triangular oscuro en el serigrafiado del vidrio con una lente óptica mirando hacia adelante (independiente del sensor circular pequeño de lluvia/luz).
- [ ] **Testigo en el tablero (IPC) y menú en Uconnect:**
  Con el contacto en `MAR`, ingresar en **Uconnect -> Ajustes (Settings) -> Seguridad y Asistencia a la Conducción (Safety & Driving Assistance)**.
  - Confirmar si figuran las opciones de **LaneSense / Aviso de cambio de carril** (sensibilidad y fuerza de asistencia al volante: *Baja / Media / Alta*).
  - **Nota clave:** Si el menú solo permite alertas sonoras/visuales pero no muestra ajuste de *fuerza / torque* o no aplica corrección en el volante al pisar una línea sin señalero (> ~60 km/h), el vehículo no cuenta con la función LKAS activa esperada.

### B. Control Crucero Adaptativo (ACC) y Radar Delantero

- [ ] **Radar rectangular en el paragolpes delantero:**
  Inspeccionar la parrilla inferior del paragolpes delantero (habitualmente centrado o ligeramente desplazado en la toma de aire inferior).
  - **Con radar frontal (DASM / ACC + FCW):** Se observa una tapa plástica lisa y rectangular (sin rejilla perforada) que cubre el sensor de radar de ondas milimétricas.
  - **Sin radar:** La rejilla inferior es continua/abierta sin el bloque rectangular cerrado.
- [ ] **Botonera derecha del volante:**
  Revisar el bloque de botones del control crucero en el radio derecho del volante.
  - **Con ACC:** Además de los botones de crucero (`ON/OFF`, `SET+`, `SET-`, `RES`, `CANC`), incluye botones específicos de **distancia de seguimiento** (ícono de vehículo con barras horizontales de distancia / ajuste de brecha) y/o un botón dedicado para activar ACC distinto del crucero convencional.
  - **Solo crucero convencional:** No existen controles de distancia de seguimiento.
- [ ] **Menú de colisión frontal (FCW / AEB):**
  En **Uconnect -> Ajustes -> Seguridad y Asistencia**, verificar si aparece **Forward Collision Warning (FCW)** con opciones de *Solo aviso* o *Aviso + Frenado Activo*.
- [ ] **Limitación de fábrica conocida del ACC (no es falla):**
  En el Fiat 500X 2019, el ACC de fábrica opera a partir de **~30 km/h (19 mph)** y se desconecta por debajo de ese umbral; **no ofrece función Stop & Go** en tráfico urbano lento.

### C. Identificación de versión, mercado y VIN (sin escáner)

- [ ] **Localizar el VIN de 17 caracteres:**
  Visible en la esquina inferior del parabrisas (lado conductor), en la placa del pilar B / vano motor y en la libreta de propiedad.
  - Verificar el prefijo **`ZFA`** (Fiat Italia) y los caracteres de plataforma **`334`** (código de proyecto del Fiat 500X, fabricado en Melfi).
  - Verificar el **10.º carácter del VIN** (año modelo): `J` = 2018, `K` = 2019, `L` = 2020.
- [ ] **Identificación visual de Fase 1 vs Fase 2 (restyling 2018/2019):**
  - **Fase 2 (MY2019 rediseño):** Ópticas delanteras con firma diurna LED en anillo/C (halógenas o Full LED según mercado), faros traseros con centro color carrocería (aro luminoso hueco) y nuevo volante con tablero actualizado.
  - **Fase 1 (pre-restyling vendido como stock 2018/2019 en algunos mercados):** Faros traseros rojos macizos (sin el centro hueco color carrocería) y faros delanteros redondeados Bi-Xenón/halógenos con DRL separado abajo.
- [ ] **Verificación de código de versión / hoja de equipamiento (*Build Sheet*):**
  1. Consultar la etiqueta de equipamiento / manual de garantía entregado por **Sevel Uruguay** (código comercial *Cross* vs *Cross Plus* y código de motor `1.4 MultiAir 170 cv` vs `1.3 FireFly`).
  2. Consultar el VIN `ZFA334...` de forma pasiva en catálogos públicos de equipamiento FCA/Mopar o portales de despiece OEM (p. ej., Mopar Owner Site, iSeeCars Fiat Build Sheet o catálogos OEM por VIN como 7zap) para confirmar los códigos de opción de fábrica (*Sales Codes*) de ACC, FCW y LaneSense.
- [ ] **Confirmación visual indirecta de generación SGW (sin tocar cableado):**
  Toda unidad **Fase 2 (MY2018+ / MY2019)** de la plataforma FCA Small Wide incorpora el módulo **Security Gateway (SGW)** detrás del tablero inferior, por encima de la pedalera/BCM. No es necesario desmontar paneles para asumir su presencia en un MY2019.

---

## 3. Plantilla rápida de registro de la unidad

| Ítem verificado | Resultado (Sí / No / N/A) | Observaciones |
| --- | --- | --- |
| VIN (`ZFA334...`) y 10.º dígito (`K` = 2019) | | |
| Carrocería Fase 2 (faros traseros centro hueco) | | |
| Motorización (1.4 MultiAir 170 cv / otro) | | |
| Botón LaneSense en punta de palanca izquierda | | |
| Cámara frontal ADAS en parabrisas | | |
| Menú LaneSense con ajuste de torque en Uconnect | | |
| Radar rectangular en paragolpes delantero | | |
| Botones de distancia ACC en volante derecho | | |
| Menú FCW / AEB en Uconnect | | |

---

## 4. Interpretación del resultado

- **Si faltan LaneSense o el radar ACC:** La unidad carece del hardware base de fábrica que `openpilot` exige como prerrequisito mínimo en cualquier vehículo.
- **Incluso si ambos están presentes:** El Fiat 500X 2019 **sigue sin tener soporte oficial ni comunitario validado** en `comma.ai` / `opendbc`, y presenta bloqueos de arquitectura (SGW, plataforma Small Wide 4x4 sin arnés validado ni DBC de control ADAS, y ACC limitado a > 30 km/h). Ver [02 — Arquitectura electrónica](02-arquitectura-electronica-500x.md) y [03 — Seguimiento de repositorios](03-seguimiento-repositorios.md).
