# 🖼️ Interactive Image Crop Tool using OpenCV

An interactive image cropping tool built with **Python and OpenCV** that lets you **draw, move, resize, and save crop regions using mouse events**. This project is useful for **dataset creation, ROI extraction, and computer vision preprocessing**.

---

## 🚀 Features
- Load and display images using OpenCV
- Draw a draggable crop rectangle
- Resize crop area from all four corners
- Move crop box by dragging inside it
- Keep crop region inside image boundaries
- Enforce minimum crop size
- Save cropped image with a key press

---

## 🖱️ Controls
| Action | Key / Mouse |
|------|------------|
| Resize crop | Drag corner points |
| Move crop | Drag inside rectangle |
| Save crop | `S` |
| Quit tool | `Q` |

---
```bash
pip install opencv-python
