# Sign Language Detection - GUI (Image + Real-time)

This project is a scaffold for building a sign language detection tool that supports:
- Image upload + prediction
- Real-time webcam prediction
- Sample collection from webcam to build a custom dataset of gestures/words you choose
- Simple K-Nearest Neighbors (KNN) classifier training from your collected samples
- Operational time restriction (default: **18:00 - 22:00 Asia/Kolkata**). The GUI will disable webcam/train/collect outside this window.

## Quick start

1. Create and activate a virtual environment
```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Run the app
```bash
python main.py
```

## Workflow overview

1. **Collect samples**: Click *Collect Sample*, enter a label (e.g., Hello, Yes, No), and choose how many frames to capture. Make sure your hand is visible and consistent across samples. Samples are saved in the `samples/` directory as CSV files per label.

2. **Train**: After collecting samples for the labels you want, click *Train Model*. This trains a simple KNN classifier and saves it to `knn_model.pkl`.

3. **Load Model / Run Webcam**: Use *Load Model* to load an existing trained model (or it will be loaded after training). Then click *Start Webcam* to run real-time detection. Detection is only enabled between 18:00 and 22:00 Asia/Kolkata by default.

4. **Image Upload**: Upload a static image and the app will attempt to detect a hand and (if model loaded) predict the label.

## Notes and tips

- This scaffold uses MediaPipe Hands for robust landmark detection. It converts the 21 hand landmarks into a normalized 63-dimensional vector for classification.
- The KNN model included is simple and intended for quick prototypes. For production-quality sign language recognition consider:
  - Collecting much more diverse data (different backgrounds, lighting, users)
  - Using temporal models (LSTM/Transformer) for dynamic signs
  - Using deep CNNs on cropped image patches or 3D spatio-temporal models for video gestures
- You can change the operational time window by editing `OP_START` and `OP_END` in `main.py`.

## Extending the project

- Add data augmentation to `utils.py` and a richer training pipeline.
- Add per-user model saving or cross-user generalization.
- Add export to CSV of predictions and timestamps.
- Integrate better UI elements (dropdown of labels, progress bars).
