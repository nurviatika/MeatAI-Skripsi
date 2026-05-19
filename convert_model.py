from tensorflow.keras.models import load_model

model = load_model("model/model_terbaik.keras")
model.save("model/model_fix.h5")

print("Model berhasil dikonversi")