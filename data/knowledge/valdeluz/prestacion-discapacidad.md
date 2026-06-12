---
id: vz-prestacion-discapacidad
name: Prestación por Discapacidad
jurisdiction: Valdeluz (jurisdicción ficticia de muestra)
jurisdiction_id: valdeluz
locale: es
currency: EUR
category: disability
summary: Prestación mensual para personas con discapacidad reconocida e ingresos modestos.
benefit: "400 € al mes, compatible con empleo a tiempo parcial"
apply_url: https://valdeluz.example/prestacion-discapacidad
documents:
  - Documento de identidad
  - Certificado oficial de reconocimiento de discapacidad con el grado (%)
  - Nóminas recientes o extracto bancario (últimos 3 meses)
deadline_note: "Solicitudes abiertas todo el año; revisión médica cada 24 meses."
eligibility:
  all_of:
    - fact: disability_status
      op: is_true
      value: true
      cite: "§2.1"
      label: "Tienes una discapacidad reconocida oficialmente"
    - fact: disability_degree_pct
      op: gte
      value: 33
      cite: "§2.2"
      label: "El grado de discapacidad reconocido es del 33 % o superior"
    - fact: monthly_income_eur
      op: lte
      value: 2100
      cite: "§2.3"
      label: "Los ingresos mensuales del hogar no superan 2.100 €"
---

# Prestación por Discapacidad

> Documento de muestra de la jurisdicción ficticia de Valdeluz. Creado con
> fines de demostración — no es información legal ni de ayudas real.

## 1. Objeto

### §1.1 Para qué sirve este programa
La Prestación por Discapacidad proporciona un complemento de ingresos
mensual estable a las personas cuya discapacidad reconocida genera costes
de vida adicionales o limita su capacidad laboral.

## 2. Requisitos

### §2.1 Discapacidad reconocida
La persona solicitante debe contar con un reconocimiento oficial de
discapacidad emitido por el Tribunal de Valoración de Valdeluz o autoridad
equivalente.

### §2.2 Grado mínimo
El grado de discapacidad reconocido oficialmente debe ser del 33 % o
superior, según consta en el certificado de reconocimiento.

### §2.3 Límite de ingresos
Los ingresos netos totales del hogar no pueden superar los 2.100 € al mes.
Los ingresos por trabajo a tiempo parcial computan al 50 % para favorecer
la participación laboral.

## 3. Cuantía

### §3.1 Importe de la prestación
La prestación es de 400 € al mes. Es compatible con el empleo a tiempo
parcial y con la Ayuda al Alquiler.

## 4. Cómo solicitarla

### §4.1 Procedimiento de solicitud
Solicítala en el Portal de Servicios Sociales de Valdeluz o de forma
presencial en una Oficina de Atención Ciudadana. Si aún no tienes el
reconocimiento de discapacidad, pide primero la valoración; la prestación
no puede concederse sin él.

## 5. Plazos

### §5.1 Plazo de solicitud
Las solicitudes están abiertas todo el año. Cada 24 meses se programa una
revisión médica para confirmar la continuidad del derecho.
