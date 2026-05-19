#!/usr/bin/env python3

import cv2
import argparse
import sys
from pathlib import Path
from ultralytics import YOLO


def load_classes(names_file):
    return [line.strip() for line in open(names_file)]


def get_class_name(classes, class_id):
    return classes[class_id] if class_id < len(classes) else "Unknown"


def filter_detections(results, classes, allowed_classes):
    for result in results:
        result.boxes = [b for b in result.boxes if get_class_name(classes, int(b.cls)) in allowed_classes]
    return [r for r in results if r.boxes]


def draw_boxes(frame, result, classes):
    for box in result.boxes:
        class_name = get_class_name(classes, int(box.cls))
        confidence = float(box.conf)
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(frame, f"{class_name}: {confidence:.2f}", (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)


def detect_image(model, image_path, classes, allowed_classes, conf=0.5, output_path=None):
    print(f"Loading image: {image_path}")
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load image {image_path}")
        return

    print(f"Running detection (filtering for: {', '.join(allowed_classes)})")
    results = filter_detections(model.predict(source=image_path, conf=conf, verbose=False), classes, allowed_classes)

    annotated = img.copy()
    print(f"\nDetected objects (filtered):")
    if results:
        for result in results:
            draw_boxes(annotated, result, classes)
            for box in result.boxes:
                class_name = get_class_name(classes, int(box.cls))
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                print(f"  - {class_name}: {float(box.conf):.2f} at [{x1}, {y1}, {x2}, {y2}]")
    else:
        print("  (No matching objects found)")

    if output_path:
        cv2.imwrite(output_path, annotated)
        print(f"\nOutput saved to: {output_path}")

    cv2.imshow('YOLOv8 Filtered Detection', annotated)
    print("\nPress any key to close...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def detect_video(model, video_source, classes, allowed_classes, conf=0.5):
    print(f"Opening video source: {video_source}")
    cap = cv2.VideoCapture(video_source)
    if not cap.isOpened():
        print(f"Error: Could not open video source {video_source}")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    print(f"Video properties - FPS: {fps}, Resolution: {w}x{h}")
    print(f"Filtering for: {', '.join(allowed_classes)}")
    print("Press 'q' to quit, 's' to save frame")

    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame_count += 1

        results = filter_detections(model.predict(source=frame, conf=conf, verbose=False), classes, allowed_classes)
        annotated = frame.copy()
        for result in results:
            draw_boxes(annotated, result, classes)

        cv2.putText(annotated, f"Frame: {frame_count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        filter_text = f"Filter: {', '.join(allowed_classes[:3])}"
        if len(allowed_classes) > 3:
            filter_text += f" +{len(allowed_classes) - 3}"
        cv2.putText(annotated, filter_text, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)

        cv2.imshow('YOLOv8 Filtered Detection - Video', annotated)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s'):
            output_file = f"frame_{frame_count:04d}.jpg"
            cv2.imwrite(output_file, annotated)
            print(f"Frame saved: {output_file}")

    cap.release()
    cv2.destroyAllWindows()
    print(f"\nProcessed {frame_count} frames")


def main():
    parser = argparse.ArgumentParser(description='YOLOv8 Filtered Object Detection Demo')
    parser.add_argument('--image', type=str)
    parser.add_argument('--video', type=str)
    parser.add_argument('--classes', nargs='+')
    parser.add_argument('--list-classes', action='store_true')
    parser.add_argument('--model', type=str, default='yolov8n.pt')
    parser.add_argument('--names', type=str, default='coco (1).names')
    parser.add_argument('--conf', type=float, default=0.5)
    parser.add_argument('--output', type=str)
    args = parser.parse_args()

    if not Path(args.names).exists():
        print(f"Error: Names file not found: {args.names}")
        sys.exit(1)

    classes = load_classes(args.names)
    print(f"Loaded {len(classes)} available classes")

    if args.list_classes:
        print("\nAvailable COCO classes:")
        for i, name in enumerate(classes, 1):
            print(f"  {i:2d}. {name}")
        sys.exit(0)

    if not args.classes:
        print("\nError: Please specify classes to detect using --classes")
        print(f"Example: python {sys.argv[0]} --image photo.jpg --classes person dog cat")
        print(f"Run with --list-classes to see all available classes")
        sys.exit(1)

    invalid = [c for c in args.classes if c not in classes]
    if invalid:
        print(f"Error: Invalid classes: {', '.join(invalid)}")
        print(f"Run with --list-classes to see available classes")
        sys.exit(1)

    print(f"Filtering for: {', '.join(args.classes)}")

    if not Path(args.model).exists():
        print(f"Error: Model file not found: {args.model}")
        sys.exit(1)

    print(f"\nLoading model: {args.model}")
    model = YOLO(args.model)

    if args.image:
        if not Path(args.image).exists():
            print(f"Error: Image file not found: {args.image}")
            sys.exit(1)
        detect_image(model, args.image, classes, args.classes, args.conf, args.output)
    elif args.video:
        try:
            video_source = int(args.video)
        except ValueError:
            video_source = args.video
        detect_video(model, video_source, classes, args.classes, args.conf)
    else:
        parser.print_help()
        print("\nError: Please specify either --image or --video")
        sys.exit(1)


if __name__ == '__main__':
    main()
