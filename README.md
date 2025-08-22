# 🎯 Interview Practice SPA

## 📋 Project Description

This is a Single Page Application (SPA) for job interview practice built using Flask, Alpine.js, and Tailwind CSS. 🚀

## ✨ Features

- 🏠 **Home Page**: Select job position and number of questions
- 📝 **Interview Page**: Display questions and collect answers
- 🏆 **Scoring System**: Automatic answer evaluation with 1-10 scoring
- 💡 **Smart Feedback**: Provide personalized tips and recommendations
- 📊 **Review Page**: Display complete performance summary and total score
- 🎨 **Modern UI**: Beautiful and user-friendly design with Tailwind CSS

## 🛠️ Technologies Used

- 🐍 **Backend**: Flask (Python)
- ⚡ **Frontend**: Alpine.js, Tailwind CSS
- 🔗 **API**: OpenRouter for intelligent feedback generation
- 🎨 **Styling**: Tailwind CSS with gradients and animations

## 📁 File Structure

```
Pro/
├── app.py                 # Flask server
├── templates/
│   └── spa.html          # Main HTML file
└── README.md             # This file
```

## 🚀 How to Run

### 📋 Prerequisites
- 🐍 Python 3.7+
- 🔥 Flask

### ⚙️ Installation and Setup

1. **📦 Install Flask:**
```bash
pip install flask
```

2. **🖥️ Run the server:**
```bash
python app.py
```

3. **🌐 Open browser:**
```
http://localhost:5000
```

## 📱 How to Use

1. **👔 Select Position**: Product Manager or Data Analyst
2. **❓ Set Number of Questions**: 1 to 10 questions
3. **🚀 Start Practice**: Click "🚀 Start Practice"
4. **✍️ Answer Questions**: Type answers in textarea
5. **💡 Receive Feedback**: View score and tips
6. **📊 Final Review**: See complete performance summary

## 🎯 Supported Positions

### 👨‍💼 Product Manager
- 📋 Product management questions
- 🎯 Feature prioritization
- 🤝 Team conflict resolution
- 📈 Product success measurement

### 📊 Data Analyst
- 📊 Data analysis questions
- 🔍 Market research methods
- 📊 Data-driven decision making

## 🔧 API Configuration

To use intelligent feedback, configure your OpenRouter API key in `app.py`:

```python
OPENROUTER_API_KEY = "your-api-key-here"
```

## 🎨 UI/UX Features

- 📱 **Responsive Design**: Compatible with all devices
- ✨ **Smooth Animations**: Better user experience
- 🌈 **Modern Color Scheme**: Blue and purple gradients
- 📊 **Progress Bar**: Show question progress
- 🎯 **Interactive Boxes**: Hover effects and transitions

