---
id: es-imv
name: Ingreso Mínimo Vital (IMV)
country: España
region: ""
level: estatal
corpus: es-estatal
locale: es
currency: EUR
category: income
summary: Prestación estatal que garantiza un nivel mínimo de ingresos a hogares en situación de vulnerabilidad económica.
benefit: "Complemento mensual hasta alcanzar la renta garantizada: 658,81 €/mes para una persona sola (2025), que aumenta un 30% por cada miembro adicional del hogar hasta un máximo del 220%"
apply_url: https://www.seg-social.es/wps/portal/wss/internet/ingresominimovital
source_url: "https://www.inclusion.gob.es/web/inclusion/ingreso-minimo-vital"
source_date: "2025"
documents:
  - DNI/NIE de todos los miembros del hogar
  - Certificado de empadronamiento colectivo e histórico
  - Libro de familia o certificados de nacimiento
  - Declaración de ingresos y patrimonio del hogar
deadline_note: "Solicitud todo el año en la Seguridad Social; se revisa anualmente."
eligibility:
  all_of:
    - any_of:
        - fact: age
          op: gte
          value: 23
          cite: "§2.1"
          label: "Tienes 23 años o más (titular del IMV)"
        - fact: children_count
          op: gte
          value: 1
          cite: "§2.1"
          label: "Tienes 18 años o más y menores a tu cargo"
    - fact: monthly_income_eur
      op: lt
      value_fact: imv_renta_garantizada_eur
      cite: "§2.2"
      label: "Tus ingresos mensuales están por debajo de la renta garantizada de tu hogar (calculada según el nº de miembros)"
    - fact: residency_years
      op: gte
      value: 1
      cite: "§2.3"
      label: "Resides legalmente en España desde hace al menos 1 año"
---

# Ingreso Mínimo Vital (IMV)

> Información elaborada para una demostración a partir de fuentes oficiales
> (Seguridad Social / inclusion.gob.es, datos 2025). **Verifica siempre los
> requisitos y cuantías vigentes con la Seguridad Social antes de actuar.**

## 1. Objeto

### §1.1 Para qué sirve esta prestación
El Ingreso Mínimo Vital garantiza un nivel mínimo de renta a las personas y
hogares en situación de vulnerabilidad económica, cubriendo la diferencia
entre sus ingresos y la renta garantizada que les corresponde.

## 2. Requisitos

### §2.1 Edad y unidad de convivencia
La persona titular debe tener al menos 23 años. También pueden ser titulares
las personas mayores de edad o emancipadas que tengan hijos o menores a su
cargo, con independencia de la edad.

### §2.2 Umbral de ingresos
Los ingresos del hogar deben ser inferiores a la **renta garantizada** que le
corresponde. Para una persona sola la renta garantizada es de 658,81 €/mes
(2025) y se incrementa un 30% por cada miembro adicional del hogar, hasta un
máximo del 220%. Claro calcula este umbral a partir del número de miembros
que nos indiques.

### §2.3 Residencia
La persona solicitante debe residir legal y efectivamente en España de forma
continuada durante al menos el año anterior a la solicitud.

## 3. Cuantía

### §3.1 Importe
El IMV abona la diferencia entre los ingresos del hogar y la renta garantizada.
Existe un complemento de ayuda a la infancia (CAPI) por cada menor del hogar.

## 4. Cómo solicitarla

### §4.1 Procedimiento
Se solicita en la Sede Electrónica de la Seguridad Social, con certificado
digital, Cl@ve, o presencialmente con cita previa. El IMV es compatible con
el trabajo y con muchas ayudas autonómicas.

## 5. Plazos

### §5.1 Plazo
La solicitud está abierta todo el año. El derecho se revisa anualmente en
función de los ingresos del ejercicio anterior.
