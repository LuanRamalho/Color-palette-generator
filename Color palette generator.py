from PIL import Image, ImageDraw

img = Image.new("RGB", (1200, 120), "white")
draw = ImageDraw.Draw(img)

colors = [
    "#FF5733", "#FF8D1A", "#FFC300", "#EDF25E", "#A0E733", "#33D45C",
    "#16A085", "#1ABC9C", "#3498DB", "#2980B9", "#2471A3", "#1F3A60",
    "#1F1F60", "#4A235A", "#6C3483", "#8E44AD", "#9B59B6", "#D7BDE2",
    "#F1948A", "#E74C3C", "#C0392B", "#900C3F", "#581845", "#2C3E50"
]

for i, c in enumerate(colors):
    draw.rectangle((i * 50, 0, i * 50 + 50, 120), fill=c)

img.save("palette.png")
img.show()