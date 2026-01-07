import cv2
import os

# -------- PATHS --------
input_video_path = "/Users/shivangitrikha/Desktop/Elansol_Assignment/video.mp4"
output_folder = "/Users/shivangitrikha/Desktop/Elansol_Assignment/gray"
output_video_path = os.path.join(output_folder, "grayscale_video.mp4")

os.makedirs(output_folder, exist_ok=True)

# -----------------------

cap = cv2.VideoCapture(input_video_path)

if not cap.isOpened():
    print("Error: Cannot open video file")
    exit()

fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Convert back to 3-channel for saving
    gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    # Write frame
    out.write(gray_bgr)

    # Display
    cv2.imshow("Grayscale Video", gray)

    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

print("✅ Grayscale video saved at:", output_video_path)