# Guía Git/GitHub

## Introducción

En este repositorio dispones de una guía de uso básica sobre Git y GitHub en la que podrás aprender aspectos clave como la instalación, configuraciones, comandos más comunes, etc.

En los ejemplos de Git usarás la terminal. Para crear repositorios y trabajar con pull requests también usarás la interfaz web de GitHub. Si te interesa usar Git con una interfaz gráfica, consulta la [lista de clientes](https://git-scm.com/downloads/guis).

El proyecto de práctica se llama **guia-git-practica**. Puedes seguirlo paso a paso o [reproducir los ejemplos de Git en tu equipo](ejemplos/reproducir.py) con Python 3 y Git instalados:

```bash
python3 ejemplos/reproducir.py ../practica-local
```

Ejecuta el comando desde la raíz de la guía y elige una carpeta que aún no exista. Allí encontrarás dos copias del proyecto, un remoto local y las salidas en `salidas.md`. Los ejemplos muestran la salida en inglés para que coincida con la del script. Las rutas, los hashes y algunos mensajes pueden variar en tu equipo. En Windows, usa `python` si tu instalación invoca Python 3 con ese nombre.

El material está basado en documentación oficial de Git, diversos tutoriales y en nuestra propia experiencia como formadores.

<details>
  <summary style='font-weight: bold'>Tabla de contenidos</summary>

1. [¿Qué es Git?](#qué-es-git)
2. [¿Qué es GitHub?](#qué-es-github)
3. [Instalaciones](#instalaciones)
   - [Instalación Git](#instalación-git)
   - [Instalación GitHub CLI (opcional)](#instalación-github-cli-opcional)
4. [Configuración](#configuración)
   - [Configuraciones globales](#configuraciones-globales)
   - [Configuración de claves SSH (Opcional)](#configuración-de-claves-ssh-opcional)
5. [Comandos sistema de archivos](#comandos-sistema-de-archivos)
   - [Información](#información)
   - [Archivos y carpetas](#archivos-y-carpetas)
6. [Comandos Git](#comandos-git)
   - [Flujo básico local](#flujo-básico-local)
   - [Repositorio remoto (GitHub)](#repositorio-remoto-github)
   - [Gestión de ramas y colaboración](#gestión-de-ramas-y-colaboración)
   - [Herramientas de productividad](#herramientas-de-productividad)
7. [Preguntas frecuentes](#preguntas-frecuentes)
   - [Preguntas sobre Git](#preguntas-sobre-git)
   - [Preguntas sobre GitHub](#preguntas-sobre-github)
</details>

## ¿Qué es Git?

Git es un sistema de **control de versiones**, una herramienta que los desarrolladores de software utilizamos para **gestionar y hacer un seguimiento de los cambios en el código fuente a lo largo del tiempo**.

Con Git, puedes **guardar diferentes versiones** de tu proyecto, **revertir a versiones anteriores** si algo sale mal, y **trabajar en equipo de manera más eficiente**. Cada cambio que haces se registra en un historial, lo que te permite ver qué modificaciones se han hecho, cuándo, y por quién.

[⬆️ Volver a inicio](#introducción)

## ¿Qué es GitHub?

GitHub es una **plataforma de alojamiento de código fuente** que utiliza Git para el control de versiones. Es un servicio en línea donde los desarrolladores pueden **almacenar, gestionar y compartir sus proyectos** de software.

Con GitHub, puedes:

- **Guardar tus repositorios** en la nube, permitiendo el acceso desde cualquier lugar.
- **Colaborar con otros desarrolladores** en proyectos compartidos.
- **Hacer un seguimiento de los cambios** realizados en el código.
- **Revertir a versiones anteriores** si es necesario.
- **Trabajar en equipo** de manera más eficiente.

[⬆️ Volver a inicio](#introducción)

## Instalaciones

### Instalación Git

Si no sabes si ya tienes instalada una versión de Git, puedes comprobarlo con alguno de los siguientes comandos:

```bash
git -v
```

```bash
git --version
```

Puedes comprobar cual es la última versión disponible desde la [web oficial](https://git-scm.com/).

Si no lo tienes instalado, lo primero será realizar la instalación.

- **Windows:** Tan solo hay que descargar el [instalador oficial](https://git-scm.com/download/win) y seguir los pasos. Normalmente se suelen dejar las configuraciones que vienen por defecto, pero si tienes que elegir tu editor de código cuando te pregunte. Una vez finalizada la instalación ya podrás hacer uso de Git y de la terminal Git Bash.

- **Mac:** En [este vídeo](https://www.youtube.com/watch?v=KiHVmWr_bBY) lo explico paso a paso usando el gestor de paquetes Homebrew.

Para los repositorios remotos haremos uso de la plataforma GitHub, por lo que si todavía no has creado una cuenta, puedes hacerlo desde [aquí](https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F&source=header-home). Es un proceso muy sencillo, pero si te surge algún inconveniente te dejo también [este vídeo](https://www.youtube.com/watch?v=dGIsU9F4yW0) donde lo explico paso a paso.

[⬆️ Volver a inicio](#introducción)

### Instalación GitHub CLI (opcional)

En esta guía verás como todas las acciones de GitHub se realizan desde la web y se complementan visualmente con capturas, pero si lo prefieres también puedes usar la [CLI de GitHub](https://cli.github.com/) para realizar las mismas acciones desde la terminal.

## Configuración

### Configuraciones globales

Para poder usar Git necesitarás hacer un par de **configuraciones mínimas**. Estas configuraciones solo habrá que realizarlas una vez.

Configura el **nombre de usuario y correo electrónico**. Git los usará para identificar a quien pertenecen los commits. Los commits serán las versiones de nuestro código, lo cual veremos en detalle más adelante.

Configura tu nombre de **usuario global**:

```bash
git config --global user.name "nombre"
```

Configura tu **email global**:

```bash
git config --global user.email "email"
```

Puedes comprobar el **listado de configuraciones** aplicadas con el comando:

```bash
git config --list
```

Otra configuración que suelo realizar en mis clases es la de modificar el nombre de la rama principal al crear un repositorio. Antes se recomendaba usar el nombre **master**, pero actualmente la recomendación es que sea **main**, por lo que de esta manera aseguramos que siempre será así, coincidiendo con el nombre de la rama en el repositorio remoto.

Configura de forma global que el **nombre de la rama por defecto** sea "main":

```bash
git config --global init.defaultBranch main
```

Los **finales de línea** son gestionados de manera distinta entre sistemas operativos. Mientras que **Windows utiliza CRLF** (Carriage Return + Line Feed) como terminador de línea, los sistemas basados en **Linux y Mac OS utilizan solo LF** (Line Feed). Esta diferencia **puede generar conflictos al trabajar en proyectos colaborativos** donde se utilizan múltiples sistemas operativos.

Para **evitar estos conflictos**, Git ofrece configuraciones que permiten un manejo coherente de los finales de línea al compartir código entre diferentes plataformas.

**Mac / Linux**

Con `input`, Git convierte CRLF a LF al añadir cambios. Al extraer el contenido, conserva los finales de línea que estén almacenados.

```bash
git config --global core.autocrlf input
```

**Windows**

En Windows, se recomienda configurar Git para convertir automáticamente los finales de línea de LF a CRLF al extraer archivos, y revertirlos a LF al confirmar los cambios. Esto asegura que los archivos mantengan el formato adecuado para cada sistema.

```bash
git config --global core.autocrlf true
```

Estas son solo algunas de las configuraciones globales que puedes realizar en Git, pero existen muchas más. [Aquí](https://git-scm.com/docs/git-config) puedes acceder a la documentación oficial para ver el listado completo.

[⬆️ Volver a inicio](#introducción)

### Configuración de claves SSH (Opcional)

GitHub ofrece URLs HTTPS y SSH. Con HTTPS, usa Git Credential Manager, GitHub CLI o un token si Git te solicita credenciales. Con SSH, registra primero la clave pública en tu cuenta de GitHub. [Autenticación para repositorios remotos](https://docs.github.com/es/get-started/git-basics/about-remote-repositories).

La forma de realizarlo difiere ligeramente si estás usando un SO Mac, Windows o Linux, por lo que te dejo un [enlace](https://docs.github.com/es/authentication/connecting-to-github-with-ssh/about-ssh) con toda la documentación oficial al respecto.

[⬆️ Volver a inicio](#introducción)

## Comandos sistema de archivos

Es muy probable que necesites hacer uso del sistema de archivos a través de la terminal, por lo que aquí tienes un listado con los más habituales.

Estos comandos son para sistemas **Linux**, por lo que si estás usando Windows tendrás que usar la terminal **Git Bash** o instalar **Windows Subsystem for Linux (WSL)**, entre otras opciones.

### Información

#### Ver la ruta actual

```bash
pwd
```

Por ejemplo, si estás en la carpeta de práctica, la ruta termina en `guia-git-practica`.

[⬆️ Volver a inicio](#introducción)

#### Ver listado de carpetas y archivos del directorio actual

```bash
ls
```

```text
notas.txt
```

[⬆️ Volver a inicio](#introducción)

#### Ver listado de carpetas y archivos del directorio actual, incluidos los ocultos

```bash
ls -a
```

```text
.    ..    .git    notas.txt
```

[⬆️ Volver a inicio](#introducción)

### Archivos y carpetas

#### Moverte a otra carpeta

```bash
cd pruebas
```

```bash
# EJEMPLOS ↓
cd pruebas # Entra a la carpeta "pruebas"
cd pruebas/prueba1 # Entra a la carpeta "prueba1" dentro de "pruebas"

cd .. # Sale una carpeta
cd ../.. # Sale 2 carpetas
```

> [!TIP]
> Puedes entrar y/o salir de tantas carpetas a la vez como desees. Si usas la tecla tab te podrás ayudar del autocompletado.

[⬆️ Volver a inicio](#introducción)

#### Crear una carpeta

Cambia `pruebas` por el nombre que quieras usar.

```bash
mkdir pruebas
```

> [!IMPORTANT]
> No uses nombres con espacios, símbolos, acentos, letra ñ...

[⬆️ Volver a inicio](#introducción)

#### Crear un archivo

```bash
touch prueba.txt
```

[⬆️ Volver a inicio](#introducción)

#### Ver contenido de un archivo

```bash
cat prueba.txt
```

[⬆️ Volver a inicio](#introducción)

#### Editar un archivo

```bash
nano prueba.txt
```

> Existen diferentes editores como **nano**, **vim** o **gedit**.

[⬆️ Volver a inicio](#introducción)

#### Abrir carpeta en VS Code

```bash
code .
```

> Si no te funciona, tienes que entrar a VS code, abrir la paleta de comandos y ejecutar Install 'code' command in PATH.

[⬆️ Volver a inicio](#introducción)

#### Borrar archivos

Usa un archivo de prueba que puedas borrar.

```bash
rm prueba.txt
```

> Si intentas borrar un archivo inexistente, recibirás un mensaje de error.

```bash
# EJEMPLO ↓

rm prueba.txt
# rm: prueba.txt: No such file or directory
```

> [!TIP]
> Puedes borrar varios archivos a la vez indicando un nombre detrás de otro o indicando una extensión.

```bash
# EJEMPLO 1 ↓
rm prueba.txt prueba2.txt

# EJEMPLO 2 ↓
rm *.txt
```

> [!TIP]
> Si añades la opción -i te pedirá confirmación para ser borrado.

```bash
# EJEMPLO ↓

rm -i prueba.txt
# remove prueba.txt?
```

[⬆️ Volver a inicio](#introducción)

#### Borrar carpetas

Usa una carpeta de prueba. El comando borra la carpeta y todo su contenido.

```bash
# EJEMPLO ↓
rm -r pruebas
```

> [!WARNING]
> También se puede usar el comando `rm -rf`, pero esto borrará incluso los archivos protegidos contra escritura.

> [!CAUTION]
> El comando `rm -rf` puede eliminar archivos críticos del sistema y causar daños irreparables. Úsalo con mucho cuidado, especialmente con privilegios de super usuario (root).

[⬆️ Volver a inicio](#introducción)

## Comandos Git

### Flujo básico local

#### Iniciar repositorio y ver su estado

#### Crear un repositorio local

Crea una carpeta de práctica e inicia el repositorio en `main`:

```bash
mkdir guia-git-practica
cd guia-git-practica
git init -b main
```

```text
Initialized empty Git repository in ./guia-git-practica/.git/
```

La carpeta oculta `.git` almacena el historial y la configuración del repositorio. Antes de crear commits, comprueba que has configurado el nombre y el correo que quieres usar.

[⬆️ Volver a inicio](#introducción)

#### Ver el estado del repositorio

Crea `notas.txt` y comprueba su estado:

```bash
printf 'Horario: 09:00\n' > notas.txt
git status --short
```

```text
?? notas.txt
```

`??` indica que el archivo aún no está bajo seguimiento. Usa `git status` para ver la explicación completa.

[⬆️ Volver a inicio](#introducción)

### Seguimiento de archivos

#### Hacer seguimiento a todos los archivos

`git add` copia los cambios al área de preparación, también llamada *stage* o índice. El siguiente commit recoge el contenido que hayas preparado.

Desde la raíz del proyecto puedes preparar todos los cambios con `git add .`. Para este ejemplo, prepara solo `notas.txt`:

```bash
git add -- notas.txt
git status --short
```

```text
A  notas.txt
```

La `A` indica que el archivo se añadirá en el próximo commit. Para preparar los cambios de todo el repositorio desde cualquier carpeta del proyecto, puedes usar `git add -A`. Revisa antes qué cambios entrarán en el commit.

[⬆️ Volver a inicio](#introducción)

#### Hacer seguimiento de uno o varios archivos

Puede darse el caso de que no queramos hacer seguimiento de todos los archivos a la vez, por lo que tenemos la opción de hacerlo con un solo archivo o varios. Algunas formas de poder hacerlo son:

```bash
# Añade el archivo indicado
git add -- notas.txt
```

```bash
# Añade los archivos indicados
git add -- notas.txt materiales.txt
```

```bash
# Añade todos los archivos .js
git add *.js
```

[⬆️ Volver a inicio](#introducción)

#### Dejar de hacer seguimiento

**Quitar cambios del área de preparación.** Si el repositorio ya tiene un commit, puedes sacar los cambios de un archivo del *stage* y conservar tus ediciones:

```bash
git restore --staged -- notas.txt
```

También puedes usar `git reset -- notas.txt`, que cambia el índice y conserva los archivos de trabajo. Para sacar los cambios de todos los archivos, ejecuta `git restore --staged .` desde la raíz.

**Dejar de seguir un archivo.** `git rm --cached` quita el archivo del índice y conserva la copia del disco. Úsalo si acabas de preparar un archivo nuevo en un repositorio sin commits, o si quieres dejar de versionar un archivo que ya estaba en el historial. En el segundo caso, el próximo commit registra la retirada del archivo.

```bash
git rm --cached -- notas.txt
```

Si quieres continuar con el primer commit de la práctica, prepara de nuevo `notas.txt` con `git add -- notas.txt`.

[⬆️ Volver a inicio](#introducción)

### Commits

#### Crear un commit

Guarda los cambios que preparaste y comprueba el estado del repositorio:

```bash
git commit -m "Añade el horario del taller"
```

```text
[main (root-commit) 41be3ec] Añade el horario del taller
 1 file changed, 1 insertion(+)
 create mode 100644 notas.txt
```

```bash
git status
```

```text
On branch main
nothing to commit, working tree clean
```

**Revisar los cambios con `git diff`.** Cambia el horario de las 09:00 a las 10:00 y revisa el archivo antes de prepararlo.

```bash
printf 'Horario: 10:00\n' > notas.txt
git diff -- notas.txt
git diff --staged -- notas.txt
```

```diff
diff --git a/notas.txt b/notas.txt
index 96b5201..9b6f558 100644
--- a/notas.txt
+++ b/notas.txt
@@ -1 +1 @@
-Horario: 09:00
+Horario: 10:00
```

`git diff` compara el archivo de trabajo con el área de preparación. La línea con `-` muestra el horario anterior y la línea con `+`, el nuevo. En este punto, `git diff --staged` no muestra nada porque el área de preparación coincide con el último commit.

Prepara el cambio y repite las dos comparaciones.

```bash
git add -- notas.txt
git diff -- notas.txt
git diff --staged -- notas.txt
```

```diff
diff --git a/notas.txt b/notas.txt
index 96b5201..9b6f558 100644
--- a/notas.txt
+++ b/notas.txt
@@ -1 +1 @@
-Horario: 09:00
+Horario: 10:00
```

Ahora `git diff` no muestra nada porque el archivo de trabajo coincide con el área de preparación. `git diff --staged` compara el área de preparación con el último commit y muestra el cambio que vas a guardar.

Para seguir con la práctica desde las 09:00, descarta este cambio de ejemplo y restaura `notas.txt` desde el último commit en ambas ubicaciones.

```bash
git restore --source=HEAD --staged --worktree -- notas.txt
```

Añade un segundo commit para tener un historial con dos versiones:

```bash
printf 'Cuaderno\n' > materiales.txt
git add -- materiales.txt
git commit -m "Añade la lista de materiales"
```

[⬆️ Volver a inicio](#introducción)

#### Crear commit sin pasar por el área de stage

Si quieres realizar un nuevo commit de archivos que ya estaban en seguimiento, puedes saltarte el paso intermedio de añadirlos al stage añadiendo la bandera **-a** o **--all**.

Esto hará que se realice un commit de los **archivos modificados**. Si hay algún archivo nuevo no lo añadirá al commit, ya que habría que añadirlo al stage con `git add <nombre-archivo>`.

Lo más habitual es usar el comando con las dos banderas juntas. Quedaría así:

```bash
git commit -am "Actualiza el horario"
```

[⬆️ Volver a inicio](#introducción)

#### Modificar el mensaje del último commit

Es posible que al crear un commit te puedas equivocar al escribir el mensaje. En Git tenemos un comando el cual nos permite **modificar el mensaje del commit anterior** si este no se ha enviado todavía al repositorio remoto.

Para ello deberemos usar la bandera **--amend**.

```bash
git commit --amend -m "mensaje modificado"
```

[⬆️ Volver a inicio](#introducción)

#### Ver histórico de commits

Para ver los dos últimos commits con sus referencias, autor y fecha, ejecuta:

```bash
git log --decorate -2
```

```text
commit 10df5a908f0fbb0b07a62f69ca9939ffc82ba89e (HEAD -> main)
Author: Ana Demo <ana@example.com>
Date:   Thu Jan 1 10:00:00 2026 +0000

    Añade la lista de materiales

commit 41be3ecfa1e05a4686ae310af5b6ba435a471ed3
Author: Ana Demo <ana@example.com>
Date:   Thu Jan 1 10:00:00 2026 +0000

    Añade el horario del taller
```

El hash identifica el commit a partir de sus datos. `HEAD -> main` indica que estás en la rama `main`, que apunta a ese commit. Puedes añadir `--oneline` para resumir el historial:

```bash
git log --oneline --decorate -2
```

```text
10df5a9 (HEAD -> main) Añade la lista de materiales
41be3ec Añade el horario del taller
```

Añade `--graph` cuando quieras ver cómo se bifurcan y se unen las ramas. Si el historial se abre en un paginador como `less`, pulsa `q` para salir.

[⬆️ Volver a inicio](#introducción)

#### Ver los cambios de un commit con git show

En el historial anterior, busca el commit «Añade la lista de materiales». Pasa su hash a `git show` para ver el mensaje y los cambios que guardó. Si en tu historial aparece otro hash, usa el de tu copia.

```bash
git show 10df5a9
```

```text
commit 10df5a908f0fbb0b07a62f69ca9939ffc82ba89e
Author: Ana Demo <ana@example.com>
Date:   Thu Jan 1 10:00:00 2026 +0000

    Añade la lista de materiales

diff --git a/materiales.txt b/materiales.txt
new file mode 100644
index 0000000..34683c8
--- /dev/null
+++ b/materiales.txt
@@ -0,0 +1 @@
+Cuaderno
```

La línea `new file mode` indica que el commit añadió `materiales.txt`. El prefijo `+` en `+Cuaderno` señala la línea incorporada. Git usa el mismo formato de diff que viste al revisar cambios antes de confirmar.

[⬆️ Volver a inicio](#introducción)

#### Revertir cambios

Es posible que no todos los commits que hayas creado sean correctos, por lo que Git nos ofrece diversas formas de revertirlos según la situación.

Veamos algunas de ellas:

**Deshacer cambios del directorio de trabajo.** `git restore` recupera la versión que está en el área de preparación. Comprueba con `git diff` las ediciones que vas a descartar.

```bash
# Restaura ese archivo
git restore -- notas.txt

# Restaura todo el directorio de trabajo
git restore .

# Restaura todos los archivos con extensión .md
git restore -- '*.md'
```

Para recuperar el contenido de un commit concreto, indica el origen. Por ejemplo, `HEAD` identifica el commit actual:

```bash
git restore --source=HEAD -- notas.txt
```

> En ningún momento se ha visto modificado el historial de commits.

[⬆️ Volver a inicio](#introducción)

\- **Deshacer commit**

En el apartado anterior hemos visto cómo deshacer modificaciones de un archivo y este apartado veremos cómo deshacer commits, cambiándonos al que necesitemos.

> En esta ocasión si se modificará el historial de commits.

Usa `git reset` para mover la rama. Los tres comandos son alternativas y usan `HEAD~1` para indicar el commit anterior. Puedes sustituirlo por el hash del commit al que quieras volver.

**--soft:** Mueve el puntero de la rama al commit especificado, pero mantiene los cambios en el área de stage.

```bash
git reset --soft HEAD~1
```

**--mixed (por defecto):** Mueve el puntero de la rama y deshace los cambios del área de preparación, pero deja los cambios en el directorio de trabajo.

```bash
git reset --mixed HEAD~1
```

**--hard:** Mueve el puntero de la rama y sobrescribe el índice y el directorio de trabajo con el contenido del commit elegido.

> [!CAUTION]
> Reserva `git reset --hard` para cuando necesites mover la rama y descartar cambios locales deliberadamente. Antes, revisa `git status` y guarda lo que quieras conservar. Haz este ejercicio en el repositorio de práctica, con el directorio de trabajo limpio y los dos commits del ejemplo anterior.

```bash
git reset --hard HEAD~1
```

**Recuperar un commit con `git reflog`.** Después del reset, `main` apunta al primer commit y `git log --oneline` solo muestra el que añadió el horario. El reflog registra los movimientos de las referencias en tu copia local. Úsalo para localizar el commit al que apuntaba `HEAD` antes del reset.

```bash
git reflog -3
```

```text
41be3ec HEAD@{0}: reset: moving to HEAD~1
10df5a9 HEAD@{1}: commit: Añade la lista de materiales
41be3ec HEAD@{2}: commit (initial): Añade el horario del taller
```

En esta ejecución, `10df5a9` es el commit que queremos recuperar. Usa el hash correspondiente de tu salida para crear una rama de rescate y comprobar qué contiene el archivo.

```bash
git branch rescate 10df5a9
git show rescate:materiales.txt
```

```text
Cuaderno
```

Al consultar el reflog y crear la rama de rescate, `main` se queda donde estaba. Si quieres reincorporar el commit a `main`, ejecuta desde esa rama:

```bash
git merge --ff-only rescate
```

```text
Updating 41be3ec..10df5a9
Fast-forward
 materiales.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 materiales.txt
```

Una vez recuperado el commit en `main`, puedes borrar la rama temporal con `git branch -d rescate` antes de seguir con la práctica.

El reflog permite localizar commits que aún están disponibles en tu copia. Los cambios sin commit que descartó el reset quedan fuera de ese registro.

Si tu rama tiene al menos tres commits, puedes usar `HEAD~2` para retroceder dos.

```bash
git reset --soft HEAD~2
```

> [!NOTE]
> Si el commit ya está publicado, `git revert` crea otro commit con el cambio inverso y conserva el historial compartido. Identifica el commit con `git log --oneline` y sustituye `HASH` por su identificador:

```bash
git revert HASH
```

[⬆️ Volver a inicio](#introducción)

#### Renombrar y borrar archivos

Desde `guia-git-practica`, crea un repositorio separado para este ejercicio y guarda un borrador de partida.

```bash
git init -b main ../practica-archivos
cd ../practica-archivos
printf 'Borrador del taller\n' > borrador.txt
git add -- borrador.txt
git commit -m "Añade un borrador de práctica"
```

**Renombrar con `git mv`.** Cambia el nombre del archivo y prepara el renombrado para el próximo commit. También puedes indicar una ruta de destino para mover el archivo a otra carpeta existente.

```bash
git mv -- borrador.txt notas-taller.txt
git status --short
```

```text
R  borrador.txt -> notas-taller.txt
```

La `R` indica que el cambio de nombre está preparado. Confírmalo antes de continuar.

```bash
git commit -m "Renombra el borrador del taller"
```

**Borrar con `git rm`.** Elimina el archivo del disco y prepara su borrado para el próximo commit. Si quieres conservar la copia local y dejar de versionarla, usa [`git rm --cached`](#dejar-de-hacer-seguimiento).

```bash
git rm -- notas-taller.txt
git status --short
```

```text
rm 'notas-taller.txt'
D  notas-taller.txt
```

La `D` indica que el borrado está preparado. Confírmalo y revisa los dos commits.

```bash
git commit -m "Elimina las notas del taller"
git log --oneline -2
```

```text
5ba42a6 Elimina las notas del taller
0ea282c Renombra el borrador del taller
```

Vuelve a `guia-git-practica` con `cd -` antes de continuar con el repositorio remoto.

[⬆️ Volver a inicio](#introducción)

### Repositorio remoto (GitHub)

Hasta aquí tienes una copia local de `guia-git-practica` con dos commits. Usa un repositorio de práctica de tu cuenta para subirlos y probar la sincronización. Si ejecutaste el script de la introducción, su archivo `salidas.md` muestra cómo se comportan estas operaciones con un remoto local.

#### Crear el repositorio remoto

En GitHub, abre el menú **Create new…** y elige **New repository**. Usa `guia-git-practica` o elige otro nombre si ya lo tienes ocupado. Selecciona la visibilidad y deja desactivadas las opciones para añadir un README, un `.gitignore` o una licencia. Pulsa **Create repository** para crear el repositorio vacío y poder subir el historial que ya tienes.

![Formulario de GitHub con visibilidad privada, sin README, gitignore ni licencia, y el botón Create repository](screenshots/crear-repositorio.jpg)

Una vez creado, copia la URL HTTPS o SSH desde **Quick setup**.

![Panel Quick setup de GitHub con la opción HTTPS y la URL para copiar](screenshots/configuracion-rapida.jpg)

#### Vincular el remoto y subir los commits

Desde la copia local, añade la URL que copiaste. En los ejemplos, cambia `TU_USUARIO` por tu usuario y usa el nombre que hayas elegido para tu repositorio:

```bash
git remote add origin https://github.com/TU_USUARIO/guia-git-practica.git
git remote -v
git push -u origin main
```

`origin` es el nombre que le damos al remoto. `git remote -v` muestra sus URLs. Si ya existe un remoto llamado `origin`, revisa su URL antes de decidir si corresponde actualizarla con `git remote set-url origin URL`.

El primer push muestra una salida parecida a esta, generada con el remoto local:

```text
To ../remoto.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

`-u` vincula la rama local `main` con `origin/main`. En el resto del ejercicio podrás usar `git push` y `git pull` desde esa rama.

#### Marcar una versión con git tag

Una etiqueta permite identificar un commit concreto, por ejemplo el de una versión del proyecto. La rama seguirá avanzando con cada commit y la etiqueta seguirá señalando el commit que elegiste.

Desde `main`, justo después del primer envío del taller, crea la etiqueta `v1.0.0` y comprueba que aparece en la lista.

```bash
git tag -a v1.0.0 -m "Primera versión del taller"
git tag --list
```

```text
v1.0.0
```

`-a` crea una etiqueta anotada, con el nombre de quien la creó, la fecha y el mensaje indicado con `-m`. Usa `git show --no-patch v1.0.0` para ver esos datos y el commit asociado. Para una marca sencilla basta con `git tag hito-local`, que crea una etiqueta ligera en el commit actual.

La etiqueta se crea en tu copia local. Para publicar solo esta etiqueta en el remoto de práctica, ejecuta:

```bash
git push origin tag v1.0.0
```

```text
To ../remoto.git
 * [new tag]         v1.0.0 -> v1.0.0
```

En un repositorio de GitHub, puedes consultar la etiqueta publicada en **Tags**.

#### Clonar el repositorio

En un repositorio con contenido, pulsa el botón verde **Code** junto a **Add file**. Elige **HTTPS** o **SSH** y usa el icono de copia junto a la URL. Ejecuta el comando desde la carpeta donde quieras crear la segunda copia:

![Botón verde Code junto a Add file con el menú de clonación abierto, HTTPS seleccionado y el icono para copiar la URL](screenshots/clonar-repositorio.jpg)

```bash
git clone https://github.com/TU_USUARIO/guia-git-practica.git copia-taller
```

Git crea `copia-taller` y registra el remoto como `origin`. En el resto de esta sección, vuelve a la primera copia local cuando veas un comando de sincronización.

#### Descargar cambios

En la pestaña **Code** de GitHub, usa **Add file** y **Create new file**. Crea `ubicacion.txt` con la línea `Aula 2` y confirma el cambio en `main`. En la primera copia local, ejecuta:

```bash
git pull --ff-only
```

```text
From ../remoto
   10df5a9..aa4570c  main       -> origin/main
Updating 10df5a9..aa4570c
Fast-forward
 ubicacion.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 ubicacion.txt
```

`Fast-forward` indica que Git pudo mover la rama local hasta el nuevo commit remoto sin crear un commit de fusión. Si quieres inspeccionar primero lo que llegó, ejecuta `git fetch origin` y luego `git log --oneline HEAD..origin/main`. `fetch` actualiza las referencias del remoto en tu copia. `pull` además intenta integrar esos cambios en la rama actual.

#### Distinguir cambios locales, divergencia y conflicto

**Cambios locales sin commit.** En tu copia edita `notas.txt` para proponer `Horario: 11:00`. En GitHub cambia esa misma línea a `Horario: 10:00` y confirma el cambio en `main`. Si haces `git pull --ff-only`, Git se detendrá antes de sobrescribir tu edición:

```text
error: Your local changes to the following files would be overwritten by merge:
	notas.txt
```

Inspecciona la edición con `git diff -- notas.txt`. En este ejercicio guárdala en un commit. También podrías apartarla temporalmente con [stash](#stash) si aún no quieres confirmarla.

```bash
git add -- notas.txt
git commit -m "Propone empezar a las once"
git fetch origin
git status --short --branch
```

**Ramas divergentes.** Cada lado tiene un commit que el otro aún no contiene:

```text
## main...origin/main [ahead 1, behind 1]
```

Si intentas subir tu commit en ese estado, verás el rechazo `non-fast-forward`:

```text
 ! [rejected]        main -> main (non-fast-forward)
```

Para el ejercicio integra con `git pull --no-rebase`, que hace un merge. `git pull --ff-only` solo permite avance rápido y se detiene ante la divergencia. `git pull --rebase` vuelve a aplicar los commits locales sobre la rama remota y cambia su identidad.

**Conflicto de fusión.** Como ambos commits modificaron la misma línea, Git necesita una resolución:

```bash
git pull --no-rebase
git status --short
```

```text
Auto-merging notas.txt
CONFLICT (content): Merge conflict in notas.txt
Automatic merge failed; fix conflicts and then commit the result.
UU notas.txt
```

Abre `notas.txt`. Entre `<<<<<<< HEAD` y `=======` está la propuesta de tu rama local. Después del separador está la versión que se está integrando:

  ```text
  <<<<<<< HEAD
  Horario: 11:00
  =======
  Horario: 10:00
  >>>>>>> 396d6a349be5b66e261b3b58fc45fe3434f162b2
  ```

Reemplaza todo el bloque por la decisión final, `Horario: 10:30`, y verifica que el archivo quede con una sola línea:

```bash
git add -- notas.txt
git commit -m "Acuerda empezar a las diez y media"
git push
git status
```

Al final, `git status` debe indicar que el árbol de trabajo está limpio. Si durante el conflicto decides cancelar la fusión, ejecuta `git merge --abort` antes de confirmar la resolución.

[⬆️ Volver a inicio](#introducción)

### Gestión de ramas y colaboración

#### Crear y listar ramas

Una rama es una referencia que apunta a un commit. Al crearla desde `main`, las dos apuntan al mismo commit hasta que una avance. Para crear `pruebas` y pasar a ella en una sola operación, ejecuta:

```bash
git switch -c pruebas
git branch
```

```text
  main
* pruebas
```

El asterisco indica la rama actual. Si quieres consultarla sin listar todas, usa `git branch --show-current`. Con `git branch pruebas` crearías la rama sin cambiar a ella. Para cambiar a una rama existente usa `git switch pruebas`. `git switch -` vuelve a la rama anterior. En versiones antiguas de Git puedes usar `git checkout -b pruebas` para crear la rama y cambiar a ella, o `git checkout pruebas` para cambiar a una existente.

#### Ver cómo divergen dos ramas

Desde `pruebas`, crea un archivo de ejercicios y guarda el cambio. Luego vuelve a `main` y añade la agenda:

```bash
printf 'Primer commit y ramas\n' > ejercicios.txt
git add -- ejercicios.txt
git commit -m "Añade ejercicios del taller"

git switch main
printf 'Bienvenida y práctica\n' > agenda.txt
git add -- agenda.txt
git commit -m "Añade la agenda del taller"

git log --graph --oneline --decorate --branches -3
```

```text
* 817258c (HEAD -> main) Añade la agenda del taller
| * af748e6 (pruebas) Añade ejercicios del taller
|/
*   05ae51d (origin/main, origin/HEAD) Acuerda empezar a las diez y media
|\
```

`main` tiene la agenda y `pruebas` tiene los ejercicios. Para incorporar los ejercicios, quédate en `main` y fusiona `pruebas`:

```bash
git merge --no-edit pruebas
```

```text
Merge made by the 'ort' strategy.
 ejercicios.txt | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 ejercicios.txt
```

Después de la fusión, puedes avanzar `pruebas` hasta el commit de `main`. Si esa rama aún te sirve, actualízala así:

```bash
git switch pruebas
git merge --ff-only main
git push origin main
```

#### Abrir una pull request

Una pull request, o PR, propone integrar los cambios de una rama en otra. Desde `main`, crea una rama para añadir el portátil a la lista y publícala:

```bash
git switch main
git switch -c guia-materiales
printf 'Cuaderno\nPortátil\n' > materiales.txt
git add -- materiales.txt
git commit -m "Añade el portátil a la lista"
git push -u origin guia-materiales
```

En GitHub, abre **Pull requests** y selecciona **New pull request**. Confirma que la rama de destino (**base**) es `main` y la rama con cambios (**compare**) es `guia-materiales`. Añade un título y una descripción y pulsa **Create pull request**. En **Files changed**, comprueba que el diff muestra la línea añadida:

![Pull request de guia-materiales hacia main con Files changed seleccionado y la línea Portátil añadida a materiales.txt](screenshots/revisar-pull-request.jpg)

Si tu rol y las reglas del repositorio lo permiten, vuelve a la vista principal de la PR y usa el botón de fusión disponible. Para incorporar el resultado a tu copia local, vuelve a `main` y ejecuta `git pull --ff-only`.

#### Resolver un conflicto en una pull request

Para preparar otro conflicto, actualiza `main` y crea una rama que proponga un horario distinto:

```bash
git switch main
git pull --ff-only
git switch -c guia-horario
printf 'Horario: 12:00\n' > notas.txt
git commit -am "Propone empezar a las doce"
git push -u origin guia-horario
```

Desde la web de GitHub, edita la misma línea en `main` para proponer otra hora, por ejemplo `10:45`. Abre la PR desde `guia-horario` hacia `main`. GitHub señala el conflicto antes de fusionar:

![Aviso de conflicto en la pull request con el botón Resolve conflicts](screenshots/pull-request-conflicto.jpg)

Para un conflicto que pueda resolverse en la web, pulsa **Resolve conflicts**. Edita el contenido que debe conservarse, quita los marcadores y selecciona **Mark as resolved**. Al pulsar **Commit merge**, GitHub integra la rama de destino en la rama de la PR. Revisa de nuevo el diff antes de fusionar la PR. [Resolver un conflicto de fusión en GitHub](https://docs.github.com/es/pull-requests/how-tos/merge-and-close-pull-requests/resolving-a-merge-conflict-on-github).

![Editor con dos propuestas de horario en notas.txt y el botón Mark as resolved desactivado mientras quedan marcadores](screenshots/editor-conflictos.jpg)

Si GitHub no habilita el editor, integra `origin/main` en la rama de la PR desde tu equipo, resuelve los archivos, confirma la resolución y sube los cambios de esa rama.

#### Borrar una rama

Cuando ya no necesites una rama, cámbiate antes a otra. `git branch -d` aplica la comprobación de fusión con la rama que sigue o, si no tiene una, con la rama actual. Antes de recurrir al borrado forzado con `-D`, compara los commits y comprueba que realmente puedes prescindir de la rama.

```bash
git switch main
git branch -d pruebas
```

Si ya integraste `guia-materiales` y GitHub aún muestra esa rama remota, puedes borrarla desde la página de la PR o ejecutar:

```bash
git push origin --delete guia-materiales
```

[⬆️ Volver a inicio](#introducción)

### Herramientas de productividad

#### Stash

`git stash` guarda temporalmente los cambios pendientes. Por ejemplo, después de integrar los cambios del taller, añade el cierre a `agenda.txt` y aparta la edición para retomarla después:

```bash
git switch main
printf 'Bienvenida, práctica y cierre\n' > agenda.txt
git stash push -m "Cambios en la agenda"
git stash list
```

```text
Saved working directory and index state On main: Cambios en la agenda
stash@{0}: On main: Cambios en la agenda
```

`git stash` también sirve como forma corta de `git stash push`. Añade `-u` cuando quieras incluir los archivos sin seguimiento. Para inspeccionar un stash, usa `git stash show -p 'stash@{0}'`.

Recupera el último stash con `git stash pop`. Si la aplicación tiene éxito, Git retira esa entrada de la lista. Usa `git stash apply` para recuperar los cambios conservando la entrada. Para escoger una entrada concreta, localízala con `git stash list` y pásala al comando:

```bash
git stash apply 'stash@{0}'
```

Los stashes son locales al repositorio. Antes de borrar una copia local, revisa si tiene trabajo guardado con `git stash list`.

[⬆️ Volver a inicio](#introducción)

#### Alias

- **¿Qué son?**

En esta guía tan solo hemos visto algunos de los múltiples comandos que tenemos en git, muchos de ellos los cuales incluyen varios parámetros de configuración, lo que hace que los comandos sean más largos y difíciles de recordar.

Por eso, lo ideal es crear alias para los comandos más utilizados, para que puedas usarlos de forma más cómoda.

- **¿Cómo crear alias?**

En este ejemplo, `st` es el nombre del alias y `status` es el comando que ejecutará.

```bash
git config --global alias.st "status"
```

Puedes crear alias para cualquier comando de git y así usarlo de forma más cómoda y ahorrar tiempo.

- **¿Cómo ver los alias?**

Para ver los alias que tienes configurados puedes usar el comando:

```bash
git config --global --list
```

[⬆️ Volver a inicio](#introducción)

#### Ignorar archivos

Otro aspecto que tendrás que tener controlado es el de **ignorar archivos en Git**, porque no siempre querrás que absolutamente todo llegue al remoto.

Por ejemplo, no se recomienda subir la carpeta "node_modules" o los archivos de variables de entorno ".env".

Para **ignorar archivos en un repositorio en concreto**, tan solo tienes que crear un archivo ".gitignore" y añadir en él lo que quieres ignorar. Por ejemplo:

```
# Dependencias y configuración local
node_modules/
.env

# Archivos del sistema y registros
.DS_Store
*.log
```

Hay muchos patrones para ignorar archivos y carpetas, os dejo un [artículo de Atlassian donde explican todas las opciones](https://www.atlassian.com/es/git/tutorials/saving-changes/gitignore).

Si lo prefieres también puedes crear el archivo .gitignore con un [generador](https://www.toptal.com/developers/gitignore).

Para comprobar qué regla se aplica a un archivo, usa `git check-ignore -v`:

```bash
git check-ignore -v .env
```

Estas reglas se aplican a archivos sin seguimiento. Si ya añadiste `.env` al historial, usa `git rm --cached -- .env` y confirma el cambio para dejar de seguirlo y conservar la copia local. Las versiones anteriores siguen en el historial. Si publicaste una credencial, revócala o rótala.

También es posible **ignorar archivos de manera global** en todos los repositorios. Para ello debes crear el archivo .gitignore_global en la raíz del sistema `~/.gitignore_global` con los patrones de los archivos que quieras ignorar y añadirlo en la configuración de Git con el comando `git config --global core.excludesfile ~/.gitignore_global`.

[⬆️ Volver a inicio](#introducción)

## Preguntas frecuentes

### Preguntas sobre Git

<details>
  <summary>¿Qué es Git?</summary>

- Git es un sistema de control de versiones distribuido que permite a varios desarrolladores trabajar en un proyecto sin sobrescribir los cambios de los demás, manteniendo un historial detallado de los cambios.
</details>

<details>
  <summary>¿Cuál es la diferencia entre Git y otros sistemas de control de versiones?</summary>

- A diferencia de sistemas centralizados, Git es distribuido, lo que significa que cada desarrollador tiene una copia completa del historial del proyecto. Esto permite trabajar de forma independiente y fusionar los cambios más adelante.
</details>

<details>
  <summary>¿Qué es un “commit” en Git?</summary>

- Un commit es una instantánea de los cambios en el código. Sirve para guardar un conjunto específico de modificaciones con un mensaje que describe el propósito del cambio.
</details>

<details>
  <summary>¿Qué es un “branch” o rama en Git?</summary>

- Una rama es una línea de desarrollo independiente. Se utiliza para aislar el trabajo en diferentes funcionalidades o correcciones, y luego se puede fusionar con la rama principal.
</details>

<details>
  <summary>¿Cómo puedo ver el historial de commits en Git?</summary>

- Usando el comando `git log`, puedes ver el historial de commits en un repositorio, junto con los mensajes asociados y otros detalles como el autor y la fecha.
</details>

<details>
  <summary>¿Qué significa “stash” en Git?</summary>

- El comando `git stash` guarda temporalmente los cambios no confirmados en una pila para que puedas cambiar a otra rama sin necesidad de hacer commit o perder tu trabajo.
</details>

<details>
  <summary>¿Qué es el “merge” y el “rebase”?</summary>

- `git merge` integra los cambios de otra rama. Puede avanzar la rama actual o crear un commit de fusión. `git rebase` vuelve a aplicar los commits de una rama sobre otra base, lo que cambia sus identificadores.
</details>

<details>
  <summary>¿Cómo puedo deshacer cambios en Git?</summary>

- Usa `git restore` para descartar cambios en un archivo, `git reset` para mover la rama a un commit anterior o `git revert` para deshacer un commit publicado mediante otro commit. Consulta [Revertir cambios](#revertir-cambios).
</details>

<details>
  <summary>¿Qué es un conflicto en Git?</summary>

- Un conflicto ocurre cuando Git necesita que decidas cómo combinar los cambios. Consulta el [ejemplo de conflicto de fusión](#distinguir-cambios-locales-divergencia-y-conflicto).
</details>

<details>
  <summary>¿Cuál es la diferencia entre un repositorio local y un repositorio remoto?</summary>

- **Repositorio local**: Es una copia del proyecto almacenada en la computadora del desarrollador.
- **Repositorio remoto**: Es una copia del proyecto almacenada en un servidor, como GitHub, y accesible a otros desarrolladores.
</details>

### Preguntas sobre GitHub

<details>
  <summary>¿Qué es GitHub?</summary>

- GitHub es una plataforma de desarrollo colaborativo basada en Git. Permite a los desarrolladores alojar repositorios, colaborar en proyectos, y utilizar herramientas para revisión de código, control de versiones, y CI/CD.
</details>

<details>
  <summary>¿Qué es un “pull request” (PR)?</summary>

- Un pull request es una solicitud para que se revisen y potencialmente se fusionen los cambios de una rama en otra (generalmente de una rama de características o fix a la rama principal).
</details>

<details>
  <summary>¿Cuál es la diferencia entre un “fork” y un “clone” en GitHub?</summary>

- Hacer un fork crea una copia independiente del repositorio en tu cuenta de GitHub, mientras que clonar solo copia el repositorio localmente. Un fork es útil cuando quieres contribuir a un proyecto en el que no tienes permisos de escritura.
</details>

<details>
  <summary>¿Qué es GitHub Actions?</summary>

- GitHub Actions es una herramienta de integración continua (CI) y entrega continua (CD) que permite automatizar flujos de trabajo, como la ejecución de pruebas o el despliegue de código.
</details>

<details>
  <summary>¿Cómo contribuyo a un repositorio en GitHub?</summary>

- Generalmente, haces un fork del repositorio, creas una nueva rama, haces tus cambios, y luego creas un pull request para que el propietario del proyecto revise y acepte tus cambios.
</details>

<details>
  <summary>¿Cómo puedo configurar las ramas protegidas en GitHub?</summary>

- En la configuración de un repositorio, puedes habilitar ramas protegidas para evitar que se hagan commits directamente, forzando a que cualquier cambio pase por revisión mediante pull requests.
</details>

<details>
  <summary>¿Qué es un “gist” en GitHub?</summary>

- Un gist permite compartir fragmentos de código o archivos en GitHub. Puede ser público o secreto. Cualquiera que tenga la URL de un gist secreto puede verlo.
</details>

<details>
  <summary>¿Cómo resuelvo conflictos de merge en GitHub?</summary>

- Los conflictos de merge ocurren cuando Git no puede fusionar automáticamente los cambios. Debes resolver los conflictos manualmente editando los archivos en conflicto y luego hacer commit de la resolución.
</details>

---

[⬆️ Volver a inicio](#introducción)

Si te ha gustado esta guía guárdate el repositorio como favorito dándole a la ⭐️ y compártela con tus conocidos.
