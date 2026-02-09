# 🖐️ AI-Based Hand Gesture Recognition System

A **real-time AI-powered Hand Gesture Recognition System** that detects and classifies hand gestures using a webcam.  
This project leverages **Computer Vision** and **Machine Learning** to recognize different hand gestures live on screen.

The system uses **MediaPipe** for accurate hand landmark detection and a **Random Forest Classifier** to identify gestures based on extracted hand features.

---

## 🚀 Features

- 🎥 Real-time hand tracking using a webcam  
- ✋ Accurate hand landmark detection (21 landmarks per hand)  
- 📊 Custom dataset creation for hand gestures  
- 🤖 Machine Learning–based gesture classification  
- 🖥️ Live gesture prediction and display  
- ➕ Easily extendable with new gestures  

---

## 🛠️ Technologies & Skills Used

### 🔹 Programming & Libraries
- **Python**
- **OpenCV** – Webcam access & image processing  
- **MediaPipe** – Hand detection and landmark extraction  
- **NumPy & Pandas** – Data handling and preprocessing  
- **Scikit-learn** – Machine Learning model training  
- **Joblib** – Model saving and loading  

### 🔹 Machine Learning
- **Random Forest Classifier**
- Feature extraction using **hand landmarks (x, y, z coordinates)**
- Train-test split and model evaluation  


---

## 📊 How It Works

### 1️⃣ Data Collection
- MediaPipe detects the hand from the webcam feed  
- Extracts **21 hand landmarks**  
- Each landmark provides **x, y, z coordinates**  
- Total **63 features per hand**  
- Data is stored in a CSV file along with gesture labels  

### 2️⃣ Model Training
- Dataset is split into training and testing sets  
- A **Random Forest Classifier** is trained on landmark features  
- Model accuracy is evaluated  
- The trained model is saved using **Joblib**  

### 3️⃣ Real-Time Gesture Recognition
- Webcam captures live video frames  
- MediaPipe extracts hand landmarks in real time  
- Trained ML model predicts the gesture  
- Predicted gesture is displayed live on the screen  

---

## 🎯 Output

- Live webcam window with hand tracking  
- Hand landmarks and connections drawn  
- Predicted gesture label displayed in real time  

### 🧾 Example Gestures
- ✊ **Fist**  
- ✋ **Palm**  
- ✌ **Two Fingers**  
- 👍 **Thumbs Up**  

---

## 🧠 Key Learnings

- Real-time computer vision using OpenCV  
- Hand landmark detection with MediaPipe  
- Feature extraction for Machine Learning  
- Training and deploying ML models  
- Integrating ML models with live video streams  

---

## 🔮 Future Enhancements

- ➕ Add more hand gestures  
- 🧠 Improve accuracy using Deep Learning (CNN / LSTM)  
- ✋ Support for multiple hands  
- 🎮 Gesture-based system control applications  

---

## 📎 Use Cases

- Human–Computer Interaction  
- Touchless control systems  
- Assistive technologies  
- Smart device control  

---

## 🙌 Conclusion

This project demonstrates the **integration of Computer Vision and Machine Learning** to build a real-time AI application.  
It showcases practical skills in **data collection, feature extraction, model training, and deployment** using Python.
