import cv2   # OpenCV library for image processing


# ------------------------------
# Load Image
# ------------------------------

img = cv2.imread("02.jpg")           # Load image from file (BGR format)
img = cv2.resize(img, (1280, 720))   # Resize image to fixed size
orig = img.copy()                    # Keep original image safe for cropping


# crop rectangle defined as [x1, y1, x2, y2]
crop_rect = [50, 50, 300, 300]       # Initial crop box coordinates


drag_corner = None                   # Stores which corner is being dragged
dragging = False                     # Flag to check mouse dragging
drag_offset = (0, 0)                 # Offset used while moving rectangle


corner_radius = 12                   # Size of draggable corner circles
MIN_SIZE = 40                        # Minimum width/height of crop box


# ------------------------------
# Detect clicked corner
# ------------------------------
def get_corner_clicked(x, y, rect):
    x1, y1, x2, y2 = rect             # Unpack rectangle coordinates

    # Check top-left corner
    if abs(x - x1) < corner_radius and abs(y - y1) < corner_radius:
        return "tl"

    # Check top-right corner
    if abs(x - x2) < corner_radius and abs(y - y1) < corner_radius:
        return "tr"

    # Check bottom-left corner
    if abs(x - x1) < corner_radius and abs(y - y2) < corner_radius:
        return "bl"

    # Check bottom-right corner
    if abs(x - x2) < corner_radius and abs(y - y2) < corner_radius:
        return "br"

    return None                      # No corner clicked


# ------------------------------
# Mouse Events
# ------------------------------
def mouse_events(event, x, y, flags, param):
    global crop_rect, drag_corner, dragging, drag_offset

    x1, y1, x2, y2 = crop_rect       # Current crop box coordinates


    # -------- LEFT BUTTON DOWN --------
    if event == cv2.EVENT_LBUTTONDOWN:

        # Check if user clicked near a corner
        drag_corner = get_corner_clicked(x, y, crop_rect)

        if drag_corner:
            dragging = True          # Start resizing

        else:
            # Check if click happened inside rectangle
            if x1 < x < x2 and y1 < y < y2:
                dragging = True
                drag_corner = "move" # Enable move modeA
                drag_offset = (x - x1, y - y1)  # Store mouse offset


    # -------- DRAG MOVEMENT --------
    elif event == cv2.EVENT_MOUSEMOVE and dragging:

        # ---------------- Move rectangle ----------------
        if drag_corner == "move":

            w = x2 - x1              # Width of crop box
            h = y2 - y1              # Height of crop box

            new_x1 = x - drag_offset[0]
            new_y1 = y - drag_offset[1]
            new_x2 = new_x1 + w
            new_y2 = new_y1 + h

            # Keep rectangle inside image bounds
            if new_x1 < 0:
                new_x1 = 0
                new_x2 = w
            if new_y1 < 0:
                new_y1 = 0
                new_y2 = h
            if new_x2 > orig.shape[1]:
                new_x2 = orig.shape[1]
                new_x1 = new_x2 - w
            if new_y2 > orig.shape[0]:
                new_y2 = orig.shape[0]
                new_y1 = new_y2 - h

            # Update crop rectangle
            crop_rect[0] = new_x1
            crop_rect[1] = new_y1
            crop_rect[2] = new_x2
            crop_rect[3] = new_y2


        # ---------------- Resize rectangle ----------------
        else:
            if drag_corner == "tl":
                crop_rect[0] = x
                crop_rect[1] = y

            elif drag_corner == "tr":
                crop_rect[2] = x
                crop_rect[1] = y

            elif drag_corner == "bl":
                crop_rect[0] = x
                crop_rect[3] = y

            elif drag_corner == "br":
                crop_rect[2] = x
                crop_rect[3] = y

            # Lock rectangle inside image window
            crop_rect[0] = max(0, crop_rect[0])
            crop_rect[1] = max(0, crop_rect[1])
            crop_rect[2] = min(orig.shape[1] - 1, crop_rect[2])
            crop_rect[3] = min(orig.shape[0] - 1, crop_rect[3])

            # Prevent rectangle from becoming too small
            if crop_rect[2] - crop_rect[0] < MIN_SIZE:
                crop_rect[2] = crop_rect[0] + MIN_SIZE
            if crop_rect[3] - crop_rect[1] < MIN_SIZE:
                crop_rect[3] = crop_rect[1] + MIN_SIZE


    # -------- LEFT BUTTON UP --------
    elif event == cv2.EVENT_LBUTTONUP:
        dragging = False             # Stop dragging
        drag_corner = None           # Reset corner


# ------------------------------
# Draw crop box + corner handles
# ------------------------------
def draw_crop_box(frame, rect):
    x1, y1, x2, y2 = rect             # Unpack rectangle

    # Draw main rectangle
    cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 255, 255), 8)

    # Draw corner handles
    cv2.circle(frame, (x1, y1), corner_radius, (0, 255, 0), -1)
    cv2.circle(frame, (x2, y1), corner_radius, (0, 255, 0), -1)
    cv2.circle(frame, (x1, y2), corner_radius, (0, 255, 0), -1)
    cv2.circle(frame, (x2, y2), corner_radius, (0, 255, 0), -1)


# ------------------------------
# Window Loop
# ------------------------------
cv2.namedWindow("Crop Tool")         # Create display window
cv2.setMouseCallback("Crop Tool", mouse_events)  # Attach mouse events

while True:
    frame = orig.copy()              # Fresh frame for drawing
    draw_crop_box(frame, crop_rect)  # Draw crop box

    cv2.imshow("Crop Tool", frame)   # Show image

    key = cv2.waitKey(1)             # Keyboard input

    if key == ord('q'):              # Press 'q' to quit
        break

    if key == ord('s'):              # Press 's' to save crop
        x1, y1, x2, y2 = crop_rect
        crop = orig[y1:y2, x1:x2]    # Crop selected area
        cv2.imwrite("cropped_output.jpg", crop)
        print("Saved cropped_output.jpg")


cv2.destroyAllWindows()              # Close all windows
