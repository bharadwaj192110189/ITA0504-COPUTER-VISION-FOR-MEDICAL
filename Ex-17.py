import cv2
import numpy as np

def add_watermark(original_image_path, watermark_image_path, output_image_path, position=(0, 0), alpha=0.5):
    # Load original image
    original = cv2.imread(original_image_path)
    if original is None:
        print(f"Error: Could not load original image from '{original_image_path}'")
        return

    # Load watermark image (with alpha channel if available)
    watermark = cv2.imread(watermark_image_path, cv2.IMREAD_UNCHANGED)
    if watermark is None:
        print(f"Error: Could not load watermark image from '{watermark_image_path}'")
        return

    # Ensure watermark has 4 channels (BGRA)
    if watermark.shape[2] == 3:
        watermark = cv2.cvtColor(watermark, cv2.COLOR_BGR2BGRA)

    # Get dimensions
    watermark_height, watermark_width = watermark.shape[:2]
    x, y = position

    # Ensure the watermark fits within the original image
    if y + watermark_height > original.shape[0] or x + watermark_width > original.shape[1]:
        print("Error: Watermark exceeds image boundaries at given position.")
        return

    # Prepare region of interest (ROI) on original image
    roi = original[y:y + watermark_height, x:x + watermark_width]

    # Blend watermark onto the ROI
    for c in range(3):  # For BGR channels
        roi[:, :, c] = (1 - alpha) * roi[:, :, c] + alpha * watermark[:, :, c]

    # Replace the ROI on the original image
    original[y:y + watermark_height, x:x + watermark_width] = roi

    # Save the result
    cv2.imwrite(output_image_path, original)
    print(f"Watermarked image saved to: {output_image_path}")

    # Optional: display the result
    cv2.imshow("Watermarked Image", original)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Example usage
original_image_path = "tree.jpg"
watermark_image_path = "watermark.jpg"
output_image_path = "watermarked_image.jpg"
add_watermark(original_image_path, watermark_image_path, output_image_path, position=(50, 50), alpha=0.5)
