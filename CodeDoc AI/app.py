import os
import openai  
from flask import Flask, request, jsonify, render_template , send_file
from flask_cors import CORS 
from dotenv import load_dotenv
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import io


# Load environment variables from .env file
load_dotenv()


app = Flask(__name__)

def generate_pdf(content):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    c.setFont("Helvetica", 12)

    lines = content.split("\n")
    y_position = height - 40

    for line in lines:
        if y_position < 40:
            c.showPage()
            c.setFont("Helvetica", 12)
            y_position = height - 40
        c.drawString(40, y_position, line)
        y_position -= 14

    c.save()
    buffer.seek(0)
    return buffer

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/download_pdf')
def download_pdf():
    documentation_content = """
    This is an example documentation.
    Add your code and description here.
    More lines can follow.
    """
    pdf_buffer = generate_pdf(documentation_content)
    return send_file(pdf_buffer, as_attachment=True, download_name="documentation.pdf", mimetype="application/pdf")



# Allow requests from your frontend
CORS(app,
     origins=["http://127.0.0.1:5501"],
     methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
     allow_headers=["Content-Type"],
     supports_credentials=True)

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', 'http://127.0.0.1:5501')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
    response.headers.add('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
    response.headers.add('Access-Control-Allow-Credentials', 'true')
    return response


openai.api_key = os.getenv("OPENAI_API_KEY")

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    code = data.get("code", "")

    if not code.strip():
        return jsonify({"error": "Code input is empty!"}), 400

    try:
        prompt = f"""
        🔍 You are a professional programming assistant. Analyze the following code and generate a well-structured, attractive, and professional documentation using clear headings, bullet points, and **emojis** to make it more engaging.

        Your documentation should include:

        1. 📝 **Programming Language**: Detect and mention the language used.
        2. 🎯 **Purpose**: Briefly explain what the code is intended to do.
        3. 🧩 **Detailed Explanation**: Break down the code **line-by-line or block-by-block**.
        4. 🔡 **Inputs** & 📤 **Outputs**: Clearly describe the input(s) and output(s) of the program.
        5. ⚙️ **Code Complexity**: If possible, mention time and space complexity.
        6. 🛠️ **Suggestions/Improvements**: Recommend any possible enhancements.
        7. 📈 **Code Level**: Tag the code as Beginner 👶, Intermediate 🧑‍💻, or Advanced 🧠.
        8. 🧾 **Summary**: Recap everything in a few lines at the end.

        📌 Make the documentation **Markdown formatted** and visually appealing. Use emojis appropriately to highlight each section.

        Here is the code to document:
        {code}
        """

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a coding assistant that generates detailed code documentation."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=512
        )
        generated_doc = response['choices'][0]['message']['content'].strip()
        return jsonify({"generated_doc": generated_doc})

    except openai.error.AuthenticationError:
        return jsonify({"error": "Invalid OpenAI API key."}), 401
    except openai.error.RateLimitError:
        return jsonify({"error": "Rate limit exceeded. Please try again later."}), 429
    except openai.error.OpenAIError as e:
        return jsonify({"error": f"OpenAI API error: {str(e)}"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)