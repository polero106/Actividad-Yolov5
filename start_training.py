import os
import subprocess
import sys

def start_automation():
    print("--- INICIANDO AUTOMATIZACIÓN DE ENTRENAMIENTO YOLOv5 ---")
    
    # 1. Definir rutas
    base_dir = os.path.dirname(os.path.abspath(__file__))
    yolov5_dir = os.path.join(base_dir, "yolov5")
    coco_yaml = os.path.join(yolov5_dir, "data", "coco128.yaml")
    personal_yaml = os.path.join(base_dir, "personalizado.yaml")
    
    # 2. Crear personalizado.yaml basado en coco128.yaml
    # Nota: Ya tenemos un personalizado.yaml configurado para nuestro dataset, 
    # pero este script asegura que esté en la raíz para que train.py lo encuentre fácilmente
    # o simplemente lo usamos como referencia. Según las instrucciones del usuario:
    # "Usa de base coco128.yaml... indica tu número de clases y etiqueta... guárdalo como personalizado.yaml"
    
    print(f"Configurando {personal_yaml}...")
    
    # Contenido para nuestro dataset de 6 clases
    yaml_content = f"""# Dataset personalizado para Detección de Basura
path: {os.path.join(base_dir, 'data')} # ruta absoluta para evitar fallos
train: train/images
val: valid/images

# Classes
nc: 6
names: ['cardboard', 'glass', 'metal', 'paper', 'plastic', 'trash']
"""
    
    with open(personal_yaml, 'w') as f:
        f.write(yaml_content)
    
    print(f"[OK] Archivo {os.path.basename(personal_yaml)} generado correctamente.")

    # 3. Ejecutar el entrenamiento
    # Comando solicitado: python train.py --img 640 --batch 16 --epochs 3 --data personalizado.yaml --weights yolov5s.pt --cache
    print("\nLanzando el entrenamiento (3 epochs de prueba)...")
    
    # Cambiamos al directorio de yolov5 para ejecutar train.py
    os.chdir(yolov5_dir)
    
    command = [
        sys.executable, "train.py",
        "--img", "640",
        "--batch", "16",
        "--epochs", "3",
        "--data", personal_yaml,
        "--weights", "yolov5s.pt",
        "--cache"
    ]
    
    try:
        # Ejecutamos y mostramos la salida en tiempo real
        subprocess.run(command, check=True)
        print("\n[FIN] El entrenamiento de prueba ha terminado con éxito.")
    except subprocess.CalledProcessError as e:
        print(f"\n[ERROR] El entrenamiento falló: {e}")
    except Exception as e:
        print(f"\n[ERROR] Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    # Asegurarse de que el dataset existe antes de entrenar
    if not os.path.exists("data"):
        print("ERROR: No se encuentra la carpeta 'data'. Ejecuta primero download_dataset.py")
    else:
        start_automation()
