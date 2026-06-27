import numpy as np
import tensorflow as tf

MODEL_PATH = "ai_model/model.h5"

model = tf.keras.models.load_model(MODEL_PATH)

def preprocess_image(path):

    image = tf.keras.preprocessing.image.load_img(
        path,
        target_size=(224,224)
    )

    image = tf.keras.preprocessing.image.img_to_array(image)

    image = image / 255.0

    image = np.expand_dims(image, axis=0)

    return image


def predict_image(path):

    image = preprocess_image(path)

    prediction = model.predict(image)[0][0]

    if prediction > 0.5:
        disease = "Pneumonia"
        confidence = prediction * 100
    else:
        disease = "Normal"
        confidence = (1-prediction) * 100

    return {
        "disease": disease,
        "confidence": round(float(confidence), 2)
    }