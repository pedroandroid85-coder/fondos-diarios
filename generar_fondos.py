import os
import json
import random
import urllib.parse
import urllib.request
from datetime import datetime

# Crea la carpeta 'wallpapers' si no existe
os.makedirs("wallpapers", exist_ok=True)

# Banco de estilos e ideas variadas para que nunca se repitan
estilos = [
    "minimalist geometric abstract shapes, matte texture, warm earth tones, ultra clean, 8k",
    "AMOLED pure black background, glowing neon cyan and magenta liquid glass waves, sleek 3D render",
    "serene misty pine forest at sunrise, golden hour volumetric light, photorealistic, National Geographic style",
    "cyberpunk futuristic Tokyo alleyway at night, rainy reflections, moody blue and pink lights, cinematic",
    "pastel gradient dunes, smooth silk waves, soft studio lighting, aesthetic minimalist wallpaper",
    "deep space nebula with glowing stardust and distant planet silhouette, ultra detailed, 8k",
    "Japanese zen garden with cherry blossoms and koi pond, soft morning light, peaceful illustration",
    "futuristic white and gold architectural curves, sunlight shadows, luxury minimalist design",
    "retro 80s synthwave sunset over digital grid mountains, purple and orange sky, crisp lines",
    "macro photography of bioluminescent jellyfish in deep dark ocean, ethereal glow, sharp focus"
]

# Carga el historial actual o crea uno nuevo
json_path = "lista.json"
if os.path.exists(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        lista_fondos = json.load(f)
else:
    lista_fondos = []

fecha_hoy = datetime.now().strftime("%Y-%m-%d")
seleccionados = random.sample(estilos, 5)

# Cambia 'TU_USUARIO' por tu nombre de usuario real de GitHub más adelante si quieres,
# aunque la app también puede construir la URL automáticamente.
USUARIO_GITHUB = os.environ.get("GITHUB_REPOSITORY_OWNER", "TU_USUARIO")
REPO_NOMBRE = "fondos-diarios"

nuevos = []

for i, prompt in enumerate(seleccionados, start=1):
    seed = random.randint(10000, 999999)
    nombre_archivo = f"wallpapers/{fecha_hoy}_fondo_{i}_{seed}.jpg"
    
    # Construye la petición en resolución QHD+ vertical (1440x3120)
    prompt_codificado = urllib.parse.quote(prompt)
    url_generador = f"https://image.pollinations.ai/prompt/{prompt_codificado}?width=1440&height=3120&seed={seed}&nologo=true&model=flux"
    
    print(f"Generando fondo {i}/5...")
    req = urllib.request.Request(url_generador, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=120) as response, open(nombre_archivo, 'wb') as out_file:
        out_file.write(response.read())
    
    url_publica = f"https://raw.githubusercontent.com/{USUARIO_GITHUB}/{REPO_NOMBRE}/main/{nombre_archivo}"
    
    nuevos.append({
        "id": f"{fecha_hoy}_{i}_{seed}",
        "fecha": fecha_hoy,
        "titulo": prompt.split(",")[0].capitalize(),
        "url": url_publica
    })

# Pone los 5 nuevos hasta arriba de la lista
lista_fondos = nuevos + lista_fondos

# Guarda un máximo de 150 fondos recientes en el JSON para que la app siempre cargue rápido
lista_fondos = lista_fondos[:150]

with open(json_path, "w", encoding="utf-8") as f:
    json.dump(lista_fondos, f, indent=2, ensure_ascii=False)

print("¡5 fondos generados y guardados con éxito!")
