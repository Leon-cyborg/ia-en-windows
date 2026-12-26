@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "wingetExe=%LOCALAPPDATA%\Microsoft\WindowsApps\winget.exe"

if /i "%~1"=="--diagnostico" (
    call :diagnostic
    exit /b 0
)
if /i "%~1"=="--catalogo" (
    call :catalog
    exit /b 0
)
if not "%~1"=="" (
    echo Uso: IA-en-Windows.cmd [--diagnostico ^| --catalogo]
    exit /b 2
)

:menu
echo.
echo === IA en Windows ===
echo [1] Revisar e instalar Claude Code
echo [2] Revisar e instalar Git
echo [3] Revisar e instalar Node.js LTS
echo [4] Revisar e instalar Visual Studio Code
echo [5] Diagnosticar herramientas
echo [6] Ver como instalar skills desde Codex
echo [7] Abrir la ayuda oficial de WinGet
echo [0] Salir
choice /c 12345670 /n /m "Elige una opcion: "
set "menuChoice=%errorlevel%"
if "%menuChoice%"=="8" exit /b 0
if "%menuChoice%"=="7" call :wingetHelp
if "%menuChoice%"=="6" call :skillsHelp
if "%menuChoice%"=="5" call :diagnostic
if "%menuChoice%"=="4" call :install "Microsoft.VisualStudioCode" "Visual Studio Code"
if "%menuChoice%"=="3" call :install "OpenJS.NodeJS.LTS" "Node.js LTS"
if "%menuChoice%"=="2" call :install "Git.Git" "Git"
if "%menuChoice%"=="1" call :install "Anthropic.ClaudeCode" "Claude Code"
if "%menuChoice%"=="0" exit /b 0
if "%menuChoice%"=="255" exit /b 1
goto :menu

:catalog
echo Claude Code: Anthropic.ClaudeCode
echo Git: Git.Git
echo Node.js LTS: OpenJS.NodeJS.LTS
echo Visual Studio Code: Microsoft.VisualStudioCode
echo Origen: winget
exit /b 0

:diagnostic
echo.
echo === Diagnostico de solo lectura ===
if exist "%wingetExe%" (
    "%wingetExe%" --version
    if errorlevel 1 echo WinGet esta presente, pero no se pudo ejecutar.
) else (
    echo WinGet no aparece en la ruta habitual de esta cuenta.
    echo Consulta la opcion 7 si lo necesitas.
)
call :detect "git.exe" "Git"
call :detect "node.exe" "Node.js"
call :detect "npm.cmd" "npm para Windows"
call :detect "code.cmd" "Visual Studio Code"
call :detect "claude.exe" "Claude Code"
call :detect "codex.exe" "Codex CLI binario"
call :detect "codex.cmd" "Codex CLI instalado con npm"
echo Las herramientas instaladas hace poco pueden requerir una terminal nueva.
echo Las aplicaciones de escritorio pueden aparecer fuera de PATH.
exit /b 0

:detect
"%SystemRoot%\System32\where.exe" $PATH:%~1 >nul 2>nul
if errorlevel 1 (
    echo %~2: no detectado en PATH.
) else (
    echo %~2: detectado en PATH.
)
exit /b 0

:install
echo.
if not exist "%wingetExe%" (
    echo WinGet no aparece en la ruta habitual de esta cuenta.
    echo Abre la opcion 7 para consultar la ayuda oficial.
    exit /b 1
)
echo Revisando %~2 [%~1] en la fuente winget...
"%wingetExe%" show --id "%~1" --exact --source winget
if errorlevel 1 (
    echo WinGet no pudo mostrar el paquete. Revisa su mensaje y usa la opcion 5.
    exit /b 1
)
echo.
echo Comando: winget install --id "%~1" --exact --source winget
choice /c SN /n /m "Instalar este paquete? [S/N] "
if not "%errorlevel%"=="1" (
    echo Instalacion cancelada.
    exit /b 0
)
"%wingetExe%" install --id "%~1" --exact --source winget
if errorlevel 1 (
    echo WinGet devolvio un error. Consulta el mensaje anterior.
    exit /b 1
)
echo WinGet termino. Abre una terminal nueva si el comando aun no aparece.
exit /b 0

:skillsHelp
echo.
echo En Codex puedes escribir:
echo Usa $skill-installer para mostrar las skills disponibles.
echo Si ya elegiste una, pide que revise la carpeta oficial de la skill antes de instalar.
echo Las dependencias adicionales se revisan por separado.
echo Ayuda oficial: https://github.com/openai/skills
choice /c SN /n /m "Abrir la guia oficial? [S/N] "
if "%errorlevel%"=="1" start "" "https://github.com/openai/skills"
exit /b 0

:wingetHelp
echo https://learn.microsoft.com/windows/package-manager/winget/
choice /c SN /n /m "Abrir la guia oficial? [S/N] "
if "%errorlevel%"=="1" start "" "https://learn.microsoft.com/windows/package-manager/winget/"
exit /b 0
