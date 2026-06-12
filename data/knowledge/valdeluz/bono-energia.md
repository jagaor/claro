---
id: vz-bono-energia
name: Bono Energía Hogar
jurisdiction: Valdeluz (jurisdicción ficticia de muestra)
jurisdiction_id: valdeluz
locale: es
currency: EUR
category: energy
summary: Abono trimestral en la factura de luz y calefacción para hogares vulnerables.
benefit: "130 € de abono por trimestre aplicados directamente a las facturas de energía"
apply_url: https://valdeluz.example/bono-energia
documents:
  - Documento de identidad
  - Factura de energía reciente a tu nombre o del hogar
  - Justificante de ingresos o inscripción como demandante de empleo
deadline_note: "Solicita antes del día 15 del último mes de cada trimestre para recibir el abono de ese trimestre."
eligibility:
  all_of:
    - any_of:
        - fact: monthly_income_eur
          op: lte
          value: 1300
          cite: "§2.1"
          label: "Los ingresos mensuales del hogar no superan 1.300 €"
        - fact: employment_status
          op: eq
          value: unemployed
          cite: "§2.2"
          label: "Estás inscrito/a como demandante de empleo"
    - none_of:
        - fact: savings_eur
          op: gt
          value: 15000
          cite: "§2.3"
          label: "Ahorros del hogar superiores a 15.000 €"
---

# Bono Energía Hogar

> Documento de muestra de la jurisdicción ficticia de Valdeluz. Creado con
> fines de demostración — no es información legal ni de ayudas real.

## 1. Objeto

### §1.1 Para qué sirve este programa
El Bono Energía Hogar protege a los hogares vulnerables frente a la
pobreza energética abonando cada trimestre parte de sus costes de
electricidad y calefacción.

## 2. Requisitos

### §2.1 Vía de ingresos
Los hogares cuyos ingresos netos totales no superan los 1.300 € al mes
acceden por la vía de ingresos.

### §2.2 Vía de desempleo
Los hogares en los que la persona solicitante está inscrita como
demandante de empleo acceden por la vía de desempleo, sin importar su
salario anterior.

### §2.3 Causa de exclusión por ahorros
Los hogares con ahorros superiores a 15.000 € quedan excluidos del bono,
aunque cumplan cualquiera de las dos vías anteriores.

## 3. Cuantía

### §3.1 Importe del abono
El abono es de 130 € por trimestre, aplicado directamente por la compañía
energética en las facturas del hogar.

## 4. Cómo solicitarlo

### §4.1 Procedimiento de solicitud
Solicítalo en el Portal de Energía de Valdeluz con una factura reciente.
El abono aparece en la siguiente factura tras la aprobación; no se paga en
efectivo.

## 5. Plazos

### §5.1 Corte trimestral
Solicítalo antes del día 15 del último mes del trimestre para recibir el
abono de ese trimestre. Las solicitudes posteriores cuentan para el
trimestre siguiente.
