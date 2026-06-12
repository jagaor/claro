---
id: vz-ayuda-alquiler
name: Ayuda al Alquiler
jurisdiction: Valdeluz (jurisdicción ficticia de muestra)
jurisdiction_id: valdeluz
locale: es
currency: EUR
category: housing
summary: Ayuda mensual para que los hogares con ingresos modestos puedan pagar el alquiler.
benefit: "Hasta 280 € al mes para el alquiler, abonados directamente a la persona inquilina"
apply_url: https://valdeluz.example/ayuda-alquiler
documents:
  - Documento de identidad
  - Contrato de alquiler a tu nombre
  - Nóminas recientes o extracto bancario (últimos 3 meses)
  - Certificado de empadronamiento
deadline_note: "Solicitudes abiertas todo el año; la ayuda se renueva cada 12 meses."
eligibility:
  all_of:
    - fact: housing_status
      op: eq
      value: renting
      cite: "§2.1"
      label: "Vives de alquiler en tu vivienda habitual"
    - fact: monthly_income_eur
      op: lte
      value: 1500
      cite: "§2.2"
      label: "Los ingresos mensuales del hogar no superan 1.500 €"
    - fact: age
      op: gte
      value: 18
      cite: "§2.3"
      label: "Tienes 18 años o más"
    - fact: residency_years
      op: gte
      value: 2
      cite: "§2.4"
      label: "Llevas al menos 2 años empadronado/a en Valdeluz"
---

# Ayuda al Alquiler

> Documento de muestra de la jurisdicción ficticia de Valdeluz. Creado con
> fines de demostración — no es información legal ni de ayudas real.

## 1. Objeto

### §1.1 Para qué sirve este programa
La Ayuda al Alquiler permite a los hogares con ingresos modestos mantener
una vivienda estable cubriendo parte de su alquiler mensual.

## 2. Requisitos

### §2.1 Requisito de alquiler
La persona solicitante debe vivir de alquiler en su vivienda habitual, con
contrato a su nombre o a nombre de un miembro del hogar.

### §2.2 Límite de ingresos
Los ingresos netos totales del hogar no pueden superar los 1.500 € al mes,
como media de los tres meses anteriores a la solicitud.

### §2.3 Edad mínima
La persona solicitante debe tener al menos 18 años en la fecha de la
solicitud.

### §2.4 Requisito de residencia
La persona solicitante debe llevar empadronada en Valdeluz al menos dos
años continuados inmediatamente antes de solicitar la ayuda.

## 3. Cuantía

### §3.1 Importe de la ayuda
La ayuda cubre el 40 % del alquiler mensual hasta un máximo de 280 € al
mes, abonados mensualmente en la cuenta de la persona inquilina.

## 4. Cómo solicitarla

### §4.1 Procedimiento de solicitud
Presenta el formulario en el Portal de Vivienda de Valdeluz o de forma
presencial en cualquier Oficina de Atención Ciudadana. Adjunta todos los
documentos de la lista; las solicitudes incompletas se devuelven en un
plazo de 10 días hábiles.

## 5. Plazos

### §5.1 Plazo de solicitud
Las solicitudes están abiertas todo el año. La ayuda se concede por 12
meses y debe renovarse antes de que termine cada periodo.
