import os
import subprocess
import sys

def run_command(command):
    print(f"Ejecutando: {command}")
    process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    for line in process.stdout:
        print(line.decode().strip())
    process.wait()
    if process.returncode != 0:
        print(f"Error al ejecutar: {command}")
        return False
    return True

def setup():
    # 1. Clonar el repositorio
    if not os.path.exists("yolov5"):
        print("Clonando YOLOv5...")
        if not run_command("git clone https://github.com/ultralytics/yolov5"):
            return
    else:
        print("La carpeta 'yolov5' ya existe.")

    # 2. Instalar dependencias adicionales (kagglehub)
    print("Instalando kagglehub...")
    run_command(f"{sys.executable} -m pip install kagglehub")

    # 3. Entrar en la carpeta y instalar dependencias de YOLOv5
    if os.path.exists("yolov5"):
        os.chdir("yolov5")
        print("Instalando dependencias de YOLOv5...")
        run_command(f"{sys.executable} -m pip install -r requirements.txt")
        print("\n[OK] Setup finalizado. Ya puedes empezar a trabajar.")
    else:
        print("Error: No se encontró la carpeta 'yolov5'.")

if __name__ == "__main__":
    setup()
