---
id: es-and-rmisa
name: Renta Mínima de Inserción Social en Andalucía (RMISA)
country: España
region: Andalucía
level: autonomica
corpus: es-andalucia
locale: es
currency: EUR
category: income
summary: Prestación de la Junta de Andalucía para familias en situación de pobreza o exclusión social.
benefit: "Renta mensual ligada a la pensión no contributiva (base ≈ 658,82 €/mes en 2025), +30% por miembro de la unidad familiar hasta el 220%, +22% adicional en familias monoparentales o con discapacidad"
apply_url: https://www.juntadeandalucia.es/organismos/inclusionsocialjuventudfamiliaseigualdad
source_url: "https://www.juntadeandalucia.es/organismos/inclusionsocialjuventudfamiliaseigualdad/areas/inclusion/rmi.html"
source_date: "2025"
documents:
  - DNI/NIE de los miembros de la unidad familiar
  - Certificado de empadronamiento histórico (mínimo 1 año en Andalucía)
  - Resolución denegatoria del Ingreso Mínimo Vital (salvo excepciones)
  - Inscripción como demandante de empleo no ocupada (DARDE)
deadline_note: "Solicitud todo el año ante la Junta de Andalucía; requiere haber solicitado antes el IMV."
eligibility:
  all_of:
    - fact: age
      op: gte
      value: 25
      cite: "§2.1"
      label: "Tienes al menos 25 años"
    - fact: age
      op: lte
      value: 64
      cite: "§2.1"
      label: "Tienes 64 años o menos"
    - fact: residency_years
      op: gte
      value: 1
      cite: "§2.2"
      label: "Estás empadronado/a en Andalucía desde hace al menos 1 año"
    - fact: employment_status
      op: eq
      value: unemployed
      cite: "§2.3"
      label: "Estás inscrito/a como demandante de empleo no ocupada"
    - fact: monthly_income_eur
      op: lt
      value_fact: imv_renta_garantizada_eur
      cite: "§2.4"
      label: "Tus ingresos están por debajo de la cuantía garantizada de tu unidad familiar"
---

# Renta Mínima de Inserción Social en Andalucía (RMISA)

> Información elaborada para una demostración a partir de fuentes oficiales
> (Junta de Andalucía, datos 2025). **Verifica siempre los requisitos y
> cuantías vigentes con la Junta de Andalucía antes de actuar.**

## 1. Objeto

### §1.1 Para qué sirve
La RMISA es la prestación de la Junta de Andalucía dirigida a familias en
situación de pobreza, exclusión social o riesgo de estarlo, orientada a la
inserción social y laboral.

## 2. Requisitos

### §2.1 Edad
La persona solicitante debe tener entre 25 y 64 años.

### §2.2 Residencia en Andalucía
La unidad familiar debe estar empadronada en Andalucía con al menos un año de
antelación a la solicitud.

### §2.3 Demandante de empleo
La persona solicitante (y las personas mayores de 16 años de la unidad
familiar) deben estar inscritas como demandantes de empleo no ocupadas.

### §2.4 Umbral de ingresos
Los ingresos de la unidad familiar deben ser inferiores a la cuantía
garantizada que le corresponde. Esa cuantía parte del importe de la pensión
no contributiva (≈ 658,82 €/mes en 2025) y se incrementa un 30% por miembro
hasta el 220%. Claro calcula este umbral según el tamaño de tu unidad
familiar.

> Nota: con carácter general se exige haber solicitado antes el Ingreso
> Mínimo Vital y haber obtenido resolución denegatoria, salvo excepciones.

## 3. Cuantía

### §3.1 Importe
La cuantía base equivale a la pensión no contributiva mensual, incrementada
un 30% por cada miembro de la unidad familiar distinto del solicitante (hasta
el 220%), con un 22% adicional en familias monoparentales o con personas con
discapacidad. En 2025 puede alcanzar cuantías superiores a 1.400 €/mes en
familias numerosas.

## 4. Cómo solicitarla

### §4.1 Procedimiento
Se solicita ante la Consejería competente de la Junta de Andalucía, con la
resolución denegatoria del IMV y la inscripción como demandante de empleo.

## 5. Plazos

### §5.1 Plazo
La solicitud está abierta todo el año. La prestación se revisa periódicamente.
