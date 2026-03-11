
import csv
import os
from PIL import Image, ImageDraw, ImageFont

CARD_W = 825
CARD_H = 1125

template_path = "card_template_825x1125.png"
art_folder = "artwork_folder"
csv_file = "cards_160_template.csv"
output_folder = "generated_cards"

os.makedirs(output_folder, exist_ok=True)

try:
    title_font = ImageFont.truetype("DejaVuSans-Bold.ttf", 60)
    text_font = ImageFont.truetype("DejaVuSans.ttf", 36)
except:
    title_font = None
    text_font = None

with open(csv_file) as f:
    reader = csv.DictReader(f)
    for row in reader:
        img = Image.open(template_path).convert("RGB")
        draw = ImageDraw.Draw(img)

        name = row["name"]
        rarity = row["rarity"]
        number = row["number"]
        catch = row["catch_roll"]
        success = row["success"]
        fail = row["fail"]
        art_file = row["art_file"]

        # Title
        draw.text((60,40), name, fill=(255,255,255), font=title_font)

        # Artwork
        art_path = os.path.join(art_folder, art_file)
        if os.path.exists(art_path):
            art = Image.open(art_path).resize((700,500))
            img.paste(art, (60,120))

        # Rules
        draw.text((60,650), f"Catch Roll: {catch}", fill=(255,255,255), font=text_font)
        draw.text((60,720), f"Success: {success}", fill=(255,255,255), font=text_font)
        draw.text((60,790), f"Fail: {fail}", fill=(255,255,255), font=text_font)

        # Bottom
        draw.text((60,1000), rarity.upper(), fill=(200,200,200), font=text_font)
        draw.text((620,1000), f"{number}/160", fill=(255,255,255), font=text_font)

        out = os.path.join(output_folder, f"{number}.png")
        img.save(out)

print("All cards generated in generated_cards folder.")
