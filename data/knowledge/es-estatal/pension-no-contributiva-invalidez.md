---
id: es-pnc-invalidez
name: Pensión No Contributiva de Invalidez
country: España
region: ""
level: estatal
corpus: es-estatal
locale: es
currency: EUR
category: disability
summary: Pensión para personas con discapacidad y sin ingresos suficientes que no han cotizado lo bastante.
benefit: "564,70 €/mes en 14 pagas (2025); complemento del 50% si la discapacidad es del 75% o más y se necesita ayuda de otra persona"
apply_url: https://www.imserso.es
source_url: "https://imserso.es/imserso_01/prestaciones_economicas/pnc/index.htm"
source_date: "2025"
documents:
  - DNI/NIE
  - Certificado de grado de discapacidad
  - Justificantes de ingresos de la unidad económica de convivencia
  - Certificado de empadronamiento histórico
deadline_note: "Solicitud todo el año en los servicios sociales autonómicos; revisión periódica."
eligibility:
  all_of:
    - fact: disability_status
      op: is_true
      value: true
      cite: "§2.1"
      label: "Tienes una discapacidad reconocida"
    - fact: disability_degree_pct
      op: gte
      value: 65
      cite: "§2.2"
      label: "Tu grado de discapacidad reconocido es del 65% o más"
    - fact: age
      op: gte
      value: 18
      cite: "§2.3"
      label: "Tienes al menos 18 años"
    - fact: age
      op: lte
      value: 64
      cite: "§2.3"
      label: "Tienes 64 años o menos (a partir de 65 corresponde la PNC de jubilación)"
    - fact: monthly_income_eur
      op: lte
      value: 604.22
      cite: "§2.4"
      label: "Tus ingresos propios son inferiores a 604 €/mes (7.250,60 €/año, 2025)"
    - fact: residency_years
      op: gte
      value: 5
      cite: "§2.5"
      label: "Resides legalmente en España desde hace al menos 5 años"
---

# Pensión No Contributiva de Invalidez

> Información elaborada para una demostración a partir de fuentes oficiales
> (IMSERSO / BOE-A-2025-999, datos 2025). **Verifica siempre los requisitos y
> cuantías vigentes antes de actuar.**

## 1. Objeto

### §1.1 Para qué sirve
La pensión no contributiva de invalidez protege a las personas con
discapacidad que no han cotizado lo suficiente para una pensión contributiva
y carecen de ingresos suficientes.

## 2. Requisitos

### §2.1 Discapacidad reconocida
La persona solicitante debe tener una discapacidad oficialmente reconocida.

### §2.2 Grado mínimo
El grado de discapacidad reconocido debe ser del 65% o superior.

### §2.3 Edad
Tener entre 18 y 64 años. A partir de los 65 corresponde la pensión no
contributiva de jubilación.

### §2.4 Límite de ingresos
Los ingresos propios anuales deben ser inferiores a 7.250,60 € (2025), es
decir, unos 604 € al mes. Existen límites superiores cuando se convive en
unidad económica.

### §2.5 Residencia
Residir legalmente en España durante al menos 5 años, de los cuales 2 deben
ser inmediatamente anteriores a la solicitud.

## 3. Cuantía

### §3.1 Importe
La cuantía íntegra es de 564,70 €/mes en 14 pagas (2025). Si la discapacidad
es del 75% o más y se necesita la ayuda de otra persona, se reconoce un
complemento del 50%.

## 4. Cómo solicitarla

### §4.1 Procedimiento
Se solicita en los servicios sociales de la comunidad autónoma (en Andalucía,
a través de la Junta), presentando el certificado de discapacidad y la
documentación de ingresos.

## 5. Plazos

### §5.1 Plazo
La solicitud está abierta todo el año; el derecho se revisa periódicamente
según los ingresos.
