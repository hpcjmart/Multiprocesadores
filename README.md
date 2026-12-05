# Multiprocesadores

Repositorio con prácticas, ejemplos y ejercicios de programación paralela y concurrente desarrollados utilizando distintos modelos y paradigmas para sistemas multiprocesador.

## 📂 Estructura del repositorio

El proyecto está organizado en tres bloques principales según la tecnología de paralelización utilizada:

* **`MPI/`**: Implementaciones de paso de mensajes (*Message Passing Interface*) orientadas a sistemas de memoria distribuida.
* **`OpenMP/`**: Programas paralelos basados en directivas de compilación para arquitecturas de memoria compartida.
* **`Pthreads/`**: Gestión explícita de hilos (*POSIX Threads*) a bajo nivel en sistemas de memoria compartida.

---

## 🛠️ Requisitos previos

Para compilar y ejecutar los códigos de este repositorio en un entorno Linux/UNIX necesitarás:

* Compilador de C/C++ (`gcc` o `g++`) con soporte para OpenMP y Pthreads.
* Implementación de MPI (como **OpenMPI** o **MPICH**).

En sistemas basados en Debian/Ubuntu puedes instalar todo con:
```bash
sudo apt update
sudo apt install build-essential openmpi-bin libopenmpi-dev
```

---

## 🚀 Compilación y ejecución

### 1. MPI
Para compilar y ejecutar un programa en MPI (sustituye `N` por el número de procesos):
```bash
cd MPI
mpicc programa.c -o programa
mpirun -np N ./programa
```

### 2. OpenMP
Para compilar y ejecutar código con directivas OpenMP (opcionalmente puedes definir el número de hilos con `OMP_NUM_THREADS`):
```bash
cd OpenMP
gcc -fopenmp programa.c -o programa
OMP_NUM_THREADS=4 ./programa
```

### 3. Pthreads
Para compilar y ejecutar código usando la librería POSIX Threads:
```bash
cd Pthreads
gcc -pthread programa.c -o programa
./programa
```

---

## 👤 Autor

* **hpcjmart** - [GitHub](https://github.com/hpcjmart)

