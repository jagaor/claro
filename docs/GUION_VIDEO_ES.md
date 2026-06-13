# 🎬 Guion del vídeo — acciones en ESPAÑOL, narración en INGLÉS

Vídeo de máximo **5 minutos**. Tú haces la grabación y la voz (lo exigen las
reglas). La pantalla se ve en español (ayudas reales de España/Andalucía) y
**tú narras en inglés**, para los jueces.

> 🟦 **HAZ ESTO** = acción en pantalla (en español, para ti)
> 🟩 **SAY THIS** = lo que dices en voz alta, **en inglés** (puedes leerlo tal cual)

> 💡 Consejo: practica una vez leyendo el inglés en alto para coger el ritmo.
> Habla despacio. Los nombres de las ayudas los puedes decir en español
> ("the Ingreso Mínimo Vital") — queda natural y demuestra que es real.

---

## ANTES DE GRABAR (preparación, no se graba)

1. La app ya está abierta en **http://127.0.0.1:8000**.
2. Comprueba que arriba a la derecha el idioma es **Español** y que en
   **"¿Dónde vives?"** pone **"España · Andalucía"**.
3. Cierra otras pestañas y notificaciones. Navegador casi a pantalla
   completa. Si puedes, zoom al 110% (Cmd y +).
4. Para grabar: **`Cmd + Shift + 5`** → *Grabar pantalla completa* → en
   **Opciones** activa el **micrófono** → **Grabar**.

---

## 0:00 – 0:35 · El problema

