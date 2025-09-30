import tensorflow as tf
import numpy as np
from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
import io
import os

# --- Model Loading and Architecture ---
# Recreates the exact model architecture to ensure compatibility
def create_model_architecture():
    model = tf.keras.models.Sequential([
        tf.keras.layers.Conv2D(32, (3, 3), padding='same', activation='relu', input_shape=(128, 128, 3)),
        tf.keras.layers.Conv2D(32, (3, 3), activation='relu'),
        tf.keras.layers.MaxPooling2D(pool_size=(2, 2)),
        tf.keras.layers.Conv2D(64, (3, 3), padding='same', activation='relu'),
        tf.keras.layers.Conv2D(64, (3, 3), activation='relu'),
        tf.keras.layers.MaxPooling2D(pool_size=(2, 2)),
        tf.keras.layers.Conv2D(128, (3, 3), padding='same', activation='relu'),
        tf.keras.layers.Conv2D(128, (3, 3), activation='relu'),
        tf.keras.layers.MaxPooling2D(pool_size=(2, 2)),
        tf.keras.layers.Conv2D(256, (3, 3), padding='same', activation='relu'),
        tf.keras.layers.Conv2D(256, (3, 3), activation='relu'),
        tf.keras.layers.MaxPooling2D(pool_size=(2, 2)),
        tf.keras.layers.Conv2D(512, (3, 3), padding='same', activation='relu'),
        tf.keras.layers.Conv2D(512, (3, 3), activation='relu'),
        tf.keras.layers.MaxPooling2D(pool_size=(2, 2)),
        tf.keras.layers.Dropout(0.25),
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dense(1500, activation='relu'),
        tf.keras.layers.Dropout(0.4),
        tf.keras.layers.Dense(38, activation='softmax')
    ])
    return model

def load_model_with_weights():
    """Loads the model structure and weights."""
    model_path = os.path.join(os.path.dirname(__file__), 'trained_model.h5')
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"CRITICAL: Model file not found at {model_path}")
    
    model = create_model_architecture()
    model.load_weights(model_path)
    print("--- Plant Disease Model Loaded Successfully ---")
    return model

# --- Flask App Initialization ---
app = Flask(__name__)
CORS(app) # Allows your Next.js app to make requests to this server

model = load_model_with_weights()
CLASS_NAMES = ['Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy', 'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew', 'Cherry_(including_sour)___healthy', 'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot', 'Corn_(maize)___Common_rust_', 'Corn_(maize)___Northern_Leaf_Blight', 'Corn_(maize)___healthy', 'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 'Grape___healthy', 'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot', 'Peach___healthy', 'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy', 'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew', 'Strawberry___Leaf_scorch', 'Strawberry___healthy', 'Tomato___Bacterial_spot', 'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold', 'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite', 'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus', 'Tomato___healthy']

def process_image_and_predict(image_bytes, loaded_model):
    """Processes image bytes and returns the prediction details."""
    image = Image.open(io.BytesIO(image_bytes)).convert('RGB').resize((128, 128))
    input_arr = tf.keras.preprocessing.image.img_to_array(image)
    input_arr = np.array([input_arr]) # Convert to a batch of 1
    
    prediction = loaded_model.predict(input_arr)
    
    result_index = np.argmax(prediction)
    confidence = float(np.max(prediction)) * 100
    predicted_class = CLASS_NAMES[result_index]
    
    return predicted_class, confidence

@app.route("/api/diagnose", methods=["POST"])
def diagnose():
    if 'file' not in request.files:
        return jsonify({"error": "No file part in the request"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400

    try:
        image_bytes = file.read()
        predicted_class, confidence = process_image_and_predict(image_bytes, model)
        
        # This is where you can connect to a database or JSON file
        # to get more details based on the `predicted_class`.
        # For now, we return a structured placeholder response.
        response_data = {
            "condition": predicted_class.replace("___", " - ").replace("_", " "),
            "severity": "medium", # Placeholder
            "confidence": round(confidence, 2),
            "description": f"A detailed description for {predicted_class} would appear here.",
            "causes": ["Potential Cause 1", "Potential Cause 2"],
            "solutions": ["Recommended Solution 1", "Recommended Solution 2"],
            "prevention": ["Prevention Tip 1", "Prevention Tip 2"]
        }
        return jsonify(response_data)

    except Exception as e:
        print(f"Error during prediction: {e}")
        return jsonify({"error": "An error occurred during prediction."}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

