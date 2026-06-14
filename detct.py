import cv2
import serial
import time
import os
import face_recognition
from ultralytics import YOLO
SERIAL_PORT = "/dev/ttyUSB0"  
BAUD_RATE = 115200
ser = serial.Serial(SERIAL_PORT, BAUD_RATE)
time.sleep(2)
model = YOLO("yolov8n.pt")
known_encodings = []
known_names = []

for person in os.listdir("authorized_faces"):
    folder = os.path.join("authorized_faces", person)
    for image_name in os.listdir(folder):
        image_path = os.path.join(folder, image_name)
        image = face_recognition.load_image_file(image_path)
        encoding = face_recognition.face_encodings(image)
        if encoding:
            known_encodings.append(encoding[0])
            known_names.append(person)

print(f"Loaded {len(known_encodings)} authorized face(s)")
STREAM_URL = ""
cap = cv2.VideoCapture(STREAM_URL)

person_detected_previous = False

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to receive frame")
        break

    results = model(frame, verbose=False)

    person_detected = False
        for result in results:
        for box in result.boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            class_name = model.names[cls_id]
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            label = f"{class_name} {conf:.2f}"
            cv2.putText(frame, label, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

            if class_name == "person":
                person_detected = True

      if person_detected:
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        face_locations = face_recognition.face_locations(rgb_frame)
        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        for face_encoding, face_location in zip(face_encodings, face_locations):
            matches = face_recognition.compare_faces(
                known_encodings, face_encoding, tolerance=0.5
            )

            top, right, bottom, left = face_location
            name = "UNKNOWN"
            box_color = (0, 0, 255)  # Red for unknown

            if True in matches:
                index = matches.index(True)
                name = known_names[index]
                box_color = (255, 0, 0)  # Blue for authorized
                ser.write(b'AUTHORIZED\n')
                print(f"AUTHORIZED: {name} -> SENT TO eSP32")
            else:
                ser.write(b'UNAUTHORIZED\n')
                print("UNAUTHORIZED FACE -> SENT TO eSP32")

            # Draw face box and name
            cv2.rectangle(frame, (left, top), (right, bottom), box_color, 2)
            cv2.putText(frame, name, (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, box_color, 2)

    person_detected_previous = person_detected

    cv2.imshow("Security System", frame)
    if cv2.waitKey(1) == 27:  
        break

cap.release()
cv2.destroyAllWindows()
ser.close()
