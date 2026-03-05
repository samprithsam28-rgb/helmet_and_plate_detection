import cv2
import numpy as np
import os
import imutils
import argparse
import sys
from pathlib import Path

os.environ['TF_FORCE_GPU_ALLOW_GROWTH'] = 'true'


def parse_args():
    p = argparse.ArgumentParser(description='Helmet and Number Plate Detection (YOLOv3 + Keras)')
    p.add_argument('--video', default='video.mp4', help="Video file path or '0' for webcam (default: video.mp4)")
    p.add_argument('--weights', default='yolov3-custom_7000.weights', help='YOLO weights file')
    p.add_argument('--cfg', default='yolov3-custom.cfg', help='YOLO config file')
    p.add_argument('--model', default='helmet-nonhelmet_cnn.h5', help='Keras helmet classifier model')
    p.add_argument('--output', default='output.avi', help='Output video filename')
    p.add_argument('--use-cuda', action='store_true', help='Enable CUDA backend for OpenCV DNN (if available)')
    p.add_argument('--demo', action='store_true', help='Run demo mode without loading weights or model')
    return p.parse_args()


def helmet_or_nohelmet(helmet_roi, model):
    try:
        helmet_roi = cv2.resize(helmet_roi, (224, 224))
        helmet_roi = np.array(helmet_roi, dtype='float32')
        helmet_roi = helmet_roi.reshape(1, 224, 224, 3)
        helmet_roi = helmet_roi / 255.0
        return int(model.predict(helmet_roi)[0][0])
    except Exception:
        return 0


def main():
    args = parse_args()

    # Resolve paths (also try paths relative to this script)
    base_dir = Path(__file__).parent
    cfg_path = Path(args.cfg)
    weights_path = Path(args.weights)
    model_path = Path(args.model)

    def _resolve(p):
        p = Path(p)
        if p.exists():
            return p
        alt = base_dir / p
        if alt.exists():
            return alt
        return p

    cfg_path = _resolve(cfg_path)
    weights_path = _resolve(weights_path)
    model_path = _resolve(model_path)

    # Demo mode: skip model/weights loading
    if args.demo:
        print('Demo mode enabled: skipping model and weights loading.')
        net = None
        model = None
        layer_names = []
        output_layers = []
    else:
        # Basic checks
        if not cfg_path.exists():
            print(f"ERROR: config file not found: {cfg_path}")
            sys.exit(1)
        if not weights_path.exists():
            print(f"ERROR: weights file not found: {weights_path}")
            sys.exit(1)
        if not model_path.exists():
            print(f"ERROR: classifier model not found: {model_path}")
            sys.exit(1)

        # Load YOLO network
        print('Loading YOLO network...')
        net = cv2.dnn.readNet(str(weights_path), str(cfg_path))

        if args.use_cuda:
            try:
                net.setPreferableBackend(cv2.dnn.DNN_BACKEND_CUDA)
                net.setPreferableTarget(cv2.dnn.DNN_TARGET_CUDA)
                print('Using CUDA backend for OpenCV DNN')
            except Exception as e:
                print('Warning: Could not set CUDA backend, falling back to default:', e)

        # Load classifier model
        try:
            print('Loading helmet classifier model...')
            from tensorflow.keras.models import load_model
            model = load_model(str(model_path))
        except ImportError:
            print("ERROR: TensorFlow/Keras is not installed. Install with 'pip install tensorflow' and re-run.")
            sys.exit(1)
        except Exception as e:
            print('ERROR: Could not load classifier model:', e)
            sys.exit(1)

        print('Models loaded successfully.')

        layer_names = net.getLayerNames()
        output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()]

    # Video capture
    video_arg = args.video
    if video_arg == '0':
        cap = cv2.VideoCapture(0)
    else:
        cap = cv2.VideoCapture(video_arg)

    if not cap.isOpened():
        # Try webcam fallback
        print(f"Warning: could not open video '{video_arg}'. Trying webcam...")
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print('ERROR: Could not open video source.')
            sys.exit(1)

    ret, img = cap.read()
    if not ret or img is None:
        print('ERROR: Could not read frames from video source.')
        sys.exit(1)

    img = imutils.resize(img, height=500)
    height, width = img.shape[:2]

    fourcc = cv2.VideoWriter_fourcc(*"XVID")
    writer = cv2.VideoWriter(args.output, fourcc, 5, (width, height))

    COLORS = [(0, 255, 0), (0, 0, 255)]

    print('Starting detection loop. Press ESC to exit.')

    try:
        while True:
            ret, img = cap.read()
            if not ret or img is None:
                break

            img = imutils.resize(img, height=500)
            height, width = img.shape[:2]

            if args.demo:
                cv2.putText(img, 'DEMO MODE', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                writer.write(img)
                cv2.imshow("Image", img)
                if cv2.waitKey(1) == 27:
                    break
                continue

            blob = cv2.dnn.blobFromImage(img, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
            net.setInput(blob)
            outs = net.forward(output_layers)

            confidences = []
            boxes = []
            classIds = []

            for out in outs:
                for detection in out:
                    scores = detection[5:]
                    class_id = int(np.argmax(scores))
                    confidence = scores[class_id]
                    if confidence > 0.3:
                        center_x = int(detection[0] * width)
                        center_y = int(detection[1] * height)

                        w = int(detection[2] * width)
                        h = int(detection[3] * height)
                        x = int(center_x - w / 2)
                        y = int(center_y - h / 2)

                        boxes.append([x, y, w, h])
                        confidences.append(float(confidence))
                        classIds.append(class_id)

            indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)

            for i in range(len(boxes)):
                if i in indexes:
                    x, y, w, h = boxes[i]
                    color = [int(c) for c in COLORS[classIds[i]]]
                    # green --> bike
                    # red --> number plate
                    if classIds[i] == 0:  # bike
                        helmet_roi = img[max(0, y):max(0, y) + max(0, h) // 4, max(0, x):max(0, x) + max(0, w)]
                    else:  # number plate
                        x_h = x - 60
                        y_h = y - 350
                        w_h = w + 100
                        h_h = h + 100
                        cv2.rectangle(img, (x, y), (x + w, y + h), color, 7)
                        if y_h > 0 and x_h > 0 and y_h + h_h <= img.shape[0] and x_h + w_h <= img.shape[1]:
                            h_r = img[y_h:y_h + h_h, x_h:x_h + w_h]
                            c = helmet_or_nohelmet(h_r, model)
                            cv2.putText(img, ['helmet', 'no-helmet'][c], (x, y - 100), cv2.FONT_HERSHEY_SIMPLEX, 2,
                                        (0, 255, 0), 2)
                            cv2.rectangle(img, (x_h, y_h), (x_h + w_h, y_h + h_h), (255, 0, 0), 10)

            writer.write(img)
            cv2.imshow("Image", img)

            if cv2.waitKey(1) == 27:
                break

    except KeyboardInterrupt:
        print('Interrupted by user.')

    writer.release()
    cap.release()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    main()
