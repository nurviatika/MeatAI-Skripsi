import numpy as np

def contrast_enhancement(img):
    img = img.astype('float32')
    C = 2.0
    F = (259 * (C + 255)) / (255 * (259 - C))
    img = F * (img - 128) + 128
    img = np.clip(img, 0, 255)
    return img

def preprocess_image(image):
    image = image.convert("RGB")
    image = image.resize((224, 224))
    img_array = np.array(image).astype("float32")
    img_array = contrast_enhancement(img_array)
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array