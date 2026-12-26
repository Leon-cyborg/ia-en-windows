# Casos y fuentes públicas

Los reportes siguientes muestran que el problema se repite entre usuarios. Sirven para diseñar el asistente y no permiten estimar cuántas personas lo sufren en cada país.

| Problema | Evidencia | Cómo lo aborda el menú |
| --- | --- | --- |
| WinGet no se reconoce tras instalar Windows | [WinGet #3832](https://github.com/microsoft/winget-cli/issues/3832) y [guía de diagnóstico de WinGet](https://github.com/microsoft/winget-cli/blob/master/doc/troubleshooting/README.md) | Comprueba el alias habitual de la cuenta y ofrece documentación oficial. |
| Una herramienta funciona en una terminal y en otra no | [WinGet #2391](https://github.com/microsoft/winget-cli/issues/2391) | El diagnóstico muestra qué ejecutables están en el PATH actual. |
| PowerShell bloquea `npm.ps1` | [Node.js #62427](https://github.com/nodejs/node/issues/62427) | Distingue el lanzador de Windows `npm.cmd` y conserva la configuración del equipo. |
| Una skill parece instalarse, pero no aparece en Codex para Windows | [Codex #20705](https://github.com/openai/codex/issues/20705) | Remite al instalador de skills dentro de Codex y a su documentación. El menú no repara problemas internos de Codex. |
| Claude Code deja de aparecer como comando tras una actualización | [Claude Code #103963](https://github.com/anthropics/claude-code/issues/103963) | Permite comprobar si el comando está en PATH y ver la ficha exacta de WinGet. |

Identificadores del catálogo verificados contra [la documentación de instalación de Claude Code](https://code.claude.com/docs/en/setup), [la guía de instalación de WinGet con Git](https://learn.microsoft.com/en-us/windows/package-manager/winget/install), [el manifiesto de Node.js LTS](https://github.com/microsoft/winget-pkgs/tree/master/manifests/o/OpenJS/NodeJS/LTS) y [el manifiesto de Visual Studio Code](https://github.com/microsoft/winget-pkgs/tree/master/manifests/m/Microsoft/VisualStudioCode).
