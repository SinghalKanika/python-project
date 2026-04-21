import cv2
from deepface import DeepFace
import logging
import time

# 🔕 Disable DeepFace logs
logging.disable(logging.CRITICAL)

# 🧠 Analyze frame
def analyze_frame(frame):
    try:
        result = DeepFace.analyze(
            frame,
            actions=['age', 'gender', 'race'],
            enforce_detection=False
        )

        age = result[0]['age']
        gender = result[0]['dominant_gender']
        race = result[0]['dominant_race']

        return age, gender, race

    except:
        return None, None, None


# 🎨 Draw UI
def draw_ui(frame, age, gender, race):
    if age is not None:
        text = f"Age: {age} | Gender: {gender} | Race: {race}"

        # background box
        cv2.rectangle(frame, (10, 10), (500, 60), (0, 0, 0), -1)

        # text
        cv2.putText(
            frame,
            text,
            (20, 45),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )


# 📸 Webcam mode
def run_webcam():
    cap = cv2.VideoCapture(0)

    print("Press 'q' or ESC to quit")

    frame_count = 0
    age = gender = race = None

    start_time = time.time()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        # ⚡ Analyze every 20 frames (faster)
        if frame_count % 20 == 0:
            age, gender, race = analyze_frame(frame)

        draw_ui(frame, age, gender, race)

        cv2.imshow("Face Analysis System", frame)

        key = cv2.waitKey(1) & 0xFF

        # ✅ Multiple exit options
        if key == ord('q') or key == 27:
            break

        # ⏱️ Auto exit after 60 sec (demo safe)
        if time.time() - start_time > 60:
            print("Auto exit after 60 seconds")
            break

    cap.release()
    cv2.destroyAllWindows()


# 🖼️ Image mode
def analyze_image(image_path):
    img = cv2.imread(image_path)

    age, gender, race = analyze_frame(img)
    draw_ui(img, age, gender, race)

    cv2.imshow("Result", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# 🚀 MAIN
if __name__ == "__main__":
    print("=== Face Analysis System ===")
    print("1. Webcam Mode")
    print("2. Image Mode")

    choice = input("Enter choice: ")

    if choice == "1":
        run_webcam()
    elif choice == "2":
        path = input("Enter image path: ")
        analyze_image(path)
    else:
        print("Invalid choice")