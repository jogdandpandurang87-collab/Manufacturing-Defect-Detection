import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image

model = tf.keras.models.load_model(
    "models/defect_model.keras"
)


def predict_image(uploaded_file):

    img = image.load_img(
        uploaded_file,
        target_size=(224, 224)
    )

    img = image.img_to_array(img)

    img = img / 255.0

    img = np.expand_dims(img, axis=0)

    prediction = model.predict(img)

    if prediction[0][0] > 0.5:
        return "Non-Defective"

    return "Defective"