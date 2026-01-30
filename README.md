# Tomato Disease Prediction - Flask Deployment

This Flask application deploys the MobileNetV2 model for tomato leaf disease classification.

## Features

- ✅ Web interface for image upload
- ✅ Real-time disease prediction
- ✅ Top 3 predictions with confidence scores
- ✅ Supports PNG, JPG, JPEG formats
- ✅ Drag and drop functionality

## Disease Classes

The model can detect 11 different tomato conditions:
1. Tomato Bacterial Spot
2. Tomato Early Blight
3. Tomato Healthy
4. Tomato Late Blight
5. Tomato Leaf Mold
6. Tomato Mosaic Virus
7. Tomato Septoria Leaf Spot
8. Tomato Spider Mites (Two-Spotted)
9. Tomato Target Spot
10. Tomato Wilt Fusarium
11. Tomato Yellow Leaf Curl

## Prerequisites

- Python 3.8 or higher
- The trained model file: `mobilenetv2_tomato.keras`

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure the model file `mobilenetv2_tomato.keras` is in the project directory

## Running the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Usage

1. Open your browser and navigate to `http://localhost:5000`
2. Upload an image of a tomato leaf (click or drag & drop)
3. Click "Predict Disease"
4. View the prediction results with confidence scores

## API Endpoints

### POST /predict
Upload an image for prediction

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: file (image file)

**Response:**
```json
{
  "success": true,
  "prediction": "Tomato_Early_Blight",
  "confidence": 0.95,
  "top_3": [
    {"class": "Tomato_Early_Blight", "confidence": 0.95},
    {"class": "Tomato_Late_Blight", "confidence": 0.03},
    {"class": "Tomato_Leaf_Mold", "confidence": 0.01}
  ]
}
```

### GET /health
Health check endpoint

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

## Model Information

- **Architecture:** MobileNetV2 (pre-trained on ImageNet)
- **Input Size:** 224x224 pixels
- **Preprocessing:** Images are resized to 224x224 and rescaled to [0, 1]
- **Output:** 11 classes (categorical)

## File Structure

```
web prediksi/
├── app.py                      # Flask application
├── mobilenetv2_tomato.keras    # Trained model
├── requirements.txt            # Python dependencies
├── templates/
│   └── index.html             # Web interface
└── uploads/                   # Temporary upload folder (auto-created)
```

## Notes

- Maximum file upload size: 16MB
- Uploaded images are automatically deleted after prediction
- The model expects the same preprocessing as during training (224x224, rescale 1./255)
