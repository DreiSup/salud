---
name: consulta-fodmap
description: Responde si Ysst puede comer un alimento, plato o producto en la dieta baja en FODMAP, consultando la tabla del repo (fodmap/alimentos.csv) y, si el alimento no está, investigándolo y dándolo de alta. Úsala siempre que pregunte "¿puedo comer…?", "¿es FODMAP…?", "¿esto es apto?", "¿cuánto puedo tomar de…?", mande una lista de ingredientes o una foto de una etiqueta para saber si es apta, o mencione la dieta FODMAP, aunque no nombre la skill.
---

# Consultas de la dieta baja en FODMAP

Desde el 22/12/2026 Ysst sigue una dieta baja en FODMAP y deja **en pausa** el registro de comidas (`registrar-comida`). Solo pregunta qué puede comer. Esta skill responde con datos de la tabla y, si falta un alimento, lo investiga y lo apunta para la próxima vez.

Contexto completo: `fodmap/README.md` (fases, reglas, señales de alarma). Investigación: `fodmap/investigacion/`.

## Flujo

0. **Sincroniza:** `git pull --rebase origin main`.
1. **Busca cada ingrediente** en la tabla:
   `python scripts/fodmap.py buscar <texto>`. La búsqueda no distingue tildes ni mayúsculas y mira nombre, alias, inglés e id. Si no sale, prueba sinónimos (plátano/banana, judías/alubias, maíz dulce/maíz).
2. **Si está, responde** con:
   - El estado (🟢 verde, 🟡 ámbar, 🔴 rojo, ⚪ depende).
   - La ración baja en FODMAP y a partir de cuánto pasa a alto, si constan.
   - El FODMAP responsable.
   - Las notas.
   - Cuando `estado` y `estado_pdf` no coinciden, dilo: el PDF de Diet vs Disease y Monash discrepan. **Manda Monash**, porque mide las raciones.
3. **Si no está, investiga**:
   - Orden de fuentes:
     1. Monash (monashfodmap.com, su app o dietistas que la citan).
     2. FODMAP Friendly.
     3. Dietistas o hospitales (NHS, King's College).
   - `WebFetch` no funciona desde la nube; usa `WebSearch` y sus fragmentos.
   - Después **dalo de alta** con un JSON en `.tmp/` y `python scripts/fodmap.py alta .tmp/<archivo>.json`.
   - Por último, `python scripts/fodmap.py validar` (0 errores) y commit + `git push origin HEAD:main`.
   - Si no encuentras datos fiables, dilo y no lo apuntes. Si lo apuntas como estimación, pon `estado: depende` y explícalo en `notas`.
4. **Platos y productos envasados:**
   - Descompón el plato en ingredientes y busca cada uno.
   - Lee la etiqueta buscando FODMAP escondidos; la lista de términos está en `fodmap/README.md`: ajo o cebolla en polvo, «aromas», inulina, achicoria, FOS, JMAF, polioles E420/E421/E965/E967/E953, miel, concentrados de zumo, lactosa y leche en polvo, harina de trigo o centeno, legumbres.
   - El veredicto es el del ingrediente más alto **en la cantidad que lleva**.
   - Recuerda la acumulación: varias raciones ámbar del mismo FODMAP en una comida se suman.
5. **Gluten y lactosa** se siguen vigilando, como en el resto del proyecto. Sin gluten no equivale a bajo en FODMAP: lo que importa son los fructanos del trigo, no el gluten.

## Formato de la tabla (`fodmap/alimentos.csv`)

| Columna | Qué lleva |
|---|---|
| `id` | slug sin tildes |
| `alimento` | nombre en español |
| `alias` | sinónimos separados por `;` |
| `nombre_en` | nombre en inglés |
| `categoria` | `fruta-verdura`, `lacteos`, `cereales-legumbres-frutos-secos`, `endulzantes-salsas`, `proteinas-grasas-especias`, `dulces-snacks`, `bebidas`, `platos-productos`, `suplementos` |
| `estado` | `verde`, `ambar`, `rojo` o `depende`; es el veredicto vigente |
| `racion_baja` | ración verde, con gramos y medida casera |
| `limite_alto` | cantidad a la que pasa a ámbar o rojo |
| `fodmaps` | `fructanos`, `gos`, `lactosa`, `fructosa`, `sorbitol`, `manitol` o `ninguno`, separados por `;` |
| `estado_pdf` | lo que dice el PDF de Diet vs Disease; vacío si el alimento no sale en él |
| `fuente` | `pdf-dvd`, `monash`, `fodmap-friendly`, `web` o varias con `;`; las URLs van en `notas` |
| `notas` | texto libre |
| `actualizado` | fecha AAAA-MM-DD |

Para actualizar una fila existente basta un JSON con el `id` y los campos que cambian.

## Qué no hacer

- No te inventes raciones. Si no hay dato, di que no lo hay.
- No uses `estado_pdf` como veredicto si `estado` ya tiene un dato de Monash.
- No des consejo médico. Si Ysst describe síntomas de alarma (sangre en heces, pérdida de peso sin explicación, síntomas nocturnos, anemia), recuérdale que lo consulte con un médico (`fodmap/README.md`).
