from PIL import Image
import matplotlib.pyplot as plt

# Path to your image file
image_path = "kukatpally.jpg"  # Replace with your actual file name

# Open and plot
img = Image.open(image_path)

plt.figure(figsize=(10, 10))
plt.imshow(img)
plt.title("Satellite Image")
plt.axis('off')
plt.show()
