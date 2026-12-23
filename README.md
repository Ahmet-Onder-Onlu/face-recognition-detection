# People Counting and Face Recognition

A desktop application with two real-time computer vision tools: a people counter based on YOLOv8n and a face recogniser based on InsightFace. Both are started from a single Tkinter window. The interface is in Turkish.

## Features

- **People counter:** detects and counts people in the camera feed, with an adjustable confidence threshold
- **Face recogniser:** identifies registered people from face embeddings, with an adjustable matching threshold
- **Responsive interface:** camera and inference run in a separate thread, with a live FPS display
- **GPU support:** optional, through CUDA and ONNX Runtime

## Getting started

Requires Python 3 and a webcam.

```bash
python -m venv venv
source venv/bin/activate         # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main_app.py
```

YOLOv8n weights are downloaded automatically on first use.

To register faces, create one folder per person containing their photographs, select the parent folder in the application and refresh the embeddings:

```
data/
├── person-1/
│   └── photo.jpg
└── person-2/
    └── photo.jpg
```

## Project structure

```
main_app.py                launcher
person_counter.py          YOLOv8n people counter
face_recognition_app.py    InsightFace recognition
embeddings/                stored face embeddings
```

Face data is biometric personal data. Obtain consent before collecting or processing it.

## License

[GNU General Public License v2.0](LICENCE)
