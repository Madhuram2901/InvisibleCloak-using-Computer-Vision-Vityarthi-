# 🧥 Invisible Cloak using Computer Vision

## 📌 Project Overview

This project implements a fun and visually engaging **Invisible Cloak effect** using computer vision techniques. Inspired by the concept popularized in fantasy movies, the system detects a specific colored cloth (cloak) and replaces it with a dynamically captured background, creating the illusion of invisibility in real time.

The project demonstrates practical applications of **image processing, color detection, masking, and real-time video manipulation** using Python and OpenCV.

---

## 🎯 Problem Statement

Creating engaging and interactive real-time visual effects using computer vision can be complex due to challenges like:

* Accurate object detection
* Background consistency
* Real-time processing constraints

This project solves the problem of **real-time invisibility illusion** by detecting a predefined color and seamlessly replacing it with a background frame.

---

## 💡 Why This Project Matters

* Demonstrates core **computer vision concepts** in an intuitive way
* Helps understand **color segmentation and masking techniques**
* Acts as a foundation for advanced applications like:

  * Augmented Reality (AR)
  * Background subtraction systems
  * Visual effects in media

---

## ⚙️ Tech Stack

* **Language:** Python
* **Libraries:**

  * OpenCV
  * NumPy

---

## 🚀 How It Works

1. Capture the background frame (without the subject).
2. Continuously capture video frames.
3. Convert frames from **BGR to HSV color space**.
4. Detect the cloak color using defined HSV ranges.
5. Create a mask for the detected color.
6. Replace the masked region with the stored background.
7. Combine the frames to produce the invisibility effect.

---

## 🛠️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Madhuram2901/InvisibleCloak-using-Computer-Vision-Vityarthi-.git
cd InvisibleCloak-using-Computer-Vision-Vityarthi-
```

### 2. Install Dependencies

```bash
pip install opencv-python numpy
```

### 3. Run the Project

```bash
python invisible_cloak.py
```

---

## 🎮 Usage Instructions

* Wear or hold a cloth of the target color (commonly **red or blue**).
* Stand in front of the camera.
* The cloak region will appear invisible in real time.
* Press **'q'** to exit the application.

---

## 📂 Project Structure

```
├── invisible_cloak.py      # Main script
├── requirements.txt        # Dependencies (if included)
└── README.md               # Project documentation
```

---

## ⚠️ Challenges Faced

* **Lighting sensitivity:** Color detection varies with lighting conditions
* **Background consistency:** Requires a stable background frame
* **Noise in mask:** Needed tuning of HSV ranges and morphological operations

---

## 🧠 Key Learnings

* Practical understanding of **HSV color space**
* Real-time video processing using OpenCV
* Masking and image compositing techniques
* Debugging visual artifacts in computer vision systems

---

## 🔮 Future Improvements

* Adaptive color detection for different lighting conditions
* Support for multiple cloak colors
* Integration with GUI for better user control
* Use of deep learning for more robust segmentation

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit a pull request.

---

## 📜 License

This project is open-source and available under the **MIT License**.

---

## 🙌 Acknowledgements

* OpenCV documentation and community resources
* Inspiration from computer vision projects and visual effects

---

## 👤 Author

**Madhuram S. Patil**
B.Tech CSE (AI & ML) Student
VIT Bhopal University

---
