# salud

Registro crudo de lo que come y bebe Ysst, para integrarlo después en Higía (`DreiSup/HIGIA`). Contexto del proyecto en `docs/exportacion-2026-10-25.md`.

Fase de recogida de datos (60-90 días) sin intervenir: no valores ni aconsejes sobre la dieta salvo que se pida. Restricciones a vigilar: gluten y lactosa.

- **Dieta baja en FODMAP (desde el 22/12/2026)**: el registro de comidas está **en pausa**; Ysst solo pregunta qué puede comer. Skill `consulta-fodmap` (`.claude/skills/consulta-fodmap/SKILL.md`), tabla `fodmap/alimentos.csv` (se consulta y amplía con `scripts/fodmap.py`) y documentación en `fodmap/README.md`. Si un alimento no está en la tabla, se investiga y se da de alta.
- **Registrar comidas y dar de alta alimentos** (en pausa): skill `registrar-comida` (`.claude/skills/registrar-comida/SKILL.md`).
- **Modelo de datos**: `docs/modelo-de-datos.md`. Manda sobre cualquier otro documento.
- **Datos**: tablas CSV en `datos/`. Se escriben solo con `scripts/salud.py`, que valida antes de guardar.
- **Antes de cada commit**: `python scripts/salud.py validar` debe dar 0 errores.
- **Decisiones y contexto entre sesiones**: `docs/log-decisiones.md`. Léelo al empezar; si tomas una decisión, añádela ahí en la misma sesión.
- **Huecos y datos por confirmar**: `pendientes.md`. Si llega un dato pendiente, corrígelo y táchalo.
- **Web de consulta**: `web/` (Next.js estático, solo lectura). Lee `datos/` en el build; sus cálculos tienen que coincidir con `salud.py` (`cd web && npm test`). Si cambias cómo calcula `salud.py`, cambia también `web/lib/calculo.ts`.
- Los archivos temporales (JSON de entrada) van en `.tmp/`, que no se sube.
- **Ysst usa esto solo desde el móvil**, en sesiones de Claude Code en la nube. Cada comida se sube a `main` en cuanto se registra (`git pull --rebase origin main` antes, `git push origin HEAD:main` después), sin ramas ni pull requests: la sesión puede cerrarse en cualquier momento y otra sesión tiene que ver los datos. La hora sale de `python scripts/salud.py ahora` (Madrid), nunca de `date`, que en la nube da UTC.
