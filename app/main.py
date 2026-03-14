from fastapi import FastAPI
import cv2

app = FastAPI()

# Initialize webcam
camera = cv2.VideoCapture(0)

@app.get("/")
def home():
    return {"message": "AI Surveillance System Running"}

@app.get("/camera/test")
def test_camera():
    ret, frame = camera.read()

    if not ret:
        return {"status": "error", "message": "Camera not accessible"}

    height, width, channels = frame.shape

    return {
        "status": "success",
        "frame_width": width,
        "frame_height": height,
        "channels": channels
    }

@app.get("/camera/snapshot")
def take_snapshot():
    ret, frame = camera.read()

    if not ret:
        return {"status": "error", "message": "Failed to capture image"}

    filename = "snapshot.jpg"
    cv2.imwrite(filename, frame)

    return {
        "status": "success",
        "saved_as": filename
    }