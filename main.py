import cv2
import numpy as np
import pandas as pd

def process_video(video_path):
    capture = cv2.VideoCapture(video_path)
    if not capture.isOpened():
        print("Error: Could not open video.")
        return

    valid, initial_frame = capture.read()
    if not valid: return
    
    initial_frame = cv2.resize(initial_frame, (640, 360))
    prev_gray = cv2.cvtColor(initial_frame, cv2.COLOR_BGR2GRAY)

    # 1. Initialize the motion accumulator (stores total movement over time)
    motion_accumulator = np.zeros((360, 640), dtype=np.float32)
    
    # 2. List to store data for the CSV export
    data_records = []
    frame_count = 0

    print("Generating Heatmap and tracking data... Press 'q' to quit early.")

    while True:
        valid, frame = capture.read()
        if not valid: 
            print("End of video stream.")
            break
            
        frame = cv2.resize(frame, (640, 360))
        current_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Calculate Dense Optical Flow
        flow = cv2.calcOpticalFlowFarneback(
            prev_gray, current_gray, None, 
            0.5, 3, 15, 3, 5, 1.2, 0
        )

        # Get the magnitude (speed) of the flow
        magnitude, _ = cv2.cartToPolar(flow[..., 0], flow[..., 1])

        # 3. Filter noise and update the accumulator
        # We only care about distinct movement, so we ignore tiny pixel shifts
        magnitude_threshold = 2.0
        active_movement = magnitude > magnitude_threshold
        motion_accumulator[active_movement] += magnitude[active_movement]

        # 4. Data Extraction: Log high-movement areas for the CSV
        # We find pixels with high movement (> 5.0) and downsample them [::10] 
        # so our CSV doesn't become massive
        y_coords, x_coords = np.where(magnitude > 5.0)
        for y, x in zip(y_coords[::10], x_coords[::10]): 
            data_records.append({
                "Frame": frame_count,
                "X": x,
                "Y": y,
                "Magnitude": round(float(magnitude[y, x]), 2)
            })

        # 5. Visualizing the Heatmap
        # Normalize the accumulator to a 0-255 scale
        norm_accumulator = cv2.normalize(motion_accumulator, None, 0, 255, cv2.NORM_MINMAX)
        norm_accumulator = np.uint8(norm_accumulator)
        
        # Apply the Jet colormap (Blue=Cold/No movement, Red=Hot/High movement)
        heatmap = cv2.applyColorMap(norm_accumulator, cv2.COLORMAP_JET)

        # Overlay the heatmap onto the original frame with 40% transparency
        overlay = cv2.addWeighted(frame, 0.6, heatmap, 0.4, 0)

        # Display the final product
        cv2.imshow('Live Heatmap Overlay', overlay)

        prev_gray = current_gray
        frame_count += 1

        if cv2.waitKey(30) & 0xFF == ord('q'):
            break

    capture.release()
    cv2.destroyAllWindows()

    # 6. Export the tracked data to CSV
    print(f"Exporting {len(data_records)} data points to CSV...")
    df = pd.DataFrame(data_records)
    df.to_csv('movement_data.csv', index=False)
    print("Success! Data saved to 'movement_data.csv'.")

if __name__ == "__main__":
    input_video_path = 'samples_data_vtest.avi'
    process_video(input_video_path)