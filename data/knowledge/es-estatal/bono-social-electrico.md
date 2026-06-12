---
id: es-bono-electrico
name: Bono Social Eléctrico
country: España
region: ""
level: estatal
corpus: es-estatal
locale: es
currency: EUR
category: energy
summary: Descuento en la factura de la luz para consumidores domésticos vulnerables.
benefit: "Descuento del 42,5% en la factura eléctrica (consumidor vulnerable) o del 57,5% (vulnerable severo), 2025"
apply_url: https://www.bonosocial.gob.es
source_url: "https://www.miteco.gob.es/es/energia/energia-electrica/bono-social.html"
source_date: "2025"
documents:
  - DNI/NIE del titular del contrato de suministro
  - Factura eléctrica de la vivienda habitual (con código CUPS)
  - Certificado de empadronamiento
  - Justificantes de ingresos del hogar
deadline_note: "Solicitud todo el año a la comercializadora de referencia; se renueva cada 2 años."
eligibility:
  all_of:
    - fact: monthly_income_eur
      op: lte
      value_fact: bono_electrico_limite_renta_eur
      cite: "§2.1"
      label: "Tus ingresos no superan el umbral del bono (1,5×IPREM, ampliado según los miembros del hogar)"
    - fact: housing_status
      op: in
      value: [renting, owner]
      cite: "§2.2"
      label: "El suministro corresponde a tu vivienda habitual"
---

# Bono Social Eléctrico

> Información elaborada para una demostración a partir de fuentes oficiales
> (MITECO / bonosocial.gob.es, datos 2025). **Verifica siempre los requisitos
> y porcentajes vigentes antes de actuar.**

## 1. Objeto

### §1.1 Para qué sirve
El bono social eléctrico es un descuento en la factura de la luz para hogares
vulnerables, regulado por el Estado y aplicado por las comercializadoras de
referencia.

## 2. Requisitos

### §2.1 Umbral de renta
La renta anual del hogar debe ser igual o inferior a 1,5 veces el IPREM de 14
pagas (12.600 €/año en 2025 para una persona sola). El umbral se amplía 0,3
veces el IPREM por cada adulto adicional y 0,5 por cada menor. Claro calcula
el umbral mensual aplicable a tu hogar.

### §2.2 Vivienda habitual
El contrato de suministro debe corresponder a la vivienda habitual de la
persona solicitante, acogida al precio regulado (PVPC), con potencia
contratada no superior a 10 kW.

## 3. Cuantía

### §3.1 Descuento
En 2025 el descuento es del 42,5% para el consumidor vulnerable y del 57,5%
para el vulnerable severo. Familias numerosas y perceptores del IMV pueden
acceder por vías específicas.

## 4. Cómo solicitarlo

### §4.1 Procedimiento
Se solicita directamente a la comercializadora de referencia, presentando el
formulario y la documentación. La concesión se aplica en las siguientes
facturas.

## 5. Plazos

### §5.1 Renovación
El bono se concede por dos años y debe renovarse antes de su vencimiento.
