from fastapi import FastAPI, UploadFile, File
from fastapi.templating import Jinja2Templates
from starlette.requests import Request
import torch
from torchvision import transforms
from PIL import Image
import io

from model import SimpleCNN

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# load model
model = SimpleCNN()
model.load_state_dict(torch.load("model/simplecnn_kustom.pth", map_location="cpu"))
model.eval()

# label (sesuaikan urutan folder kamu)
classes = ["botol", "gelas", "piring"]

transform = transforms.Compose([
    transforms.Resize((128, 128)),
    transforms.ToTensor()
])

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={}
)

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    image = transform(image).unsqueeze(0)

    with torch.no_grad():
        outputs = model(image)
        _, predicted = torch.max(outputs, 1)

    return {"prediction": classes[predicted.item()]}