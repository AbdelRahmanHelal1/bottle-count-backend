from ultralytics import YOLO
import cv2
import cvzone

# Initialize counter
counter = 0
counted_ids = set()
x_line=150

# Initialize YOLO model
model = YOLO("yolov8n.pt")

# Open video file
cap = cv2.VideoCapture(r"storage/videos/Milk2.mp4")

# Main loop
while cap.isOpened():

    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (800, 500))

    # Draw line and counter
    cv2.line(frame, (150, 130), (150, 250), (255, 0, 0), 3)
    cv2.putText(
        frame, f"{counter}", (30, 40),
        cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2
    )

    result = model.track(
        frame,
        persist=True,
        classes=[39],
        verbose=False
    )

    for i in result:
        boxes = i.boxes

        for box in boxes:

            x, y, w, z = box.xyxy[0]
            x, y, w, z = int(x), int(y), int(w), int(z)

            w = w - x
            h = z - y

            # Centroid
            cx = x + w // 2
            cy = y + h // 2

            # Tracking ID
            if box.id is not None:

                track_id = int(box.id[0])

                cvzone.cornerRect(frame, (x, y, w, h))
                cv2.circle(frame, (cx, cy), 5, (0, 0, 255), -1)

                # Traditional line crossing counter
                if cx < x_line and track_id not in counted_ids:
                    counter += 1
                    counted_ids.add(track_id)

    cv2.imshow("frame", frame)

    if cv2.waitKey(1) == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()