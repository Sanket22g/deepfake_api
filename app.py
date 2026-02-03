from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import torch
from torchvision import transforms
from PIL import Image
import io
import os

from model import MyModel

app = FastAPI(title="PyTorch FastAPI Inference")

# Add CORS middleware for cross-origin requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Load model - use environment variable or default path
model_path = os.getenv("MODEL_PATH", "full_checkpoint.pth")
model = MyModel(num_classes=2)
checkpoint = torch.load(model_path, map_location=device)
# Load with strict=False to allow partial loading and see what's missing
model.load_state_dict(checkpoint['model_state_dict'], strict=False)
model.to(device)
model.eval()

print(f"Model loaded on device: {device}")

# Image preprocessing (SAME AS TRAINING)
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

@app.get("/")
def home():
    return {"status": "API is running"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    img = transform(image).unsqueeze(0).to(device)

    with torch.no_grad():
        outputs = model(img)
        probabilities = torch.softmax(outputs, dim=1)
        confidence, predicted = torch.max(probabilities, 1)

    return {
        "prediction": int(predicted.item()),
        "confidence": float(confidence.item()),
        "probabilities": {
            "class_0": float(probabilities[0][0].item()),
            "class_1": float(probabilities[0][1].item())
        }
    }
