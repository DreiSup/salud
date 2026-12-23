# Dieta baja en FODMAP

Desde el 22/12/2026 Ysst prueba una dieta baja en FODMAP. El registro de comidas está en pausa. Esta carpeta reúne la tabla de alimentos que se consulta en cada pregunta, la investigación y un resumen práctico.

## Contenido

| Archivo | Qué es |
|---|---|
| `alimentos.csv` | **Tabla de consulta.** Cada alimento con su color, ración baja en FODMAP, límite, FODMAP responsable, fuente y notas |
| `fuentes/diet-vs-disease-fodmap-food-list.pdf` | PDF original (Diet vs Disease, Joe Leech). Las páginas 1-3 son la lista; el resto es publicidad del programa |
| `investigacion/origen-y-evidencia.md` | Historia (Monash, 2005), papers clave, metaanálisis, guías clínicas, controversias. 50 referencias |
| `investigacion/reglas-y-ciencia.md` | Cómo mide Monash, valores de corte, los 6 subgrupos, reglas fase a fase, consejos para España, mitos |
| `investigacion/fases-y-evidencia.md` | Resumen de las 3 fases con protocolo de reintroducción, reglas prácticas y riesgos |
| `investigacion/raciones-monash.md` | Método de las raciones de la tabla, discrepancias con el PDF y filas dudosas |
| `investigacion/alimentos-espana.md` | Productos españoles, vocabulario de etiquetas (E-números) y productos certificados |
| `investigacion/libros.md` | Libros y audiolibros (Audible) para entender digestión, macronutrientes y microbiota |
| `investigacion/reintroduccion.md` | **Cuándo terminar la eliminación y cómo reintroducir**: criterio recomendado, protocolo, tabla de pruebas para Ysst, calendario, diario de síntomas y análisis de la captura «Re-Challenge Schedule» |
| `fuentes/captura-re-challenge-schedule.png` | Captura que mandó Ysst (calendario de reintroducción basado en Martin 2015) |

## Cómo se consulta

```bash
python scripts/fodmap.py buscar plátano      # sin tildes ni mayúsculas; busca en nombre, alias e inglés
python scripts/fodmap.py ver aguacate        # ficha completa por id
python scripts/fodmap.py lista rojo          # todos los rojos (o: lista verde lacteos)
python scripts/fodmap.py alta .tmp/x.json    # añadir o actualizar (lista de objetos con id)
python scripts/fodmap.py validar
```

Si un alimento **no está**, se investiga (Monash → FODMAP Friendly → dietistas u hospitales que los citan), se da de alta y se sube. Así la tabla crece con cada pregunta. El flujo completo está en la skill `consulta-fodmap`.

### Qué significa cada color en la tabla

| Color | Significado |
|---|---|
| 🟢 **verde** | Bajo en FODMAP en una ración normal. Si hay `racion_baja`, es la ración analizada, no un tope estricto |
| 🟡 **ámbar** | Apto **solo hasta la ración indicada** en `racion_baja`. Más cantidad lo vuelve moderado o alto |
| 🔴 **rojo** | No hay ración práctica baja en FODMAP: evitar en la fase de eliminación |
| ⚪ **depende** | Depende de la marca, la receta o la preparación (fiambres, tortilla de patatas, pan sin gluten…). Hay que mirar la etiqueta o los ingredientes |

`estado_pdf` guarda lo que decía el PDF. Cuando Monash dio una ración concreta, `estado` refleja Monash. Ejemplos: el aguacate es 🔴 en el PDF y 🟡 60 g en Monash; el plátano maduro es 🔴 en el PDF y 🟡 ⅓ de plátano en Monash.

## Qué son los FODMAP

Son hidratos de carbono de cadena corta que el intestino delgado absorbe mal. Atraen agua (efecto osmótico) y las bacterias del colon los fermentan (gas). Le pasa a todo el mundo. En el síndrome del intestino irritable molesta porque el intestino es más sensible a la distensión.

| Subgrupo | Dónde está |
|---|---|
| **Fructanos** | Trigo, centeno, cebada, ajo, cebolla, puerro, alcachofa; inulina y FOS añadidos |
| **GOS** | Legumbres, anacardos, pistachos |
| **Lactosa** | Leche, yogur, quesos frescos (los curados casi no tienen) |
| **Fructosa en exceso** | Miel, manzana, pera, mango, sandía, jarabe de glucosa-fructosa |
| **Sorbitol** | Manzana, pera, melocotón, ciruela, moras, aguacate, chicles sin azúcar (E420) |
| **Manitol** | Champiñón, coliflor, boniato, apio, edulcorantes (E421) |

