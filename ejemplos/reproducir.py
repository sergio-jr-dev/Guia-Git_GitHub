"""Ejecuta los ejemplos de la guía en repositorios locales desechables."""

import argparse
import os
from pathlib import Path
import shlex
import subprocess
from textwrap import indent


class Demostracion:
    def __init__(self, carpeta):
        self.carpeta = carpeta
        self.env = {clave: valor for clave, valor in os.environ.items() if not clave.startswith("GIT_")}
        self.env.update(
            GIT_CONFIG_GLOBAL=str(carpeta / "config-git-vacia"),
            GIT_CONFIG_NOSYSTEM="1",
            GIT_TERMINAL_PROMPT="0",
            GIT_AUTHOR_DATE="2026-01-01T10:00:00+00:00",
            GIT_COMMITTER_DATE="2026-01-01T10:00:00+00:00",
            LC_ALL="C",
        )
        self.salidas = []

    def git(self, repo, *args, titulo=None, error=None):
        resultado = subprocess.run(
            ["git", "-c", "color.ui=false", *args],
            cwd=self.carpeta / repo,
            env=self.env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
        )
        salida = resultado.stdout.replace(str(self.carpeta), ".")
        salida = "\n".join(linea.rstrip() for linea in salida.splitlines()).rstrip()
        if error is None and resultado.returncode:
            raise RuntimeError(f"Falló git {shlex.join(args)}\n{salida}")
        if error is not None and (resultado.returncode == 0 or error not in salida):
            raise RuntimeError(f"Se esperaba {error!r} al ejecutar git {shlex.join(args)}\n{salida}")
        if titulo:
            self.salidas.append(f"## {titulo}\n\n```bash\ngit {shlex.join(args)}\n```")
            if salida:
                self.salidas.append(f"```text\n{salida}\n```")
        return salida

    def escribir(self, repo, archivo, contenido):
        (self.carpeta / repo / archivo).write_text(contenido + "\n", encoding="utf-8")

    def identidad(self, repo, nombre, correo):
        self.git(repo, "config", "user.name", nombre)
        self.git(repo, "config", "user.email", correo)


def practicar_renombrado_y_borrado(demo):
    repo = "practica-archivos"
    (demo.carpeta / repo).mkdir()
    demo.git(repo, "init", "-b", "main")
    demo.identidad(repo, "Ana Demo", "ana@example.com")
    demo.escribir(repo, "borrador.txt", "Borrador del taller")
    demo.git(repo, "add", "--", "borrador.txt")
    demo.git(repo, "commit", "-m", "Añade un borrador de práctica")

    demo.git(repo, "mv", "--", "borrador.txt", "notas-taller.txt", titulo="Renombrar el borrador")
    demo.git(repo, "status", "--short", titulo="Renombrado preparado")
    demo.git(repo, "commit", "-m", "Renombra el borrador del taller", titulo="Confirmar el renombrado")

    demo.git(repo, "rm", "--", "notas-taller.txt", titulo="Eliminar el archivo renombrado")
    demo.git(repo, "status", "--short", titulo="Borrado preparado")
    demo.git(repo, "commit", "-m", "Elimina las notas del taller", titulo="Confirmar el borrado")
    demo.git(repo, "log", "--oneline", "-2", titulo="Historial del renombrado y el borrado")


