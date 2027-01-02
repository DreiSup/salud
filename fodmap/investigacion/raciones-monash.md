# Raciones de Monash y FODMAP Friendly

Informe de un subagente de investigación (22/12/2026). El PDF de Diet vs Disease solo da tres colores, sin cantidades. Este trabajo buscó, para unos 100 alimentos, la **ración baja en FODMAP** según Monash (o FODMAP Friendly), la cantidad a la que pasa a moderado o alto y el FODMAP responsable.

**Dónde están los datos.** Las cifras de cada alimento están en `fodmap/alimentos.csv`, columnas `racion_baja`, `limite_alto` y `fodmaps`, con la URL de origen en `notas`. Este documento recoge solo el método y las advertencias.

## Cómo se obtuvieron

- No se pudo abrir ninguna página de Monash ni su app desde la nube. Todo sale de fragmentos de búsqueda del blog de Monash y de webs de dietistas que citan la app (FODMAP Everyday, Casa de Sante, George Eats, Karlijn's Kitchen, A Little Bit Yummy, Kate Scarlata).
- Los gramos son de parte comestible, en crudo salvo que se diga otra cosa.
- Las cucharadas de Monash son australianas: 1 cucharada = 20 ml.
- Se descartaron webs de baja calidad (granjas de contenido) como fuente principal.

## Advertencias generales

- **Los valores cambian.** Monash vuelve a analizar alimentos, y hubo cambios grandes en 2024: el corte de fructosa para la verdura fresca y el sistema de semáforo. Muchas raciones ámbar y rojas de verduras se hicieron más pequeñas. Cada fila es «confirmar en la app de Monash antes de fiarse del todo».
- **Gluten.** El pan de masa madre de trigo o espelta, el pan normal y la cerveza pueden ser bajos en FODMAP en ración pequeña, pero **llevan gluten**, que en este proyecto se vigila aparte.
- **Lactosa.** Es la otra restricción vigilada y es la que decide todas las filas de lácteos.

## Discrepancias con el PDF de Diet vs Disease

En estos casos Monash da una ración baja y el PDF los pone en rojo o en otro color. En la tabla manda Monash y `estado_pdf` guarda lo que decía el PDF.

| Alimento | PDF | Monash |
|---|---|---|
| Aguacate | rojo | 60 g bajo (antes 30 g) |
| Plátano maduro | rojo | ⅓ de plátano (~35 g) bajo |
| Plátano firme | ámbar | 1 mediano bajo |
| Pimiento rojo | rojo | 43 g bajo |
| Puerro (parte verde) | rojo | 75 g bajo |
| Queso cottage y queso crema | rojo | 40 g bajo |
| Chocolate con leche | rojo | 20 g bajo |
| Pepino | ámbar | verde, sin límite conocido |
| Bebida de arroz | verde | ámbar (~200 ml) |
| Mermelada | rojo | la de fresa con azúcar es baja en 40 g |

## Filas más débiles: confirmar en la app

- **Cifras que no coinciden o sin confirmar:**
  - ~~Pipas de girasol (6 g o 50 g)~~: resuelto el 02/01/2027, vigente 6 g (los 50 g eran el dato antiguo). Apio (10 g o 51 g).
  - Coliflor blanca (posible cambio en mayo de 2025) y mango (8 g o ~40 g).
  - Uva tinta (28 g o 150 g) y maíz dulce en lata.
  - Pesos de avellanas y nueces, lombarda, mozzarella y queso crema.
- **Sin fuente para el FODMAP responsable:** judías verdes (se supone sorbitol).
- **Sin ración en gramos:** cebollino y trigo sarraceno en grano.
