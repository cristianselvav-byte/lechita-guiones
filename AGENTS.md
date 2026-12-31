# Reglas para Codex en este repositorio

Este repo es una página (GitHub Pages) con 16 guiones nuevos por día para videos cortos "Lechita"
(historias narradas en inglés, personajes de bloques estilo Roblox, para toda la familia).

## Leé esto antes de escribir (todos los días)
- `GUIA-GUIONES.md`: la receta (gancho, estructura, humor, misterio, marcas, adaptación al español).
- `VOCABULARIO.md`: slang en inglés, español y nica, apto para niños.
- `REFERENCIAS-VIRALES.md`: lo que se vuelve viral. Al terminar el día, agregá 1 o 2 hallazgos nuevos al final de ese archivo
  (con fecha y de dónde salió), en tus propias palabras. Si encontrás slang nuevo, agregalo a VOCABULARIO.md.
- Si podés buscar en internet, buscá ideas y tendencias de historias cortas virales para inspirarte, pero nunca copies guiones ajenos.

## Qué podés tocar
- Agregás archivos nuevos en `guiones/`, la fecha nueva en `guiones/indice.json`, y sumás hallazgos a `REFERENCIAS-VIRALES.md` y `VOCABULARIO.md`.
- NO cambies `index.html`, `scripts/`, ni días anteriores, salvo que el dueño lo pida.
- Nunca borres un día que ya existe.

## Qué fecha toca
- Zona horaria: America/New_York. Hoy = `TZ=America/New_York date +%F`.
- Si `guiones/<hoy>.json` no existe, hacé el de hoy. Si ya existe, hacé el de mañana. Si los dos existen, no hagas nada y decilo.

## Formato del borrador (lo escribís vos en `borrador.json`, fuera de `guiones/`)
Una lista JSON de exactamente 16 objetos, en orden:
```json
[
  {"n": 0,
   "t": "The Rain Falls Up ☔",
   "d": "Resumen corto en español nica, una o dos líneas, sin spoilers del final.",
   "v": "[mysterious, quiet] In this world... the rain falls UP.\n\n[curious] You see, ...",
   "ve": "[mysterious, quiet] En este mundo... la lluvia cae para ARRIBA.\n\n[curious] Fijate que..."}
]
```
- `t`: título en inglés, Title Case, 2 a 6 palabras, con UN emoji al final. Que no se repita ningún título de los últimos 14 días.
- `d`: resumen en español nicaragüense (vos, "fijate", "chunche" está bien), sin malas palabras.
- `v`: el guion COMPLETO con marcas de emoción entre corchetes y MAYÚSCULAS para énfasis. Párrafos separados por `\n\n`.
- `ve`: el MISMO guion ADAPTADO al español (no traducido palabra por palabra): misma historia, personajes y giro,
  chistes reescritos para que peguen en español, apodo adaptado, 2 o 3 palabras nicas, tildes y ¿? ¡! completos.
  Empieza con `[mysterious, quiet] En este mundo...`. Las marcas de emoción van en inglés. Ver GUIA-GUIONES.md parte 8.
- No escribas `x` ni `m`: el script los calcula (`x` = sin marcas, `m` = duración).

## Cómo debe ser cada guion (calidad)
1. Primera línea = gancho fuerte: `[mysterious, quiet] In this world... <regla rara del mundo>.`
2. "You see, ..." explica el mundo con 3 detalles graciosos y visuales.
3. `And there's only one rule.` + la regla.
4. `But here's the weird part.` + una pista de misterio que se resuelve al final.
5. `And me?` el niño narrador, su defecto gracioso y su APODO (quién se lo puso y por qué). Chiste remate con [deadpan].
6. Un familiar dice un dicho entre comillas que después resulta ser la clave.
7. `Then one ...` la crisis: el pueblo entero en problemas, 3 o 4 intentos fallidos de adultos, cada uno con remate gracioso.
8. `That's when I understood.` el giro: el "monstruo" no era malo, tenía una razón tierna.
9. El defecto del niño es justo lo que salva el día.
10. Final cálido + última línea con misterio abierto (gancho para la parte 2), en [whispers] o [creepy, slow].
- Largo: 430 a 500 palabras sin marcas (unos 2:20 a 2:40). El script rechaza menos de 380 o más de 560.
  En español: entre 380 y 650 palabras sin marcas.
- Humor: juegos de palabras, dobles sentidos INOCENTES (aptos para niños), chistes de remate cortos, referencias que cualquiera entiende (escuela, cumpleaños, wifi, "left on read", "buffering", series), bromas entre amigos.
- Nada de violencia fuerte, sustos para adultos, romance, groserías, marcas registradas ni personajes famosos (nada de Marvel, Disney, Pokémon, Minecraft, etc.).
- Cada día: 16 reglas de mundo DISTINTAS entre sí y distintas a las de los últimos 7 días (leé `guiones/indice.json` y los títulos de esos días).
- Marcas de emoción para ElevenLabs v4, variadas, 1 o 2 por oración como máximo:
  [mysterious, quiet] [mysterious, slow] [whispers] [curious] [excited, fast] [deadpan] [sarcastic] [laughs] [sighs] [gasps]
  [gulps] [shouts] [scared] [panicking, fast] [nervous] [warm, gentle] [sad] [amazed] [proud] [mischievously] [creepy, slow] [yawns]
  Usá "..." para pausas dramáticas y MAYÚSCULAS en la palabra clave de una frase (no frases enteras).

## Cómo guardar (obligatorio, en este orden)
1. Escribí `borrador.json`.
2. Corré: `python3 scripts/nuevo_dia.py --fecha <FECHA> --entrada borrador.json`
3. Si dice "No guardé nada", arreglá lo que diga y volvé a correrlo hasta que diga "Listo".
4. Corré: `python3 scripts/nuevo_dia.py --revisar` (tiene que terminar sin error).
5. Borrá `borrador.json` (no se sube). Agregá tus 1 o 2 hallazgos a `REFERENCIAS-VIRALES.md`.
6. Commit con este mensaje exacto: `guiones: <FECHA> (16 nuevos)` y push a `main`.
7. Respondé con la fecha y la lista de los 16 títulos.
