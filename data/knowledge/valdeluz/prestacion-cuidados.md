---
id: vz-prestacion-cuidados
name: Prestación para Personas Cuidadoras
jurisdiction: Valdeluz (jurisdicción ficticia de muestra)
jurisdiction_id: valdeluz
locale: es
currency: EUR
category: carer
summary: Prestación mensual para quienes cuidan en casa de un familiar dependiente.
benefit: "230 € al mes más cotización a la pensión durante el periodo de cuidados"
apply_url: https://valdeluz.example/prestacion-cuidados
documents:
  - Documento de identidad
  - Certificado de dependencia de la persona cuidada
  - Declaración de la situación de cuidados
  - Nóminas recientes o extracto bancario (últimos 3 meses)
deadline_note: "Solicitudes abiertas todo el año; la situación de cuidados se revisa cada 12 meses."
eligibility:
  all_of:
    - fact: is_carer
      op: is_true
      value: true
      cite: "§2.1"
      label: "Cuidas con regularidad de una persona dependiente en casa"
    - fact: age
      op: gte
      value: 18
      cite: "§2.2"
      label: "Tienes 18 años o más"
    - fact: monthly_income_eur
      op: lte
      value: 1800
      cite: "§2.3"
      label: "Los ingresos mensuales del hogar no superan 1.800 €"
---

# Prestación para Personas Cuidadoras

> Documento de muestra de la jurisdicción ficticia de Valdeluz. Creado con
> fines de demostración — no es información legal ni de ayudas real.

## 1. Objeto

### §1.1 Para qué sirve este programa
La Prestación para Personas Cuidadoras reconoce el trabajo de quienes
cuidan de forma regular y no remunerada a un familiar dependiente en casa,
reduciendo la necesidad de plazas residenciales.

## 2. Requisitos

### §2.1 Requisito de cuidados
La persona solicitante debe prestar cuidados regulares, al menos 20 horas
semanales, a una persona con dependencia valorada oficialmente que viva en
el mismo hogar o cerca.

### §2.2 Edad mínima
La persona solicitante debe tener al menos 18 años.

### §2.3 Límite de ingresos
Los ingresos netos totales del hogar no pueden superar los 1.800 € al mes.

## 3. Cuantía

### §3.1 Importe de la prestación
La prestación es de 230 € al mes. Durante todo el periodo de cuidados se
abonan las cotizaciones a la pensión.

## 4. Cómo solicitarla

### §4.1 Procedimiento de solicitud
Solicítala en el Portal de Servicios Sociales de Valdeluz. Debe adjuntarse
el certificado de dependencia de la persona cuidada; si no lo tiene aún,
pide primero la valoración de dependencia.

## 5. Plazos

### §5.1 Revisión anual
Las solicitudes están abiertas todo el año. La situación de cuidados se
revisa cada 12 meses.
