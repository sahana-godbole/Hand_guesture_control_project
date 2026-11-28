🖐️ Hand Gesture Controlled Puzzle Game

A real-time computer vision-based puzzle game that allows users to interact with and solve puzzles using hand gestures without requiring a keyboard or mouse.

📌 Project Overview

The Hand Gesture Controlled Puzzle Game is an interactive application developed using Python, OpenCV, and MediaPipe. It uses a webcam to capture the user's hand movements, detects hand landmarks, and recognizes gestures to enable touchless interaction.

The main aim of this project is to explore the use of computer vision and AI-assisted hand tracking to create a natural and user-friendly gaming experience.

🎯 Objectives

- Develop a touchless puzzle gaming application.
- Implement real-time hand tracking using MediaPipe.
- Detect and recognize different hand gestures.
- Enable interaction without a keyboard or mouse.
- Explore practical applications of computer vision and human-computer interaction.

⚙️ Technologies Used

Technology| Purpose
Python| Main programming language
OpenCV| Webcam access and image processing
MediaPipe| Real-time hand landmark detection
NumPy| Numerical and array operations
VS Code| Development environment

🧠 How It Works

The project follows these steps:

1. Webcam Input: Captures live video of the user's hand.
2. Frame Processing: OpenCV processes the video frames.
3. Hand Detection: MediaPipe detects the hand in the captured frame.
4. Landmark Extraction: Extracts 21 hand landmarks, including fingertips and joints.
5. Gesture Recognition: Analyzes finger positions to identify hand gestures.
6. Puzzle Interaction: Maps recognized gestures to puzzle actions.
7. Output Display: Displays the updated game interface.

🔄 System Workflow

       START
         |
         v
   Webcam Input
         |
         v
  Frame Processing
      (OpenCV)
         |
         v
   Hand Detection
     (MediaPipe)
         |
         v
 Landmark Extraction
         |
         v
 Gesture Recognition
         |
         v
 Puzzle Interaction
         |
         v
   Update Display
         |
         v
        END

✋ Hand Gesture Recognition

The system uses hand landmark positions to identify different finger configurations.

Examples of gestures that can be recognized include:

Gesture| Description
Fist| All fingers folded
One Finger| Index finger extended
Two Fingers| Two fingers extended
Open Palm| All five fingers extended

Note: The exact gestures and their associated puzzle actions depend on the implemented gesture logic.

📁 Project Structure

Hand-Gesture-Puzzle/
│
├── main.py
├── hand_tracker.py
├── gestures.py
│
├── assets/
│
├── requirements.txt
├── README.md
│
└── venv/

💻 Installation and Setup

1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the Project Folder

cd Hand-Gesture-Puzzle

3. Create a Virtual Environment

python -m venv venv

4. Activate the Virtual Environment

Windows:

venv\Scripts\activate

5. Install Required Libraries

pip install opencv-python mediapipe numpy

6. Run the Project

python main.py

Make sure your webcam is connected and camera permissions are enabled.

📋 Requirements

- Python (a version compatible with the installed MediaPipe release)
- Webcam
- Visual Studio Code or another Python IDE
- Internet connection for initial library installation

🌟 Applications

- Gesture-controlled gaming
- Touchless human-computer interaction
- Interactive learning systems
- Accessibility applications
- Computer vision-based interfaces
- Smart interactive environments

⚠️ Challenges and Limitations

- Gesture detection can be affected by poor lighting.
- Fast hand movements may reduce tracking accuracy.
- Camera quality and viewing angle can influence detection.
- Complex gestures may require more advanced recognition techniques.

🚀 Future Enhancements

- Train a custom gesture recognition model.
- Add more interactive puzzle levels.
- Improve gesture detection accuracy.
- Introduce difficulty levels and scoring.
- Add sound effects and animations.
- Explore augmented reality integration.
- Extend gesture control to robotics and IoT applications.

📚 References

- "OpenCV Documentation" (https://docs.opencv.org/)
- "MediaPipe Documentation" (https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker)
- "Python Documentation" (https://docs.python.org/3/)
- "NumPy Documentation" (https://numpy.org/doc/)

👩‍💻 Author

Your Name

Project: Hand Gesture Controlled Puzzle Game

Domain: Computer Vision | Artificial Intelligence | Human-Computer Interaction

---

⭐ If you find this project interesting, consider giving the repository a star!
