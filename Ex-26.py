import cv2
import numpy as np

# Load the video
video_path = 'srinivas.mp4'
cap = cv2.VideoCapture(video_path)

# Check if video opened successfully
if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# Get video properties
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))

# Read all frames
frames = []
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frames.append(frame)

# Release the video capture object
cap.release()

# Reverse the frames
frames.reverse()

# Define the codec and create VideoWriter object
out = cv2.VideoWriter('reversed_video.mp4', cv2.VideoWriter_fourcc(*'mp4v'), fps, (frame_width, frame_height))

# Write the reversed frames to the output video
for frame in frames:
    out.write(frame)

# Release the video writer object
out.release()

# Display the reversed video
cap = cv2.VideoCapture('reversed_video.mp4')
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    cv2.imshow('Reversed Video', frame)
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

# Release everything if job is finished
cap.release()
cv2.destroyAllWindows()
