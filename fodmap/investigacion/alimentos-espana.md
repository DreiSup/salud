# Dieta baja en FODMAP en España: productos, etiquetas y supermercados

Informe de un subagente de investigación (22/12/2026). Sale de fragmentos de búsqueda web: WebFetch no podía abrir monashfodmap.com desde la nube. Casi todas las raciones vienen de webs secundarias que citan a Monash (FODMAP Everyday, A Little Bit Yummy, George Eats, Karlijn's Kitchen, las guías de Diet vs Disease). Cuando se contradicen se ha puesto la cifra más prudente.

**Dónde están las fichas.** Las de cada alimento (jamón, chorizo, fiambres, gazpacho, tortilla de patatas, paella, legumbres, panes, quesos, bebidas vegetales, salsas, frutas y verduras de temporada…) están en `fodmap/alimentos.csv`, con su ración y la URL de la fuente en `notas`. Para consultarlas: `python scripts/fodmap.py buscar <alimento>`.

**Cambio de julio de 2024.** Monash cambió el corte de fructosa para la verdura fresca. Desde entonces el tomate, el pimiento rojo, el calabacín y los espárragos pueden tener raciones más pequeñas que en las listas antiguas. Para el dato definitivo, la app de Monash, que está en español.

## Lo que más importa en España

1. **Bebida de soja.** En España casi todas se hacen con habas enteras («habas de soja»), así que son rojas. Solo es apta la que pone «proteína de soja aislada».
2. **Ajo y cebolla escondidos.** El chorizo, el alioli, el sofrito, el tomate frito y los caldos de brick llevan ajo o cebolla: son rojos.
3. **Legumbres de bote.** Escurridas y lavadas, en ¼ de taza (≈ 42-46 g), son aptas; al lavarlas se va parte de los GOS. Las legumbres secas cocidas en casa (cocido, potaje) son rojas.
4. **Para dar sabor a ajo sin FODMAP:** aceite infusionado con ajo (los fructanos no pasan al aceite) y la parte verde de la cebolleta.
5. **«Sin gluten» o «sin lactosa» no garantizan nada.** Un estudio portugués de 2025 vio que alrededor del 32 % de los productos sin gluten y el 12 % de los sin lactosa eran altos en FODMAP (https://pubmed.ncbi.nlm.nih.gov/41062445/). Un estudio español de 2024 vio que los productos sin gluten tienen, de media, menos FODMAP que sus equivalentes con gluten, pero no todos son bajos (https://pubmed.ncbi.nlm.nih.gov/38642193/).
6. **Comer fuera:** pide «a la plancha, sin ajo ni cebolla». Ojo con el sofrito de la paella, el fumet, los caldos y el alioli.

## Palabras de la etiqueta que hay que vigilar

| En la etiqueta | Qué es | Qué hacer |
|---|---|---|
| Ajo en polvo, ajo deshidratado, sal de ajo | Fructanos concentrados | Rojo. Está en embutidos, caldos, patatas de sabores y sazonadores |
| Cebolla deshidratada o en polvo, «hortalizas deshidratadas» | Fructanos | Rojo. Está en caldos, sopas de sobre, salsas y tomate frito |
| «Aromas», «aromas naturales» | Pueden esconder extracto de ajo o cebolla, en poca cantidad | Al final de la lista suele tolerarse. «Aroma natural de cebolla» al principio: rojo (https://monashfodmap.com/blog/update-label-reading) |
| Inulina, fibra de achicoria, raíz de achicoria, FOS, fructooligosacáridos, oligofructosa | Fructanos añadidos como fibra o prebiótico | Evitar. Están en yogures, galletas «fibra», pan sin gluten, barritas, bebidas vegetales y fiambres |
| GOS, galactooligosacáridos | Prebiótico añadido | Evitar |
| Jarabe de glucosa-fructosa, jarabe de maíz alto en fructosa, fructosa, jarabe de fructosa | Fructosa en exceso | Evitar, sobre todo entre los primeros ingredientes. El «jarabe de glucosa» a secas es apto |
| Sorbitol E420, manitol E421, maltitol E965, xilitol E967, isomalt E953, lactitol E966 | Polioles | Evitar. Están en chicles y caramelos sin azúcar, chocolates «0 %», mermeladas light y productos para diabéticos (https://monashfodmap.com/blog/food-additives-and-fodmaps) |
| Eritritol E968 | Poliol que se absorbe bien | Suele tolerarse en cantidades normales. Monash lo da por aceptable; otras fuentes no. Algunas listas españolas lo dan por error como E958 |
| Sucralosa, aspartamo, acesulfamo K, estevia (glucósidos de esteviol), sacarina | No son FODMAP | Aptos (https://monashfodmap.com/blog/sweeteners-and-low-fodmap-diet/) |
| Miel | Fructosa en exceso | Como mucho 1 cucharadita; algunas fuentes dicen que no tiene ración apta |
| Sirope de agave | Fructosa en exceso | Rojo. El sirope de arce es la alternativa, en ración pequeña |
| Concentrado de zumo de manzana o pera, «zumo de frutas concentrado» | Fructosa y sorbitol | Evitar. Aparece en compotas, galletas «sin azúcares añadidos» y barritas |
| Lactosa, leche en polvo, leche desnatada en polvo, suero lácteo, suero de leche, sólidos lácteos | Lactosa | Al final de la lista (fiambres, embutidos) suele ser poca; al principio (postres, salsas, rebozados), no. La proteína de suero aislada lleva poca |
| Dextrosa, glucosa, maltodextrina, azúcar, sacarosa, almidón | No son FODMAP | Aptos: que no asusten en embutidos y fiambres |
| Harina de trigo, centeno o cebada, sémola, salvado de trigo, malta de cebada | Fructanos, y GLUTEN | El trigo como ingrediente menor está bien para los FODMAP; centeno o cebada como base, rojo. El gluten se vigila aparte |
| Espelta | Fructanos | Solo es apta en pan de masa madre tradicional; la harina y la pasta de espelta son rojas (https://monashfodmap.com/blog/are-all-spelt-products-low-in-fodmaps/) |
| Legumbres, harina de garbanzo o lenteja, proteína de guisante, «habas de soja» | GOS | Evitar como base. La proteína de soja aislada y el tofu firme son aptos |
| Psyllium (plantago), salvado de avena o de arroz | Fibra | Aptos en cantidades normales |

## Productos certificados bajos en FODMAP en España

- **Schär:** tiene más de 20 productos certificados por Monash en el mundo (panes, bases de pizza, picos). Vende en España, pero no se pudo confirmar qué productos de los de aquí llevan el sello: busca el logo en el envase (https://www.schaer.com/en-int/a/schaer-low-fodmap-products).
- **FODMAP Friendly:** tiene una página para España con filtro por país, que no se pudo abrir (https://fodmapfriendly.com/region/spain/).
- **Violife** (queso vegetal) tiene 15 productos FODMAP Friendly y se vende en España; no se sabe si el sello aparece en los envases europeos.
- **Helados Nordwik:** empresa española de helados adaptados a la dieta baja en FODMAP; no consta que tengan certificación (https://www.cdti.es/en/noticias/cesar-penalva-helados-nordwik-fodmap-salud-digestiva).
- No se encontró ninguna marca blanca certificada (Hacendado, Deluxe, Carrefour, Consum, Dia). La sección «certified products» de la app de Monash es la referencia.
