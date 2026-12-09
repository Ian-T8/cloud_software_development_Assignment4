import tensorflow as tflow
from tensorflow import keras
from tensorflow.keras.models import load_model
from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import cv2

app = Flask(__name__)
CORS(app, resources={
    r"/processImage": {
        "origins": ["http://127.0.0.1:5500/",
                    "http://localhost:5500/"
        ]
    }
})

model_directory = "D:\\College Work\\Fall 2026\\Cloud Software\\Assignments\\Assignment4.keras"
model = load_model(model_directory)

img_height = 256
img_width = 256

@app.route('/processImage', methods=['POST'])
def process_image():

    if 'image' not in request.files:
        return jsonify({
            'error': "Did not receive an image"
        }), 400
    
    #Receives user file
    file = request.files['image'].read()

    #Converts bytes to NumPy array
    npImg = np.frombuffer(file, np.uint8)

    #Convert image to OpenCV format
    image = cv2.imdecode(npImg, cv2.IMREAD_COLOR)

    if image is None:
        return jsonify({
            'error': "Invalid image"
        }), 400

    #Convert from BGR to RGB
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    #Resize image
    image = cv2.resize(image,(img_width, img_height))

    image = image.astype(np.float32)/255.0
    image = np.expand_dims(image, axis=0)

    #Prediction based on the image
    prediction = model.predict(image)
    predictionVals = float(prediction[0][0])

    if predictionVals >= 0.477:
        predicted_animal = 1
    else:
        predicted_animal = 0
        
    return jsonify({
        'status': "success",
        'prediction': predictionVals,
        'classification': predicted_animal 
    }) 

if __name__ == '__main__':
    app.run(debug=True)