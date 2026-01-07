import cv2          # OpenCV library for video processing
import os           # Used for folder and file handling
import datetime     # Used later for event timestamp (Part-3 / Part-4)

# -------------------------------------------------------
# STEP 1: Define input video and output save location
# -------------------------------------------------------

# Path of the shopping mall video
input_video_path = "/Users/shivangitrikha/Desktop/Elansol_Assignment/mall_video.mp4"

# Folder where the output video with person count will be saved
output_folder = "/Users/shivangitrikha/Desktop/Elansol_Assignment/person_count"
os.makedirs(output_folder, exist_ok=True)

# Output video path
output_video_path = os.path.join(output_folder, "person_count_video.mp4")

# -------------------------------------------------------
# STEP 2: Load video using OpenCV
# -------------------------------------------------------

cap = cv2.VideoCapture(input_video_path)

# Check if video is opened correctly
if not cap.isOpened():
    print("Error: Cannot open video")
    exit()

# Get video properties (needed to save output video correctly)
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Create VideoWriter to save processed video
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_video_path, fourcc, fps, (width, height))

# -------------------------------------------------------
# STEP 3: Initialize background subtraction
# This helps detect moving objects (people)
# -------------------------------------------------------

fgbg = cv2.createBackgroundSubtractorMOG2()

# Minimum contour area to be considered as a person
# Small moving objects are ignored
min_area = 800

# -------------------------------------------------------
# STEP 4: Process video frame-by-frame in real time
# -------------------------------------------------------

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Apply background subtraction to detect motion
    fgmask = fgbg.apply(frame)

    # Convert mask to binary image
    _, fgmask = cv2.threshold(fgmask, 250, 255, cv2.THRESH_BINARY)

    # Fill gaps in detected regions
    fgmask = cv2.dilate(fgmask, None, iterations=2)

    # Find contours (moving objects)
    contours, _ = cv2.findContours(
        fgmask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    person_count = 0

    # Loop through detected contours
    for c in contours:
        # Ignore very small contours (noise)
        if cv2.contourArea(c) < min_area:
            continue

        # Count the detected person
        person_count += 1

        # Draw bounding box around detected person
        x, y, w, h = cv2.boundingRect(c)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 0, 255), 2)

    # Display live person count on the video
    cv2.putText(
        frame,
        f"No of Persons: {person_count}",
        (width - 320, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Save processed frame to output video
    out.write(frame)

    # Show video in real time
    cv2.imshow("Live Person Count", frame)

    # Press 'q' to stop manually
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

# -------------------------------------------------------
# STEP 5: Release resources and close windows
# -------------------------------------------------------

cap.release()
out.release()
cv2.destroyAllWindows()

print("✅ Video saved at:", output_video_path)
