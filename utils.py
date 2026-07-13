import matplotlib.pyplot as plt


def show_prediction(image_path, prediction):

    image = plt.imread(image_path)

    plt.imshow(image)

    plt.title(prediction)

    plt.axis("off")

    plt.show()