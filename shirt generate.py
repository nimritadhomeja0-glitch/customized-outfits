from PIL import Image

shirt = Image.open("customshirt.png").convert("RGBA")
mask = Image.open("shirt_mask_fixed.png").convert("L")

# Apply the mask as alpha
shading = shirt.copy()
shading.putalpha(mask)

shading.save("shirt_shading.png")
print("✔ Fixed transparent shading created.")
