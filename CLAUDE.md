# Instrucciones para Claude en este repositorio

Responde en español. Este repo contiene un AI Skill en Markdown para el NAS de UGREEN en `extortion-case-hub/` (el Skill está escrito en inglés).

## Regla obligatoria: todo cambio al Skill pasa por el verificador

Después de CUALQUIER cambio en `extortion-case-hub/` (SKILL.md, references/, etc.) y antes de empaquetar, hacer commit o abrir un PR:

```
scripts/check-skill.sh
# equivale a: node tools/uliya-skill-kit/scripts/check-skill.mjs extortion-case-hub
```

1. Muestra el resultado tal cual: estado, errores primero, luego avisos; no los reescribas como aprobados.
2. Corrige todos los errores (bloquean la subida) y los avisos, incluidos `LINE_ENDING_CRLF` y `LINE_ENDING_MIXED` (normaliza a LF). Vuelve a correr el verificador completo hasta tener 0 errores y 0 avisos, o explica a Cesar cada aviso que no se pueda corregir.
3. `static-pass` solo significa validación estática local: no implica que el Skill esté subido, instalado ni probado en el NAS.
4. Si cambia algún archivo del Skill después de la verificación, el resultado deja de valer: vuelve a correrlo.
5. Reporta a Cesar el resultado del verificador en cada entrega.

## Reglas del verificador

- `tools/uliya-skill-kit/` es el kit oficial uliya-skill-kit 0.8.0 (versión en inglés), copiado sin modificar. No lo edites. Su guía está en `tools/uliya-skill-kit/SKILL.md` y `references/` (en particular `skill-format.md` y `check-workflow.md`).
- El verificador es de solo lectura y no usa red. Nunca copies `tools/` dentro de `extortion-case-hub/`: no debe empaquetarse en el ZIP del Skill.
- Nunca subas nada a SkillHub ni instales en un NAS sin que Cesar lo pida expresamente.
- Los ZIP `extortion-case-hub*.zip` de la raíz son versiones empaquetadas; no los regeneres sin que Cesar lo pida, y solo después de pasar el verificador.
- GitHub Actions (`.github/workflows/check-skill.yml`) corre el mismo verificador en cada push/PR que toque el Skill.

## Flujo con Cesar

Propón antes de cambiar el Skill y pide confirmación antes de hacer push o abrir PRs, salvo que Cesar lo haya pedido explícitamente en esa conversación.
