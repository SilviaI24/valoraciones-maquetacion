# Calendario editorial — 1 post a la semana (martes, 8:30)

Tres líneas que se alternan:
- **DATO** — el precio medio Sol Data convertido en historia. Posiciona como "los que saben lo que vale tu casa".
- **VIDA** — momentos en los que alguien vende (herencia, segunda vivienda, divorcio, mayores). Es la línea que capta.
- **GIJÓN** — actualidad del ladrillo en la ciudad, explicada con calma.

El script `generar_post.py` coge la primera fila con estado `pendiente`.

| Semana | Fecha | Línea | Tema | Ángulo / gancho | Datos a usar | Estado |
|---|---|---|---|---|---|---|
| 1 | 2026-12-08 | DATO | Lo que vale de verdad un m² en Gijón | El precio del portal no es el precio de cierre: 2.573 €/m² de media Sol Data y por qué importa la diferencia | Total Gijón, profesional vs portal, 135 días | listo |
| 2 | 2026-12-15 | VIDA | Heredar una casa en Gijón | "Las llaves de mamá": qué hacer los primeros 6 meses, sin prisas y sin errores | Barrio tipo, reducción 300.000 € Asturias (orientativo) | listo |
| 3 | 2026-12-22 | VIDA | Vender tu primer piso para comprar uno mejor | El orden importa: vender primero o comprar primero, con el plazo medio de venta de 135 días | La Calzada → La Arena / Somió, Euríbor 3,31 % | listo |
| 4 | 2026-12-29 | DATO | Tu barrio en 2026 | Balance del año barrio a barrio: quién sube, quién se modera | variacion_menos_6_meses_pct top/bottom | borrador |
| 5 | 2027-01-05 | GIJÓN | 7 compradores por cada vivienda | Hay 12.800 compradores potenciales para 1.800 viviendas: qué significa para quien vende (y por qué no basta con poner un precio alto) | compradores_potenciales / viviendas_a_la_venta | pendiente |
| 6 | 2027-01-12 | VIDA | Cuando la casa se queda grande | Mayores que se mudan a algo más cómodo: el valor de la casa como tranquilidad | Somió, El Bibio, Viesques | pendiente |
| 7 | 2027-01-19 | DATO | ¿Cuánto vale tu ascensor? | Lo que suma un ascensor, una reforma o un garaje según barrio | coefficients/current (ascensor, reformado, garaje) | pendiente |
| 8 | 2027-01-26 | GIJÓN | Vivienda protegida y nueva obra en Gijón | Qué está pasando con el suelo y la VPC y cómo afecta a la segunda mano | Prensa local de la semana + stock | pendiente |
| 9 | 2027-02-02 | VIDA | Separarse y la casa en común | Vender sin que la casa sea otra discusión: tiempos, valor objetivo, acompañamiento | Barrio tipo, tiempo medio de venta | pendiente |
| 10 | 2027-02-09 | DATO | Previsión a 6 meses | Qué espera nuestro modelo para la primavera, con su horquilla mínima y máxima | precio_medio/minimo/maximo_plus_6m | pendiente |
| 11 | 2027-02-16 | VIDA | El error del precio de salida | Por qué una casa que sale cara acaba vendiéndose más barata (días en mercado) | tiempo_medio_venta por barrio | pendiente |
| 12 | 2027-02-23 | GIJÓN | El Euríbor y tu comprador | Qué hace el Euríbor con la capacidad de compra de quien va a visitar tu casa | euribor/current | pendiente |

Ideas de reserva: El Coto (+13 % en 6 meses; El Llano tiene un posible duplicado en los datos, revisar antes de usarlo), Cimadevilla y la vivienda turística, la casa de pueblo heredada en la zona rural (Deva, Cabueñes: más de 200 días de venta), "qué preguntar a una inmobiliaria antes de firmar la exclusiva".
