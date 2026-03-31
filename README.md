# 🎯 Automated Surveillance & Motion Analytics Heatmap

<div align="center">

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-00C853?style=for-the-badge)

**A Computer Vision pipeline that transforms raw CCTV footage into structured spatial intelligence.**

[Overview](#-overview) · [Features](#-core-features) · [Installation](#-setup--installation) · [Usage](#-usage) · [Output](#-output) · [Future Scope](#-future-scope)

</div>

---

## 📌 Overview

Traditional surveillance systems simply record footage. This project goes further — it **reads** the footage and answers the question: *"Where do people actually go?"*

Using the **Gunnar Farnebäck Dense Optical Flow** algorithm, this system calculates pixel-by-pixel displacement between video frames, accumulates movement intensity over time, and produces:

- ✅ A **live heatmap overlay** showing high-traffic zones in real time
- ✅ A **structured CSV export** of movement coordinates ready for BI tools like Tableau

> Built as part of **CSE3010 - Computer Vision**, this project directly implements Experiments 9 & 10 from the curriculum: Optical Flow and Object Tracking from video.

---

## 🌡️ Live Output — Heatmap Overlay

> The system running live — **blue zones** indicate low movement, while **red/yellow zones** mark high-traffic paths tracked in real time.

![Live Heatmap Overlay](assets/heatmap_output.png)

*The COLORMAP_JET overlay accumulates motion intensity across frames — cooler colors = less activity, warmer colors = high-density movement corridors.*

---

## ✨ Core Features

| Feature | Description |
|---|---|
| 🔬 **Dense Optical Flow** | Calculates motion magnitude & direction for every pixel using the Farnebäck algorithm |
| 🌡️ **Live Heatmap Overlay** | Accumulates movement over time and renders it using `COLORMAP_JET` |
| 🔇 **Noise Filtration** | Magnitude threshold filter (`> 2.0`) ignores shadows and minor lighting shifts |
| 📦 **Automated Data Export** | Extracts high-intensity coordinates and writes them to `movement_data.csv` via Pandas |
| ⚡ **Lightweight Pipeline** | Spatial downsampling keeps the CSV dataset clean and manageable |

---

## 🛠️ Setup & Installation

### Prerequisites

- Python 3.x installed on your system
- The sample video file: `samples_data_vtest.avi` in the root directory

### Step-by-Step

```bash
# 1. Clone the repository
git clone https://github.com/SoubhikRoy/Optical-Flow-Motion-Heatmap.git

# 2. Navigate into the project folder
cd Optical-Flow-Motion-Heatmap

# 3. Install all required dependencies
pip install -r requirements.txt
```

### Dependencies (`requirements.txt`)

```
opencv-python
numpy
pandas
```

---

## 🚀 Usage

Run the main script from your terminal:

```bash
python main.py
```

> 💡 **Tip:** Press **`Q`** at any time to safely exit the video stream. The `movement_data.csv` file will be automatically generated on exit.

---

## 🧠 Core Algorithm — How It Works

> A look inside `main.py` — the optical flow calculation, noise filtering, CSV logging, and heatmap rendering, all in one pipeline.

![Core Algorithm Code](assets/code_snippet.png)

**Key steps in the pipeline:**
1. **`cv2.calcOpticalFlowFarneback()`** — computes dense 2D flow vectors between consecutive frames
2. **`cv2.cartToPolar()`** — converts flow vectors to magnitude (speed) and angle (direction)
3. **Magnitude threshold `> 2.0`** — filters out noise like shadows and lighting flickers
4. **`motion_accumulator`** — a NumPy array that builds up heat over time across all frames
5. **`cv2.applyColorMap(..., COLORMAP_JET)`** — maps the accumulator to a color gradient overlay
6. **Pandas DataFrame** — logs `(Frame, X, Y, Magnitude)` for every high-movement pixel

---

## 📊 Output

### 1. Live Heatmap Window
A real-time video window with the COLORMAP_JET overlay rendered frame-by-frame directly onto the footage.

### 2. movement_data.csv

A structured dataset automatically generated when you quit the script (`Q`).

![CSV Output in Excel](assets/csv_output.png)

| Column | Description |
|---|---|
| `Frame` | The video frame number when movement was detected |
| `X` | Horizontal pixel coordinate of the movement |
| `Y` | Vertical pixel coordinate of the movement |
| `Magnitude` | Intensity/speed of the movement at that point (filtered > 5.0) |

> 📥 This CSV can be directly imported into **Tableau** or **Power BI** to build interactive spatial dashboards for facility managers.

---

## 📂 Project Structure

```
Optical-Flow-Motion-Heatmap/
│
├── main.py                   # Core application script
├── requirements.txt          # Python dependencies
├── samples_data_vtest.avi    # Input video (place in root)
├── movement_data.csv         # Auto-generated output (after run)
├── assets/
│   ├── heatmap_output.png    # Screenshot of live heatmap  ← Image 1
│   ├── csv_output.png        # Screenshot of CSV data      ← Image 2
│   └── code_snippet.png      # Screenshot of core code     ← Image 3
└── README.md
```

---

## 🔭 Future Scope

- [ ] 📊 Connect `movement_data.csv` to a **Tableau / Power BI** dashboard for interactive analysis
- [ ] 🧠 Integrate a **YOLO object detector** to distinguish between humans, vehicles, and objects
- [ ] ☁️ Deploy as a **Flask web app** so facility managers can upload footage via browser
- [ ] 🗺️ Add **zone mapping** to label specific regions (Entry, Exit, Waiting Area, etc.)

---

## 👨‍💻 Author

**Soubhik Roy**
Pre-Final Year | Computer Science & Engineering
*Built for CSE3010 - Computer Vision | VIT*

---

<div align="center">
  <sub>If this project helped you, consider giving it a ⭐ on GitHub!</sub>
</div>