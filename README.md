# IA en Windows

Un menú en español para diagnosticar herramientas y preparar un entorno de IA. Funciona en Windows 10 u 11 con WinGet para el catálogo de instalación. Puedes abrir el menú desde el Explorador sin copiar comandos.

## Empezar

1. En GitHub abre **Code → Download ZIP** y extrae el archivo.
2. Abre `IA-en-Windows.cmd`. El código se puede revisar en GitHub antes de abrirlo.
3. Elige **Diagnosticar herramientas** o revisa un paquete. El menú muestra el resultado de WinGet y pide confirmación antes de instalar.

El catálogo inicial incluye Claude Code, Git, Node.js LTS y Visual Studio Code. El menú usa la fuente `winget` y el identificador exacto de cada paquete. WinGet y el instalador pueden mostrar sus propios avisos. La instalación de Claude Code y el acceso al servicio son pasos distintos.

El asistente usa la ruta habitual del alias de WinGet de tu cuenta. Si no lo encuentra allí, el diagnóstico sigue disponible. En un equipo administrado, sigue las restricciones de tu organización. El menú deja las políticas de PowerShell y la confirmación de cada instalador bajo el control de Windows.

### Si ya estás en PowerShell

```powershell
.\IA-en-Windows.cmd
.\IA-en-Windows.cmd --diagnostico
.\IA-en-Windows.cmd --catalogo
```

Si una herramienta recién instalada no se reconoce, cierra y vuelve a abrir la terminal. Si el mensaje señala específicamente a `npm.ps1`, revisa qué ejecutable detecta el menú y consulta a tu administrador si el equipo tiene políticas propias. Cuando tu entorno lo permite y ya tienes Node.js instalado, puedes comprobar la versión con el ejecutable de Windows `npm.cmd --version`. [Caso documentado en Node.js](https://github.com/nodejs/node/issues/62427)

## Instalar una skill

### Skill Finder para Codex

Abre `IA-en-Windows.cmd` y elige **8. Instalar Skill Finder para Codex**. El menú ofrece instalar Git, Python 3.12 de 64 bits y Ollama si faltan. Puedes revisar y cancelar cada instalación de WinGet. Después descarga el código y el índice de una [revisión fija de Skill Finder](https://github.com/yya007/SkillFinder/tree/e4ae3366b6092fee386c7ef9b0bfd28a747b8b20), prepara las dependencias Python en un entorno virtual y descarga el [modelo de embeddings de Ollama](https://ollama.com/library/qwen3-embedding:0.6b), de unos 639 MB. Hace una búsqueda de prueba antes de dejar la skill en su destino.

Si Ollama aún no está en ejecución, ábrelo desde el menú Inicio y vuelve a elegir la opción 8. Si Windows acaba de instalar programas y el menú todavía no los detecta, ciérralo y vuelve a abrirlo. Al terminar, abre una sesión nueva de Codex y escribe **«Usa $skill-finder para buscar una skill que resuma documentos»**.

El instalador nuevo usa `%USERPROFILE%\.codex\skills\skill-finder`, o la carpeta `skills\skill-finder` bajo `CODEX_HOME` si está configurado. También comprueba si hay una copia en `%USERPROFILE%\.agents\skills` y conserva las copias existentes. El entorno virtual queda en `%LOCALAPPDATA%\IA-en-Windows\SkillFinder`. El instalador añade a la nueva copia una nota para que Codex use ese intérprete.

### Otras skills

En Codex, pide **«Usa $skill-installer para mostrar las skills disponibles»**. Si ya tienes una skill en mente, indica el enlace a la carpeta que contiene su `SKILL.md`. Revisa de quién es, para qué agente sirve y qué dependencias necesita antes de instalarla. Si su autor pide Python, Ollama u otros componentes, revisa esas dependencias por separado. Para una skill de otro producto, usa el procedimiento de ese producto. [Repositorio oficial de skills de OpenAI](https://github.com/openai/skills)

## Agregar una herramienta al catálogo

Primero busca el programa con `winget search --source winget "nombre del programa"`. Verifica el identificador, el editor y los detalles con `winget show --id ID.EXACTO --exact --source winget`. Para solicitar una opción nueva en este repositorio, incluye el identificador y el enlace a la documentación oficial. [Guía de WinGet](https://learn.microsoft.com/en-us/windows/package-manager/winget/install)

## Por qué existe

Las incidencias públicas muestran problemas de detección de WinGet, resolución de `npm.ps1` y habilidades que no aparecen tras la instalación. Consulta los [casos y fuentes](FUENTES.md). Si reportas un problema, incluye tu versión de Windows, el programa elegido y el error visible. Omite credenciales y rutas personales.

[Licencia MIT](LICENSE)
