
import json
import os
from pathlib import Path
from huggingface_hub import InferenceClient

# Lire la fiche du personnage
with open("character.json", "r", encoding="utf-8") as file:
    character = json.load(file)

# Construire la description de l'image
prompt = (
    character["description"]
    + ". "
    + character["style"]
    + ". Full body character reference, "
      "neutral standing pose, plain white background, "
      "consistent proportions, clean 2D artwork."
)

# Connexion à Hugging Face
client = InferenceClient(
    api_key=os.environ["HF_TOKEN"]
)

print("Generating character:", character["name"])

# Générer l'image
image = client.text_to_image(
    prompt,
    model="black-forest-labs/FLUX.1-dev"
)

# Enregistrer le résultat
output = Path(character["output"])
output.parent.mkdir(parents=True, exist_ok=True)
image.save(output)

print("Image saved:", output)
