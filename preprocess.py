import tensorflow as tf

IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32

def load_datasets():
    train_dataset = tf.keras.preprocessing.image_dataset_from_directory(
        "dataset/train",
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE
    )

    test_dataset = tf.keras.preprocessing.image_dataset_from_directory(
        "dataset/test",
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE
    )

    return train_dataset, test_dataset