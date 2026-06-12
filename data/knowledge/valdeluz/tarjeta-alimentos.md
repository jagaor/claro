---
id: vz-tarjeta-alimentos
name: Tarjeta de Alimentos
jurisdiction: Valdeluz (jurisdicción ficticia de muestra)
jurisdiction_id: valdeluz
locale: es
currency: EUR
category: food
summary: Tarjeta prepago mensual para la compra de alimentos en hogares con dificultades económicas.
benefit: "160 € al mes en una tarjeta prepago aceptada en los principales supermercados"
apply_url: https://valdeluz.example/tarjeta-alimentos
documents:
  - Documento de identidad
  - Justificante de ingresos o inscripción como demandante de empleo
  - Certificado de empadronamiento
deadline_note: "Solicitudes abiertas todo el año; el derecho se revisa cada 6 meses."
eligibility:
  any_of:
    - fact: monthly_income_eur
      op: lte
      value: 1200
      cite: "§2.1"
      label: "Los ingresos mensuales del hogar no superan 1.200 €"
    - fact: employment_status
      op: eq
      value: unemployed
      cite: "§2.2"
      label: "Estás inscrito/a como demandante de empleo"
---

# Tarjeta de Alimentos

> Documento de muestra de la jurisdicción ficticia de Valdeluz. Creado con
> fines de demostración — no es información legal ni de ayudas real.

## 1. Objeto

### §1.1 Para qué sirve este programa
La Tarjeta de Alimentos garantiza que los hogares que atraviesan
dificultades económicas puedan cubrir sus necesidades básicas de
alimentación con dignidad, usando una tarjeta de pago normal en lugar de
vales.

## 2. Requisitos

### §2.1 Vía de ingresos
Los hogares cuyos ingresos netos totales no superan los 1.200 € al mes
acceden por la vía de ingresos.

### §2.2 Vía de desempleo
Los hogares en los que la persona solicitante está inscrita como
demandante de empleo acceden por la vía de desempleo mientras la
inscripción siga activa.

## 3. Cuantía

### §3.1 Importe de la tarjeta
La tarjeta se recarga con 160 € cada mes y se acepta en los principales
supermercados de Valdeluz.

## 4. Cómo solicitarla

### §4.1 Procedimiento de solicitud
Solicítala en cualquier Oficina de Atención Ciudadana o en el Portal de
Servicios Sociales de Valdeluz. Las tarjetas se emiten en un plazo de 10
días hábiles desde la aprobación.

## 5. Plazos

### §5.1 Periodo de revisión
Las solicitudes están abiertas todo el año; el derecho se revisa cada 6
meses según los ingresos y la situación laboral actuales.
