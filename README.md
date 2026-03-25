# Dynamic Examination Timetable Generator

<p align="center">
  <img src="https://i.imgur.com/your-demo-gif-url.gif" alt="Project Demo" width="800"/>
</p>

<p align="center">
  A sophisticated web application that automates the complex task of examination scheduling using a <strong>Graph Coloring Algorithm</strong>. This project is a practical demonstration of how fundamental Data Structures and Algorithms can be leveraged to solve significant, real-world logistical challenges.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python Badge">
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask Badge">
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5 Badge">
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3 Badge">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript Badge">
</p>

---

## 🌟 Core Features

-   **Algorithmic Scheduling:** Leverages a Graph Coloring algorithm to automatically generate a 100% conflict-free timetable, eliminating human error.
-   **Guaranteed Batch Integrity:** The core logic ensures that no student batch is ever scheduled for more than one examination per day.
-   **Dynamic Timetable Sizing:** The schedule's length is not fixed. The system calculates the absolute minimum number of days required based on the input data's complexity, ensuring the most compact timetable possible.
-   **Common Course Handling:** Intelligently schedules courses taken by all batches in a single, shared time slot, mirroring real-world university requirements.
-   **Interactive Web Interface:** A clean, modern, and responsive user interface allows administrators to easily upload data files and instantly view the generated schedule.
-   **Robust Data Parsing:** Includes a custom parser for CSV files that gracefully handles "ragged" data (rows with a varying number of entries), preventing common data tokenizing errors.

---

## 💡 The DSA at its Core: How it Works

The application brilliantly transforms a real-world scheduling challenge into a classic computer science problem, which is then solved algorithmically.

1.  **Modeling as a Graph:** The system first builds a **Conflict Graph** using the NetworkX library.
    -   **Nodes:** Each unique course is represented as a node.
    -   **Edges:** An edge is created between two course nodes if any single student batch is required to take both. This edge signifies a direct scheduling conflict.

2.  **Solving with Graph Coloring:** A **Greedy Graph Coloring Algorithm** is applied to this conflict graph.
    -   The algorithm assigns a "color" (representing a day) to each node (course) in such a way that no two connected nodes share the same color.
    -   It is guided by a **"Largest-First" Heuristic**, which prioritizes scheduling the most highly-conflicted courses first. This is a powerful strategy that dramatically increases the efficiency and quality of the final schedule.

3.  **Translating to a Timetable:** The abstract "coloring" solution is then translated back into a human-readable grid.
    -   Each color is mapped to a unique day (e.g., Color 0 → Day 1).
    -   The final timetable is populated by placing each course on its assigned day for all relevant batches.

---

## 🛠️ Technology Stack

| Component       | Technology                               | Purpose                                                                          |
| :-------------- | :--------------------------------------- | :------------------------------------------------------------------------------- |
| **Backend**     | **Python 3.x**                           | The primary language for all server-side logic and algorithmic implementation.   |
|                 | **Flask**                                | A lightweight web framework for building the application's API.                  |
|                 | **NetworkX**                             | **The core DSA engine.** Used for graph creation and the graph coloring algorithm. |
|                 | **Pandas**                               | For robust and efficient parsing of the input CSV data.                          |
| **Frontend**    | **HTML5 / CSS3 / JavaScript (ES6+)**     | For the structure, styling, and interactivity of the user interface.             |
| **Dev Tools**   | **`venv`**                               | To manage an isolated Python environment for project dependencies.               |

---

## 🚀 Getting Started

Follow these instructions to set up and run a local instance of the project.

### Prerequisites

-   Python 3.7+ and `pip` installed on your system.
-   Git for cloning the repository.

### Installation & Execution

1.  **Clone the Repository**
    ```sh
    git clone https://github.com/your-username/your-repo-name.git
    cd your-repo-name
    ```

2.  **Set Up and Activate a Virtual Environment**
    *   **Windows:**
        ```sh
        python -m venv venv
        .\venv\Scripts\activate
        ```
    *   **macOS / Linux:**
        ```sh
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Install Required Dependencies**
    ```sh
    pip install -r requirements.txt
    ```

4.  **Run the Flask Application**
    ```sh
    python app.py
    ```
    The application will be available at `http://127.0.0.1:5000`.

### Usage Guide

1.  Open your web browser and navigate to `http://127.0.0.1:5000`.
2.  Prepare your data in two `.csv` files as per the format in the `/sample_data` directory.
3.  Use the interface to upload your `courses.csv` and `batches.csv` files.
4.  Click the "Generate Schedule" button.
5.  The dynamically generated, conflict-free timetable will be displayed.

---
