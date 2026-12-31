# Guía: página de guiones en GitHub + Codex

(Si algún día necesitás cuenta nueva de GitHub: github.com → Sign up, es gratis.)

## 1. El repositorio
Ya está creado en tu GitHub como **lechita-guiones**, en PRIVADO, con todo adentro.

## 2. Prender la página (GitHub Pages)
Con cuenta gratis, GitHub Pages solo funciona si el repositorio es PÚBLICO.
Público quiere decir que cualquiera con el enlace puede ver la página y los guiones.
1. Entrá a github.com → tu repositorio **lechita-guiones** → **Settings**.
2. Abajo del todo, en "Danger Zone", **Change visibility** → **Public** (solo si estás de acuerdo).
3. En el menú de la izquierda: **Pages**.
4. En "Branch" elegí **main** y la carpeta **/ (root)** → **Save**.
5. Esperá 1 o 2 minutos. Arriba sale el enlace: `https://<tu-usuario>.github.io/lechita-guiones/`. Guardalo en favoritos del celular.

## 3. Conectar Codex
1. Entrá a chatgpt.com/codex (o abrí la app de Codex).
2. Conectá tu GitHub (Codex te pide permiso la primera vez) y elegí el repositorio **lechita-guiones**.
3. Creá un "environment" para ese repositorio. Python 3 ya viene; no hace falta instalar nada.

## 4. Pedirle los guiones del día
1. En Codex, con el repositorio **lechita-guiones** elegido, pegá el texto de `PROMPT-CODEX.md`.
2. Codex escribe los 16, corre el revisor y guarda el día.
   - Si Codex te deja un "Pull Request" en vez de guardarlo directo: tocá **Create PR** y luego **Merge** en GitHub.
3. En 1 o 2 minutos la página muestra el día nuevo en la tira de días y en el calendario.

## 5. Que sea automático cada día
Si tu Codex tiene la opción de tareas programadas ("Automations" o "Scheduled"), creá una diaria con el mismo
texto de `PROMPT-CODEX.md` y el repositorio **lechita-guiones**. Si no la tiene, pegalo vos cada día (toma 10 segundos).

## Bueno saber
- Las marcas de "Audio grabado" se guardan en el navegador donde las marcaste (celular y compu van por separado).
- Subir audios a la página solo funciona en la versión de Claude.
- Los guiones de hoy (31 dic) y los originales (30 dic) ya vienen adentro.
