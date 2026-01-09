# Geography Trivia & Culture Game
### UIC CS 111 Final Project | Fall 2023

**Developers:** Nhat Tan Ho & Ardash Patel  
**Target Platform:** Python 3 with Turtle Graphics

---

## 🌏 Project Overview
This application is an interactive educational tool designed to bridge the gap between learning and gaming. It focuses on the cultures of **Vietnam** and **India**, offering users an immersive way to explore geography, history, and traditions.

The project features a custom-built GUI using Python's `turtle` library, incorporating professional image processing and event-driven game mechanics.

---

## 🚀 Key Features
* **Dynamic UI:** A multi-screen navigation system including a Homepage, Country Hubs, and a dedicated Game Mode.
* **Image Processing:** Programmatic resizing of assets using the `PIL` (Pillow) library to ensure UI consistency.
* **Interactive Learning:** Tabs dedicated to:
    * **Geography:** Statistics on population, language, and capitals.
    * **Architecture:** Galleries of historical monuments (e.g., Ha Long Bay, Taj Mahal).
    * **Culture:** Visual guides to traditional costumes (Ao Dai and Saree).
* **Gamified Trivia:** A stickman-style mini-game where players navigate a map to collect items and trigger data-driven questions.

---

## 🛠 Technical Implementation
As a **Data Science** student, I focused on making the trivia system scalable and efficient:
* **File I/O:** Trivia content is decoupled from the code, stored in `.txt` files, and parsed dynamically at runtime.
* **State Management:** Global score tracking and screen-clearing logic to manage complex state changes in the Turtle environment.
* **Event Handling:** Implementation of keyboard listeners for movement and mouse-click listeners for UI buttons.



---

## 📂 Installation & Setup
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/Tanho2003/TRIVIA-Python.git](https://github.com/Tanho2003/TRIVIA-Python.git)
    cd TRIVIA-Python
    ```
2.  **Install dependencies:**
    ```bash
    pip install Pillow
    ```
3.  **Run the application:**
    ```bash
    python main.py
    ```

> **Note:** Ensure all `.gif` assets and `.txt` trivia files are present in the root directory for the application to load successfully.

---

## 🎓 Learning Outcomes
This project served as a practical application of:
* **Coordinate Geometry:** Mapping sprite movements and collision detection (distance-based) within the Turtle window.
* **Resource Management:** Handling multiple external assets (images/text) within a Python script.
* **User Experience (UX):** Designing intuitive "Back" and "Close" icons to facilitate easy navigation.

---
*Created as part of the CS 111 curriculum at the University of Illinois Chicago.*
