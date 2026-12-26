"""Instalador de Skill Finder para el menu IA en Windows."""

import argparse
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
from urllib.error import URLError
from urllib.request import ProxyHandler, build_opener
import venv


SOURCE = "https://github.com/yya007/SkillFinder.git"
REVISION = "e4ae3366b6092fee386c7ef9b0bfd28a747b8b20"
MODEL = "qwen3-embedding:0.6b"
OLLAMA_ENDPOINT = "http://127.0.0.1:11434"
REQUIRED_FILES = ("SKILL.md", "LICENSE", "scripts/search.py", "scripts/requirements.txt",
                  "data/index.faiss", "data/metadata.jsonl")


def skill_directories():
    home = Path.home()
    codex = Path(os.environ.get("CODEX_HOME") or home / ".codex").expanduser()
    return codex / "skills" / "skill-finder", home / ".agents" / "skills" / "skill-finder"


def existing_skill(candidates=None):
    for candidate in candidates if candidates is not None else skill_directories():
        if os.path.lexists(candidate):
            return candidate
    return None


def tools_required():
    absent = [name for name in ("git.exe", "ollama.exe") if not shutil.which(name)]
    if absent:
        raise RuntimeError("Falta en PATH: " + ", ".join(absent) +
                           ". Si lo acabas de instalar, vuelve a abrir el menu.")


def git_checkout(stage):
    git = shutil.which("git.exe")
    subprocess.run([git, "init", "--quiet", "--template=", str(stage)], check=True)
    subprocess.run([git, "-C", str(stage), "fetch", "--depth=1", SOURCE, REVISION], check=True)
    subprocess.run([git, "-C", str(stage), "checkout", "--quiet", "--detach", REVISION], check=True)
    actual = subprocess.check_output([git, "-C", str(stage), "rev-parse", "HEAD"], text=True).strip()
    if actual != REVISION or not all((stage / item).is_file() for item in REQUIRED_FILES):
        raise RuntimeError("No se encontro la version exacta de Skill Finder con su indice.")


def add_runtime_note(stage, interpreter):
    skill = stage / "SKILL.md"
    front, separator, body = skill.read_text(encoding="utf-8").partition("\n---\n")
    if not front.startswith("---\n") or not separator:
        raise RuntimeError("El archivo SKILL.md no tiene el encabezado esperado.")
    guidance = (
        "\n## Runtime instalado por IA en Windows\n\n"
        "En esta copia, para todas las llamadas a `scripts/search.py`, usa el "
        f"interprete `{interpreter}` en vez de `python`. Abre la carpeta de esta skill "
        "como directorio de trabajo o usa la ruta absoluta del script. "
        "Las dependencias se instalaron en su entorno virtual.\n"
    )
    skill.write_text(front + separator + guidance + body, encoding="utf-8")


def prepare_model(endpoint):
    try:
        # The local API should never go through a configured proxy.
        with build_opener(ProxyHandler({})).open(endpoint + "/api/version", timeout=3):
            pass
    except (URLError, TimeoutError) as error:
        raise RuntimeError("Abre Ollama desde el menu Inicio y vuelve a elegir la opcion 8.") from error
    environment = {**os.environ, "OLLAMA_HOST": endpoint}
    subprocess.run([shutil.which("ollama.exe"), "pull", MODEL], check=True, env=environment)


def verify_local_search(stage, interpreter, endpoint):
    # The upstream CLI can fall back to a remote search. Verify the local index directly.
    program = """
import importlib.util
from pathlib import Path
import sys

root, endpoint = Path(sys.argv[1]), sys.argv[2]
spec = importlib.util.spec_from_file_location("skillfinder_search", root / "scripts" / "search.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
index, metadata = module.load_index(str(root / "data" / "index.faiss"),
                                   str(root / "data" / "metadata.jsonl"))
results = module.search("summarize local markdown files", index, metadata, propose_n=1,
                        ollama_url=endpoint)
if not results:
    raise RuntimeError("La busqueda local no devolvio resultados.")
print(f"Busqueda local verificada: {len(results)} resultados.")
"""
    subprocess.run([str(interpreter), "-I", "-c", program, str(stage), endpoint], cwd=stage,
                   check=True, timeout=120)


def install(*, isolated_root=None, endpoint=OLLAMA_ENDPOINT):
    if os.name != "nt" or sys.version_info[:2] != (3, 12) or struct.calcsize("P") != 8:
        raise RuntimeError("Esta opcion requiere Windows y Python 3.12 de 64 bits.")
    candidates = skill_directories() if isolated_root is None else (isolated_root / "skills" / "skill-finder",)
    previous = existing_skill(candidates)
    if previous:
        if not (previous / "SKILL.md").is_file():
            raise RuntimeError(f"Ya hay una carpeta reservada sin SKILL.md: {previous}. Revisala antes de reintentar.")
        print(f"Skill Finder ya existe en {previous}. Se conserva tu instalacion.")
        return
    tools_required()
    dest = candidates[0]
    if isolated_root is None:
        local = os.environ.get("LOCALAPPDATA")
        if not local:
            raise RuntimeError("Windows no indica la carpeta LOCALAPPDATA para las dependencias.")
        runtime_base = Path(local) / "IA-en-Windows" / "SkillFinder"
    else:
        runtime_base = isolated_root / "runtime"
    runtime = runtime_base / REVISION[:12] / "venv"
    interpreter = runtime / "Scripts" / "python.exe"
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".skill-finder-stage-", dir=dest.parent) as work:
        stage = Path(work) / "source"
        git_checkout(stage)
        prepare_model(endpoint)
        if not interpreter.is_file():
            venv.EnvBuilder(with_pip=True).create(runtime)
        subprocess.run([str(interpreter), "-I", "-m", "pip", "--isolated", "install",
                        "--index-url", "https://pypi.org/simple", "--only-binary=:all:", "--no-cache-dir",
                        "-r", str(stage / "scripts" / "requirements.txt")], check=True)
        verify_local_search(stage, interpreter, endpoint)
        add_runtime_note(stage, interpreter)
        # Windows rename refuses to replace an existing destination.
        stage.rename(dest)
    print(f"Skill Finder instalado en {dest}. Abre una sesion nueva de Codex.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--diagnostico", action="store_true", help="Muestra las rutas y ejecutables sin instalar.")
    args = parser.parse_args()
    try:
        if args.diagnostico:
            print("Destino de Codex:", skill_directories()[0])
            print("Skill existente:", existing_skill() or "no detectada")
            for tool in ("git.exe", "ollama.exe"):
                print(tool + ":", shutil.which(tool) or "no detectado")
        else:
            install()
    except (OSError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"No se pudo terminar la instalacion: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
