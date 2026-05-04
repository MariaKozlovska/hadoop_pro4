from PIL import Image

img = Image.open("image.jpg")
img = img.resize((100, 100))

pixels = img.load()

with open("pixels.txt", "w") as f:
    for i in range(img.width):
        for j in range(img.height):
            r, g, b = pixels[i, j]
            f.write(f"{r},{g},{b}\n")

print("pixels.txt created")
