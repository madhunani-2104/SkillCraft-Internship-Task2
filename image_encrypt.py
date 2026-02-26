from PIL import Image

def encrypt_image(image_path):
    img = Image.open(image_path)
    pixels = img.load()

    width, height = img.size

    for i in range(width):
        for j in range(height):
            r, g, b = pixels[i, j]
            pixels[i, j] = (255 - r, 255 - g, 255 - b)

    img.save("encrypted_image.png")
    print("Encryption completed! Image saved as encrypted_image.png")

encrypt_image("input.jpg")
