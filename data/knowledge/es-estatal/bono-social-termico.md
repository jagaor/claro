---
id: es-bono-termico
name: Bono Social Térmico
country: España
region: ""
level: estatal
corpus: es-estatal
locale: es
currency: EUR
category: energy
summary: Ayuda anual para gastos de calefacción, agua caliente y cocina de hogares vulnerables.
benefit: "Pago único anual de entre 40 € y 372 € según zona climática y grado de vulnerabilidad (2025)"
apply_url: https://www.miteco.gob.es/es/energia/bono-social-termico.html
source_url: "https://www.miteco.gob.es/es/energia/bono-social-termico.html"
source_date: "2025"
documents:
  - No requiere trámite si ya eres beneficiario del bono social eléctrico
  - Datos bancarios comunicados a tu comercializadora de referencia
deadline_note: "Concesión automática a beneficiarios del bono eléctrico; se abona una vez al año (primer trimestre)."
eligibility:
  any_of:
    - fact: monthly_income_eur
      op: lte
      value_fact: bono_electrico_limite_renta_eur
      cite: "§2.1"
      label: "Cumples el umbral de renta del bono social eléctrico (vía principal de acceso)"
    - fact: monthly_income_eur
      op: lt
      value_fact: imv_renta_garantizada_eur
      cite: "§2.2"
      label: "Eres perceptor del Ingreso Mínimo Vital (acceso directo)"
---

# Bono Social Térmico

> Información elaborada para una demostración a partir de fuentes oficiales
> (MITECO, datos 2025). **Verifica siempre los requisitos vigentes antes de
> actuar.**

## 1. Objeto

### §1.1 Para qué sirve
El bono social térmico es una ayuda anual del Estado para cubrir gastos de
calefacción, agua caliente sanitaria y cocina en hogares vulnerables.

## 2. Requisitos

### §2.1 Vía bono social eléctrico
Son beneficiarios quienes lo eran del bono social eléctrico a 31 de diciembre
del año anterior. Por eso Claro comprueba el mismo umbral de renta.

### §2.2 Vía Ingreso Mínimo Vital
Los perceptores del IMV acceden directamente al bono social térmico.

## 3. Cuantía

### §3.1 Importe
El importe oscila entre 40 € y 372 € al año según la zona climática de
residencia y el grado de vulnerabilidad.

## 4. Cómo solicitarlo

### §4.1 Procedimiento
No requiere solicitud: se concede automáticamente a quienes cumplen los
requisitos. Basta con tener los datos bancarios comunicados a la
comercializadora de referencia.

## 5. Plazos

### §5.1 Abono
Se abona una sola vez al año, normalmente durante el primer trimestre del año
siguiente al que corresponde la ayuda.
