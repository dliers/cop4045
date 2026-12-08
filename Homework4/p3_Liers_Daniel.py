"Daniel Liers"
"Z23716566"
# Problem 3: Fade to Black and White
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Load the image file into a NumPy array
def image_load(filename):
    return plt.imread(filename)

# Part A: Convert the color image to black and white
def convert_bw(img):
    

    # Calculate the average of the RGB values
    gray = np.uint8(np.mean(img, axis=2))

    # Create an empty image with the same shape and data type
    bw_img = np.zeros(img.shape, dtype=np.uint8)

    # Use broadcasting to assign the grayscale values
    bw_img[:, :, :] = gray[:, :, np.newaxis]

    return bw_img

# Part B: Generate the transition images
def image_gen(filename, steps=30):
    

    # Load the original color image
    img1 = image_load(filename)

    # Create the black and white version
    img2 = convert_bw(img1)

    # Transition from color to black and white and back
    svalues = np.hstack([
        np.linspace(0.0, 1.0, steps),
        np.linspace(1.0, 0.0, steps)
    ])

    # Create the intermediate images
    images = [
        np.uint8(img1 * (1.0 - s) + img2 * s)
        for s in svalues
    ]

    # Continuously yield the transition images
    while True:
        for img in images:
            yield img

# Part C: Set up and display the animation

filename = "florida-keys-800-480.jpg"

fig = plt.figure()

im = plt.imshow(
    image_load(filename),
    interpolation='none',
    animated=True
)

imggen = image_gen(filename, steps=30)

# Update the animation frame
def updatefig(*args):
    global imggen

    img_array = next(imggen)
    im.set_array(img_array)

    return (im,)

# Create and display the animation
ani = animation.FuncAnimation(
    fig,
    updatefig,
    interval=60,
    blit=False
)
plt.title("Color to Black and White")
plt.show()
print("Daniel Liers Z23716566")