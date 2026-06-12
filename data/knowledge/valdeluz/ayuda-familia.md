---
id: vz-ayuda-familia
name: Ayuda por Hijo a Cargo
jurisdiction: Valdeluz (jurisdicción ficticia de muestra)
jurisdiction_id: valdeluz
locale: es
currency: EUR
category: family
summary: Ayuda mensual por cada hijo a cargo para familias con ingresos bajos y medios.
benefit: "80 € al mes por cada hijo a cargo menor de 18 años"
apply_url: https://valdeluz.example/ayuda-familia
documents:
  - Documento de identidad
  - Libro de familia o certificados de nacimiento
  - Nóminas recientes o extracto bancario (últimos 3 meses)
  - Certificado de empadronamiento
deadline_note: "Solicita en los 6 meses siguientes al nacimiento o a la llegada a Valdeluz para cobrar todos los atrasos."
eligibility:
  all_of:
    - fact: children_count
      op: gte
      value: 1
      cite: "§2.1"
      label: "Al menos un hijo a cargo menor de 18 años vive contigo"
    - fact: monthly_income_eur
      op: lte
      value: 1900
      cite: "§2.2"
      label: "Los ingresos mensuales del hogar no superan 1.900 €"
---

# Ayuda por Hijo a Cargo

> Documento de muestra de la jurisdicción ficticia de Valdeluz. Creado con
> fines de demostración — no es información legal ni de ayudas real.

## 1. Objeto

### §1.1 Para qué sirve este programa
La Ayuda por Hijo a Cargo apoya a las familias con los gastos cotidianos
de criar a sus hijos: alimentación, ropa y material escolar.

## 2. Requisitos

### §2.1 Hijos a cargo
Al menos un hijo a cargo menor de 18 años debe vivir en el hogar de la
persona solicitante y estar empadronado en el mismo domicilio.

### §2.2 Límite de ingresos
Los ingresos netos totales del hogar no pueden superar los 1.900 € al mes.
El límite se aplica con independencia del número de hijos.

## 3. Cuantía

### §3.1 Importe de la ayuda
La ayuda es de 80 € al mes por cada hijo a cargo menor de 18 años,
abonados mensualmente en la cuenta de la persona cuidadora principal.

## 4. Cómo solicitarla

### §4.1 Procedimiento de solicitud
Solicítala en el Portal de Familia de Valdeluz o de forma presencial en
una Oficina de Atención Ciudadana. Cuando ambos progenitores viven en el
mismo domicilio se valoran los ingresos de los dos.

## 5. Plazos

### §5.1 Plazo para atrasos
Solicita en los 6 meses siguientes al nacimiento del hijo — o a la llegada
de la familia a Valdeluz — para recibir todos los atrasos desde la fecha
de derecho.
