from PIL import Image, ImageDraw, ImageFont
import random

# Canvas setup
width, height = 800, 800
background_color = random.choice(["#222831", "#f4f4f9", "#1b262c", "#f0efeb"])
img = Image.new("RGB", (width, height), color=background_color)
draw = ImageDraw.Draw(img)

# Quotes list
quotes = [
    "Dream big. Start small.",
    "Create. Fail. Learn. Repeat.",
    "Stay curious, stay creative.",
    "The best ideas are messy.",
    "Progress over perfection.",
    "Code the art you imagine.",
]

# Tile positions
tiles = [(x, y) for x in range(0, width, 400) for y in range(0, height, 400)]

# Font setup
try:
    font = ImageFont.truetype("arial.ttf", 20)
except:
    font = ImageFont.load_default()

# Draw tiles
for (x, y) in tiles:
    tile_color = random.choice(["#ffd166", "#06d6a0", "#118ab2", "#ef476f", "#073b4c"])
    draw.rectangle([x + 10, y + 10, x + 390, y + 390], fill=tile_color, outline="white", width=3)
    quote = random.choice(quotes)
    w, h = draw.textsize(quote, font=font)
    draw.text((x + (400 - w) / 2, y + (400 - h) / 2), quote, fill="white", font=font)

# Save image
img.save("day8_quote_mosaic.png")
print("✅ Generated day8_quote_mosaic.png successfully!")
