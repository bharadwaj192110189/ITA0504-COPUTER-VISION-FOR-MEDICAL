import cv2
video_path = 'srinivas.mp4'  # Replace with your video file path
cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
    print("Error: Could not open video.")
    exit()
frames = []
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frames.append(frame)
cap.release()
print("Displaying Original Video. Press 'q' to quit this window.")
for frame in frames:
    cv2.imshow('Original Video', frame)
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
# --- Step 3: Display Slow Motion Video ---
print("Displaying Slow Motion Video. Press 'q' to quit this window.")
for frame in frames:
    cv2.imshow('Slow Motion Video', frame)
    if cv2.waitKey(100) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
# --- Step 4: Display Fast Motion Video ---
print("Displaying Fast Motion Video. Press 'q' to quit this window.")
for i in range(0, len(frames), 2):  # Skip frames by a factor of 2
    cv2.imshow('Fast Motion Video', frames[i])
    if cv2.waitKey(15) & 0xFF == ord('q'):
        break
cv2.destroyAllWindows()