## Las tres fases (Monash)

1. **Eliminación: 2 a 6 semanas** (Ysst empezó el 22/12/2026; tope el 02/02/2027; criterio de salida en `investigacion/reintroduccion.md`). Se cambian los alimentos altos por alternativas bajas. Si en 4-6 semanas no hay mejoría, se para: la dieta no está funcionando.
2. **Reintroducción: 8 a 12 semanas.**
   - Se prueba un subgrupo cada vez, con un solo alimento, en 3 días de dosis creciente (¼, ½ y la ración entera).
   - Entre pruebas se descansan 2-3 días.
   - La base sigue baja en FODMAP mientras dura esta fase.
   - Los fructanos se prueban por separado: trigo, ajo y cebolla.
   - El protocolo con alimentos y dosis está en `investigacion/fases-y-evidencia.md`.
3. **Personalización: a largo plazo.** Se vuelve a comer todo lo que se tolera. El objetivo es la dieta **menos restrictiva posible**. No es una dieta para siempre: la fase estricta reduce las bifidobacterias y la fibra.

## Reglas prácticas

- **La cantidad lo es todo.** Un mismo alimento puede ser verde, ámbar o rojo según los gramos.
- **No acumular.** Varias raciones ámbar del mismo FODMAP en una comida se suman (*stacking*). Mejor una ración de cada fruta por toma.
- **Separar las comidas** unas 3 horas.
- **Los verdes se pueden combinar**: los límites son conservadores.
- **Etiquetas.** Ajo o cebolla en polvo, «aromas», inulina o achicoria, jarabe de glucosa-fructosa, miel, agave, concentrado de zumo de manzana o pera, polioles (E420, E421, E953, E965, E966, E967), leche en polvo o suero, harina de trigo o centeno, legumbres. La lista completa está en `investigacion/alimentos-espana.md`.
- **Sin gluten no es igual a bajo en FODMAP.** Lo que cuenta son los fructanos del trigo. Aun así, el gluten se sigue vigilando en este proyecto.
- **Sin lactosa sí ayuda**: la leche, el yogur y el queso sin lactosa son verdes.
- **Sustituciones:**

  | En vez de | Usa |
  |---|---|
  | Ajo | Aceite infusionado con ajo |
  | Cebolla | Parte verde de la cebolleta o cebollino |
  | Pan de trigo | Pan sin gluten sin inulina, masa madre auténtica de espelta, tortitas de arroz o de maíz |
  | Leche | Leche sin lactosa |
  | Miel | Sirope de arce en ración pequeña |

## Los alimentos habituales de Ysst

Comparados con lo registrado hasta el 7/12/2026 y con la dieta semanal que se planteó ese día:

| Alimento | Color | Ración baja |
|---|---|---|
| Arroz | 🟢 | 190 g cocido |
| Huevos, carne, pollo, pavo, atún, pescado | 🟢 | Libre, si no llevan ajo, cebolla ni rebozado |
| Queso cheddar, edam, curado | 🟢 | 40 g |
| Queso feta | 🟢 | 40 g |
| Queso cottage | 🟡 | 40 g |
| Lechuga | 🟢 | — |
| Zanahoria | 🟢 | — |
| Maíz dulce en lata | 🟡 | 75 g escurrido; las fuentes discrepan |
| Pasas | 🟡 | 13 g (1 cucharada) |
| Cacahuetes | 🟢 | 28 g pelados ≈ 37 g con cáscara |
| Crema de cacahuete 100 % | 🟢 | 2 cucharadas |
| Plátano firme | 🟡 | 1 mediano |
| Plátano maduro | 🟡 | ⅓ |
| Mandarina | 🟡 | 1 mediana (90 g) |
| Naranja | 🟡 | 1 mediana (130 g) |
| Pan de avena y trigo sarraceno (Mercadona) | 🟡 | 1 rebanada. Lleva harina integral de trigo, y gluten |
| Tortillas de trigo y de avena 51 % | 🟡 | 1 tortilla. Llevan trigo, y gluten |
| Tortillas de maíz 100 % | 🟢 | — |
| Yogur natural Danone | 🔴 | Por la lactosa. El yogur sin lactosa es 🟢 |
| Proteína whey HSN Evowhey | ⚪ | Es concentrada (WPC), con más lactosa. La aislada (WPI) es 🟢 |
| Aguacate | 🟡 | 60 g |
| Pasta sin gluten de maíz y arroz | 🟢 | 145 g cocida |
| Patata | 🟢 | — |
| Café solo | 🟢 | — |
| Café con leche | 🟢/🔴 | Verde con leche sin lactosa; con leche normal, solo un chorrito |
| Té de frutos rojos | ⚪ | Sin analizar: mirar si lleva manzana, achicoria o hibisco con fructosa |
| Manzanilla | 🔴 | — |

