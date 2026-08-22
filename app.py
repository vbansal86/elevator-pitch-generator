import os
import io
from flask import Flask, render_template, request, jsonify, session
from dotenv import load_dotenv
from openai import OpenAI
import pdfplumber

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-key-change-in-production")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def extract_text_from_pdf(pdf_file):
    """Extract text from each page of a PDF."""
    try:
        pdf_bytes = pdf_file.read()
        pdf_file.seek(0)

        slides = []
        with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
            for i, page in enumerate(pdf.pages):
                text = page.extract_text()
                if text.strip():
                    slides.append({"page": i + 1, "text": text})

        return slides
    except Exception as e:
        raise ValueError(f"Failed to extract text from PDF: {str(e)}")


def generate_pitch(presentation_text, audience_type):
    """Generate a 30-second elevator pitch for a specific audience."""
    prompts = {
        "investor": """Create a compelling 30-second elevator pitch targeting a venture capitalist or investor.
Focus on: market opportunity, business model, competitive advantage, and growth potential.
Keep it punchy, specific, and memorable. Approximately 75-85 words.""",

        "customer": """Create a compelling 30-second elevator pitch targeting a potential customer.
Focus on: the problem you solve, key benefits, why choose you, and immediate value.
Keep it punchy, specific, and memorable. Approximately 75-85 words.""",

        "executive": """Create a compelling 30-second elevator pitch targeting a C-level executive.
Focus on: strategic fit, business impact, ROI/efficiency gains, and key differentiation.
Keep it punchy, specific, and memorable. Approximately 75-85 words."""
    }

    prompt = prompts.get(audience_type, prompts["investor"])

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "user",
                    "content": f"{prompt}\n\nBased on this presentation content:\n\n{presentation_text}\n\nGenerate the pitch:",
                }
            ],
            temperature=0.8,
            max_tokens=200,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        raise ValueError(f"Failed to generate pitch: {str(e)}")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    """Handle PDF upload and store in session."""
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file provided"}), 400

        pdf_file = request.files["file"]
        if pdf_file.filename == "":
            return jsonify({"error": "No file selected"}), 400

        if not pdf_file.filename.endswith(".pdf"):
            return jsonify({"error": "Please upload a PDF file"}), 400

        if not os.getenv("OPENAI_API_KEY"):
            return jsonify({"error": "OPENAI_API_KEY not configured in .env"}), 500

        slides = extract_text_from_pdf(pdf_file)
        if not slides:
            return jsonify({"error": "No text found in PDF"}), 400

        combined_text = "\n\n---\n\n".join([f"Slide {s['page']}:\n{s['text']}" for s in slides])
        session["presentation_text"] = combined_text
        session["pdf_filename"] = pdf_file.filename

        return jsonify({
            "success": True,
            "filename": pdf_file.filename,
            "total_slides": len(slides)
        })

    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500


@app.route("/generate-pitches", methods=["POST"])
def generate():
    """Generate pitches for selected audience types."""
    try:
        data = request.get_json()
        selected_types = data.get("types", [])

        if not selected_types:
            return jsonify({"error": "Please select at least one audience type"}), 400

        if "presentation_text" not in session:
            return jsonify({"error": "Please upload a presentation first"}), 400

        if not os.getenv("OPENAI_API_KEY"):
            return jsonify({"error": "OPENAI_API_KEY not configured in .env"}), 500

        pitches = {}
        labels = {
            "investor": "Investor Pitch",
            "customer": "Customer Pitch",
            "executive": "Executive Pitch"
        }

        for audience_type in selected_types:
            if audience_type not in labels:
                continue

            pitch = generate_pitch(session["presentation_text"], audience_type)
            pitches[audience_type] = {
                "label": labels[audience_type],
                "text": pitch
            }

        return jsonify({
            "pitches": pitches,
            "filename": session.get("pdf_filename", "uploaded_presentation.pdf")
        })

    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": f"Unexpected error: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True)