🟦 **HAZ ESTO:** Quédate en la pantalla de inicio (título grande
*"Cuéntanos tu situación…"* y debajo la caja gris *"🤖 Estás interactuando
con un sistema de IA…"*). No toques nada.

🟩 **SAY THIS:**
> "Every year, billions of euros in social benefits go unclaimed — not
> because people aren't entitled, but because the rules are unreadable for
> exactly the people who need them most. This is Claro, my project for the
> Agents League, in the Reasoning Agents track, on Microsoft Foundry. Claro
> turns benefit rules into verified, cited action plans. And one principle
> rules everything here: the AI is never allowed to guess."

---

## 0:35 – 1:20 · Cuéntale tu situación + el control humano

🟦 **HAZ ESTO:**
1. Señala el desplegable **"¿Dónde vives?" → "España · Andalucía"**.
2. Pulsa el primer ejemplo: **"Ana — madre soltera, en paro (Andalucía)"**
   (se rellena la caja de texto).
3. Pulsa el botón verde **"Comprobar qué me corresponde"**.
4. Aparece **"Paso 1 · ¿Te hemos entendido bien?"** con la cuadrícula de
   datos. Pasa el ratón despacio por un par: bajo cada uno pone
   *"De tus palabras: …"*.

🟩 **SAY THIS:**
> "Ana describes her situation in her own words, in Spanish, and picks where
> she lives: Spain, Andalusia. Watch what happens first: her personal data
> is redacted before anything is processed, and the system extracts the key
> facts. Look — every fact shows the exact words it came from. And something
> the model never touches: Claro *computes* the legal thresholds — the
> guaranteed income for the Ingreso Mínimo Vital, for a three-person
> household — from the IPREM index, in code. Now it pauses. No plan is built
> until Ana confirms what the system understood. The person always has the
> last word."

---

## 1:20 – 2:30 · El razonamiento (lo más importante)

🟦 **HAZ ESTO:**
1. **Baja con la rueda del ratón** hasta **"Paso 2 · Comprobación de
   programas, regla a regla"**.
2. Recorre despacio las **seis tarjetas** (con etiquetas *"✅ Probablemente
   con derecho"*, *"❓ Falta información"*, *"❌ Sin derecho"*).
3. En la tarjeta **"Ingreso Mínimo Vital (IMV)"**, pulsa el enlace pequeño
   **"fuente §2.2"**. Se despliega el texto oficial citado; déjalo a la
   vista un momento.

🟩 **SAY THIS:**
> "Here's the multi-step reasoning, over six real Spanish benefits — state
> and regional, evaluated together. A deterministic rule engine — real code,
> not a language model — checks every requirement: met, not met, or unknown.
> The Ingreso Mínimo Vital: her income is below the guaranteed income Claro
> computed for her household, so — likely eligible. The model explains; the
> code computes. No hallucinated arithmetic, ever. And every requirement
> carries a citation — I click here and I see the exact article of the law,
> with its source: Social Security, the Andalusian government. Notice the
> three-valued logic: the disability pension needs her degree of disability;
> the carer benefit needs to know if she's a carer. Claro doesn't guess — it
> tells you exactly what's missing and which document proves it."

---

## 2:30 – 3:05 · El agente verificador

🟦 **HAZ ESTO:**
1. Señala la **barra gris con el escudo 🛡️** encima de las tarjetas:
   *"Auditoría del verificador: SUPERADA — 36 comprobaciones…"*.
2. Baja hasta **"🔍 Cómo razonaron los agentes (traza completa)"** y
   **púlsalo** para desplegarlo. Se ve la lista de pasos con milisegundos.

🟩 **SAY THIS:**
> "Before anything reaches Ana, a verifier agent audits the others: every
> claim must be backed by a source, each verdict's logic must be consistent,
> and any number in the text that isn't in the evidence is flagged as a
> hallucination and regenerated. Here, thirty-six checks — passed. And this
> is the full reasoning trace: every step of every agent — including the
> threshold computation — in order, with real timings. Reliability you can
> see, not just promise."

---

## 3:05 – 4:00 · Confirmar y el plan

🟦 **HAZ ESTO:**
1. **Sube** hasta **"Paso 1 · ¿Te hemos entendido bien?"**.
2. En el campo **"¿Cuidas de una persona dependiente?"** elige **"sí"**.
3. Pulsa el botón verde **"Los datos son correctos — crear mi plan"**.
4. **Mira las tarjetas:** la de **"Prestación por Cuidados en el Entorno
   Familiar"** cambia de *"❓ Falta información"* a *"✅ Probablemente con
   derecho"*.
5. Baja a **"Paso 3 · Tu plan de acción"**: pasos *"Solicita…"*, los
   **documentos** y los **plazos**. Señala **"Imprimir / guardar este plan"**.

🟩 **SAY THIS:**
> "Ana confirms what Claro understood — and she can correct anything. I tell
> it she does care for a dependent relative… and watch: the Andalusian carer
> benefit recomputes and turns green. And here's her plan, in plain Spanish:
> what to apply for, in what order, which documents — grouped without
> repeats across the IMV, the energy bonus and the regional aid — and which
> deadlines. She can print it and walk into an office with it."

---

## 4:00 – 4:40 · Ayudas reales, accesibilidad e idiomas

🟦 **HAZ ESTO:**
1. **Sube arriba del todo.** Abre el desplegable **"¿Dónde vives?"** para que
   se vean **"Spain · Madrid · próximamente"** y las demás. Ciérralo.
2. Pulsa **"Modo lectura fácil"** (arriba dcha.): el texto se simplifica.
   Púlsalo de nuevo para desactivar.
3. Pulsa **"Alto contraste"**: colores negro/amarillo. Púlsalo de nuevo.
4. Cambia el selector **🌐 Idioma a "English"**: toda la interfaz pasa a
   inglés al instante.

🟩 **SAY THIS:**
> "And this is real: by default, Spain and Andalusia, with six real benefits
> — the Ingreso Mínimo Vital, the energy bonus, the non-contributory
> pension, the Andalusian minimum income — each citing its official 2025
> source. State and regional aid stack, exactly as entitlements really do,
> and other regions are one corpus away. Accessibility is the product:
> easy-read mode generated by the agents themselves, high contrast, full
> keyboard, screen readers. And it's fully bilingual — because language is
> an access barrier too."

---

## 4:40 – 5:00 · Cierre

🟦 **HAZ ESTO:** Vuelve a la pantalla de inicio (o deja el plan a la vista).

🟩 **SAY THIS:**
> "Five agents, a rule engine that can't hallucinate, a verifier that trusts
> no one, and a person who always has the last word. Claro: benefits, made
> clear. Thank you."

---

## DESPUÉS DE GRABAR

1. Detén la grabación (botón ⏹ en la barra de arriba). El vídeo se guarda en
   el **Escritorio**.
2. Comprueba que dura **menos de 5 minutos** y que se oye tu voz.
3. Súbelo a **YouTube** (puede ser "Oculto/No listado") y copia el enlace.
4. Pega el enlace en el **formulario de entrega** y en el **README**
   (busca `REPLACE-WITH-YOUR-VIDEO-LINK`).

**Consejos:** sin música de fondo (derechos de autor). Si una frase sale mal,
respira y repítela; luego cortas. Una sola toma seguida también vale.