## Cocinar por tandas y congelar (consulta del 22/12/2026)

Ysst cocina el domingo para toda la semana, congela casi todo y descongela cada ración el día antes.

- **FODMAP:** congelar no los aumenta. Una comida baja en FODMAP no pasa a ser alta por guardarla y recalentarla ([FODMAP Everyday](https://www.fodmapeveryday.com/why-leftovers-may-not-always-feel-the-same-to-a-sensitive-gut/)). Cocinar tampoco los reduce de forma fiable.
- **Almidón resistente:** el arroz, la patata y la pasta cocidos y enfriados forman algo más de almidón resistente ([CSIRO](https://www.csiro.au/en/research/health-medical/nutrition/resistant-starch)).
  - No es un FODMAP, pero fermenta en el colon.
  - A algunas personas con intestino sensible les da más gases ([NHS Cambridge](https://cuh.nhs.uk/patient-information/resistant-starch)).
  - Si las sobras de arroz o patata sientan peor que recién hechas, esta es la sospecha. Se prueba comparando con arroz recién hecho.
- **Seguridad alimentaria** (sobre todo el arroz, por *Bacillus cereus*):
  - Enfriar rápido y congelar en cuanto deje de humear, en menos de 1-2 horas.
  - Descongelar en la nevera, no en la encimera, y comer en las 24 horas siguientes.
  - Recalentar una sola vez, hasta que humee por dentro.
  - En nevera, sin congelar, la comida cocinada aguanta 3-4 días; el arroz, mejor 1 día.
- **Marinadas y salsas:** congelar no cambia nada. Siguen valiendo las reglas de siempre: sin ajo ni cebolla, y con las raciones de la tabla.

## SIBO

Ysst sospecha que puede tener un sobrecrecimiento bacteriano del intestino delgado (SIBO), por sus problemas intestinales.

- **Diagnóstico:** lo hace un médico digestivo, normalmente con un test de aliento de glucosa o lactulosa.
  - El test tiene falsos positivos y falsos negativos.
  - Exige una dieta especial el día antes y no haber tomado antibióticos ni probióticos las semanas previas. Hay que preguntar el protocolo al centro.
- **Tratamiento:** el principal son antibióticos, sobre todo rifaximina, y tratar la causa de fondo. La dieta baja en FODMAP se considera un **complemento** que puede aliviar síntomas, no un tratamiento que elimine el SIBO ([guía ACG 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC6884350/); [AGA 2020](https://pubmed.ncbi.nlm.nih.gov/32679220/)).
- SIBO, SII, celiaquía e intolerancia a la lactosa dan síntomas parecidos. Por eso conviene que lo vea un médico **antes** de pasar meses a dieta, y hacer el análisis de celiaquía mientras todavía se come gluten.

## Antes de empezar y señales de alarma

- Lo recomendable es hacerla con un **dietista-nutricionista**. Las guías (NICE, BSG, ACG, AGA) la ligan a un tiempo limitado y a supervisión.
- **Descartar la celiaquía antes de quitar el trigo**: el análisis solo es fiable si se está comiendo gluten (más de una comida al día durante unas 6 semanas).
- **Ir al médico** si hay sangre en las heces, pérdida de peso sin explicación, anemia, síntomas que despiertan por la noche, síntomas nuevos a partir de los 50 años, o antecedentes familiares de cáncer colorrectal, enfermedad inflamatoria intestinal o celiaquía.
- No se recomienda con antecedentes de trastornos de la conducta alimentaria.

## Límites de estos datos

- Desde la nube no se pudo abrir monashfodmap.com, PubMed ni la mayoría de webs. Todo sale de fragmentos de búsqueda de fuentes que citan a Monash.
- Las cifras dudosas están marcadas como tales en `notas` y en los informes («[sin verificar]», «las fuentes discrepan»).
- La referencia definitiva es la **app de Monash** (de pago, disponible en español), que se actualiza.
