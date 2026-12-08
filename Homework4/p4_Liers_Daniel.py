"Daniel Liers"
"Z23716566"
# Problem 4: Miniature Effect

import numpy as np
from image_blur import image_load, image_save, img_blur
# Part A: Apply the miniature effect
def img_miniature(img, levels=(25, 11, 1, 11, 25)):
    
    h, w, channels = img.shape

    # Create a new image with the same shape
    result = np.zeros(img.shape, dtype=np.uint8)
    result[:, :, :] = img

    num_slices = len(levels)

    # Divide the image into horizontal slices
    for i in range(num_slices):
        start = i * h // num_slices
        end = (i + 1) * h // num_slices

        size = levels[i]

        # Apply blurring to the selected slice
        if size > 1:
            weights = np.ones((size, size))
            blurred = img_blur(img, weights)

            result[start:end, :, :] = blurred[start:end, :, :]

    return result

# Part B: Load, modify, and save the image
def main():

    filename = "florida-keys-800-480.jpg"

    # Load the original photograph
    img = image_load(filename)

    # Apply the miniature effect
    miniature = img_miniature(img)

    # Save the resulting photograph
    image_save("florida-keys-miniature.png", miniature)

    print("Miniature effect applied successfully.")
    print("Image saved as florida-keys-miniature.png")
    print("Daniel Liers Z23716566")
if __name__ == "__main__":
    main()

