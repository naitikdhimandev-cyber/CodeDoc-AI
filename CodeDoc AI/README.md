# 🤖 CodeDoc AI

A powerful AI-powered documentation generator that automatically creates professional, well-structured documentation for your code with beautiful formatting and PDF export capabilities.

## ✨ Features

### 🤖 AI-Powered Analysis
- Automatic code language detection
- Intelligent code understanding and explanation
- Detailed line-by-line documentation

### 📝 Documentation Features
- Beautiful Markdown output with syntax highlighting
- Emoji-enhanced documentation for better readability
- PDF export functionality
- Clean, responsive interface

### 🎨 User Experience
- Light/Dark mode toggle
- Real-time preview
- Copy to clipboard with one click
- Mobile-responsive design

## 🛠️ Technology Stack

| Component | Technology |
|-----------|------------|
| Frontend | HTML5, Tailwind CSS, JavaScript |
| Backend | Python (Flask) |
| AI | OpenAI GPT |
| PDF Generation | html2pdf.js |
| Styling | Tailwind CSS |

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Node.js (for frontend dependencies)
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/codedoc-ai.git
   cd codedoc-ai
   ```

2. **Set up Python environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Install frontend dependencies**
   ```bash
   npm install
   ```

4. **Configure environment**
   Create a `.env` file:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## 🏃‍♂️ Running the Application

1. Start the Flask server:
   ```bash
   python app.py
   ```

2. Open in browser:
   ```
   http://127.0.0.1:5000
   ```

## 📂 Project Structure

```
CodeDoc-AI/
├── static/                # Static files (CSS, JS, images)
├── templates/             # HTML templates
│   └── index.html         # Main application interface
├── app.py                # Main application file
├── requirements.txt       # Python dependencies
├── package.json          # Frontend dependencies
└── README.md             # Project documentation
```

## 🔍 How It Works

1. **Code Input**
   - Paste your code into the editor
   - Select any specific options

2. **AI Processing**
   - Code is sent to OpenAI's API
   - AI analyzes the code structure and logic
   - Generates comprehensive documentation

3. **Documentation Output**
   - View formatted documentation
   - Copy with one click
   - Export as PDF

## 🌐 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /generate | Generate documentation from code |
| GET | /download_pdf | Download documentation as PDF |
| GET | / | Main application interface |

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch:
   ```bash
   git checkout -b feature/NewFeature
   ```
3. Commit your changes:
   ```bash
   git commit -m 'Add some NewFeature'
   ```
4. Push to the branch:
   ```bash
   git push origin feature/NewFeature
   ```
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Naitik Dhiman**  
B.Tech CSE Student  
**CodeDoc AI**

## 📅 Last Updated

February 2024