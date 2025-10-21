import cv2
from ultralytics import YOLO

# Use the full path to your trained model
model = YOLO(r"C:/Users/HP/Downloads/dataset/runs/obb/train2/weights/best.pt")
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    # Predict on current frame
    results = model.predict(frame, conf=0.1)
    for r in results:
        obbs = getattr(r, 'obbs', [])
        print("OBBs detected:", obbs)
        # Print detected class names, if any (helpful for debugging)
        class_names = [model.names[int(obb.cls)] for obb in obbs] if obbs else []
        print("Detected classes in frame:", class_names)
        # Draw OBBs and labels using Ultralytics' built-in method
        annotated_frame = r.plot()
        cv2.imshow("YOLOv8 OBB Camera", annotated_frame)
    if cv2.waitKey(1) & 0xFF == 27:  # Esc key to exit
        break
cap.release()
cv2.destroyAllWindows()
()