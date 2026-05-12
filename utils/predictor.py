from utils.load_model import get_model
from utils.preprocess import preprocess_image
import numpy as np

classes = ["Daging Babi", "Daging Sapi"]

def predict_image(image):
   model = get_model()
   processed = preprocess_image(image)
   prediction = model.predict(processed)[0]
   index = np.argmax(prediction)
   confidence = prediction[index] * 100
   
   return classes[index], confidence