def ejecutar(carpeta):
    demo = Demostracion(carpeta)
    ana = "guia-git-practica"
    leo = "leo"
    notas = "notas.txt"

    (carpeta / ana).mkdir()
    demo.git(ana, "init", "-b", "main", titulo="Iniciar el repositorio")
    demo.identidad(ana, "Ana Demo", "ana@example.com")
    demo.escribir(ana, notas, "Horario: 09:00")
    demo.git(ana, "status", "--short", titulo="Archivo sin seguimiento")
    demo.git(ana, "add", "--", notas)
    demo.git(ana, "status", "--short", titulo="Archivo preparado")
    demo.git(ana, "commit", "-m", "Añade el horario del taller", titulo="Primer commit")
    demo.git(ana, "status", titulo="Árbol de trabajo limpio")
    demo.escribir(ana, notas, "Horario: 10:00")
    demo.git(ana, "diff", "--", notas, titulo="Ver la edición antes de git add")
    demo.git(ana, "diff", "--staged", "--", notas, titulo="Consultar el área de preparación antes de git add")
    demo.git(ana, "add", "--", notas, titulo="Preparar el cambio de horario")
    demo.git(ana, "diff", "--", notas, titulo="Consultar cambios pendientes después de git add")
    demo.git(ana, "diff", "--staged", "--", notas, titulo="Ver la edición preparada después de git add")
    demo.git(ana, "restore", "--source=HEAD", "--staged", "--worktree", "--", notas, titulo="Restaurar el horario del ejercicio")

    demo.escribir(ana, "materiales.txt", "Cuaderno")
    demo.git(ana, "add", "--", "materiales.txt")
    demo.git(ana, "commit", "-m", "Añade la lista de materiales")
    demo.git(ana, "log", "--decorate", "-2", titulo="Historial detallado")
    demo.git(ana, "log", "--oneline", "--decorate", "-2", titulo="Historial abreviado")
    commit_materiales = demo.git(ana, "rev-parse", "--short", "HEAD")
    demo.git(ana, "show", commit_materiales, titulo="Ver los cambios de un commit")

    commit_original = demo.git(ana, "rev-parse", "HEAD")
    demo.git(ana, "reset", "--hard", "HEAD~1", titulo="Retroceder al primer commit")
    demo.git(ana, "log", "--oneline", titulo="Historial de la rama tras el reset")
    demo.git(ana, "reflog", "-3", titulo="Localizar el commit anterior al reset")
    commit_rescatado = demo.git(ana, "rev-parse", "--short", "HEAD@{1}")
    demo.git(ana, "branch", "rescate", commit_rescatado, titulo="Crear la rama de rescate")
    demo.git(ana, "show", "rescate:materiales.txt", titulo="Comprobar el contenido rescatado")
    demo.git(ana, "merge", "--ff-only", "rescate", titulo="Recuperar el commit en main")
    if demo.git(ana, "rev-parse", "HEAD") != commit_original:
        raise RuntimeError("La rama main no volvió al commit anterior al reset.")
    demo.git(ana, "branch", "-d", "rescate")

    practicar_renombrado_y_borrado(demo)

    demo.git(".", "init", "--bare", "-b", "main", "remoto.git")
    demo.git(ana, "remote", "add", "origin", "../remoto.git")
    demo.git(ana, "remote", "-v", titulo="Listar los remotos")
    demo.git(ana, "push", "-u", "origin", "main", titulo="Primer push")
    demo.git(ana, "tag", "-a", "v1.0.0", "-m", "Primera versión del taller", titulo="Crear una etiqueta anotada")
    demo.git(ana, "tag", "--list", titulo="Listar las etiquetas")
    demo.git(ana, "show", "--no-patch", "v1.0.0", titulo="Consultar la etiqueta")
    demo.git(ana, "push", "origin", "tag", "v1.0.0", titulo="Publicar la etiqueta")
    demo.git(".", "clone", "remoto.git", leo, titulo="Clonar el repositorio")
    demo.identidad(leo, "Leo Demo", "leo@example.com")
    demo.escribir(leo, "ubicacion.txt", "Aula 2")
    demo.git(leo, "add", "--", "ubicacion.txt")
    demo.git(leo, "commit", "-m", "Indica el aula del taller")
    demo.git(leo, "push")
    demo.git(ana, "pull", "--ff-only", titulo="Avance rápido")

    demo.escribir(leo, notas, "Horario: 10:00")
    demo.git(leo, "commit", "-am", "Propone empezar a las diez")
    demo.git(leo, "push")
    demo.escribir(ana, notas, "Horario: 11:00")
    demo.git(ana, "pull", "--ff-only", error="would be overwritten", titulo="Cambios locales sin commit")
    demo.git(ana, "add", "--", notas)
    demo.git(ana, "commit", "-m", "Propone empezar a las once")
    demo.git(ana, "fetch", "origin")
    demo.git(ana, "status", "--short", "--branch", titulo="Ramas divergentes")
    demo.git(ana, "push", error="non-fast-forward", titulo="Push rechazado")
    demo.git(ana, "pull", "--no-rebase", error="CONFLICT (content)", titulo="Conflicto al fusionar")
    demo.git(ana, "status", "--short", titulo="Archivo sin resolver")
    marcadores = (carpeta / ana / notas).read_text(encoding="utf-8").rstrip()
    bloque = indent(f"```text\n{marcadores}\n```", "  ")
    demo.salidas.append(f"## Contenido de {notas} con conflicto\n\n{bloque}")
    demo.escribir(ana, notas, "Horario: 10:30")
    demo.git(ana, "add", "--", notas)
    demo.git(ana, "commit", "-m", "Acuerda empezar a las diez y media", titulo="Confirmar la resolución")
    demo.git(ana, "push", titulo="Subir el conflicto resuelto")

    demo.git(ana, "switch", "-c", "pruebas")
    demo.git(ana, "branch", titulo="Listar ramas")
    demo.escribir(ana, "ejercicios.txt", "Primer commit y ramas")
    demo.git(ana, "add", "--", "ejercicios.txt")
    demo.git(ana, "commit", "-m", "Añade ejercicios del taller")
    demo.git(ana, "switch", "main")
    demo.escribir(ana, "agenda.txt", "Bienvenida y práctica")
    demo.git(ana, "add", "--", "agenda.txt")
    demo.git(ana, "commit", "-m", "Añade la agenda del taller")
    demo.git(ana, "log", "--graph", "--oneline", "--decorate", "--branches", "-3", titulo="Grafo de ramas")
    demo.git(ana, "merge", "--no-edit", "pruebas", titulo="Fusionar una rama local")
    demo.git(ana, "switch", "pruebas")
    demo.git(ana, "merge", "--ff-only", "main", titulo="Actualizar una rama local")
    demo.git(ana, "push", "origin", "main")
    demo.git(ana, "switch", "-c", "guia-materiales")
    demo.escribir(ana, "materiales.txt", "Cuaderno\nPortátil")
    demo.git(ana, "add", "--", "materiales.txt")
    demo.git(ana, "commit", "-m", "Añade el portátil a la lista")
    demo.git(ana, "push", "-u", "origin", "guia-materiales", titulo="Publicar una rama")
    demo.git(ana, "switch", "main")

    demo.escribir(ana, "agenda.txt", "Bienvenida, práctica y cierre")
    demo.git(ana, "stash", "push", "-m", "Cambios en la agenda", titulo="Guardar un stash con mensaje")
    demo.git(ana, "stash", "list", titulo="Listar los stashes")
    demo.git(ana, "stash", "pop", titulo="Recuperar el último stash")
    demo.git(ana, "restore", "--", "agenda.txt")
    if demo.git(ana, "status", "--porcelain"):
        raise RuntimeError("El escenario terminó con cambios pendientes en la copia de Ana.")

    version = demo.git(".", "--version")
    encabezado = f"# Salidas de los ejemplos\n\nGeneradas con `{version}` en un remoto local."
    (carpeta / "salidas.md").write_text("\n\n".join([encabezado, *demo.salidas]) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directorio", type=Path, help="ruta nueva donde preparar la práctica")
    args = parser.parse_args()
    carpeta = args.directorio.resolve()
    try:
        carpeta.mkdir()
    except FileExistsError:
        parser.error(f"usa un directorio nuevo. Ya existe {carpeta}")
    ejecutar(carpeta)
    print(f"Práctica generada en {carpeta}")


if __name__ == "__main__":
    main()
