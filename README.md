# Elevator Pitch Generator

Upload a PDF presentation and get polished 30-second elevator pitches tailored to different audiences (investors, customers, executives). Perfect for pitches, demos, presentations, and networking.

## Features

- 📄 **PDF Support**: Upload any PDF presentation
- 🎯 **Audience-Specific Pitches**: Generate pitches for investors, customers, or executives
- 🤖 **AI-Powered**: Uses OpenAI GPT-3.5-turbo to create compelling pitches
- 🔄 **Regenerate Anytime**: Get different pitch variations from the same content
- 📋 **Easy Copy**: Copy any pitch with one click
- ⏱️ **30-Second Format**: Perfect for elevators, quick calls, or networking events
- 🚀 **Simple & Fast**: No complex setup, just run and use
- 💻 **Open Source**: MIT Licensed

## The Three Pitch Types

**Investor Pitch**: Focus on market opportunity, business model, competitive advantage, and growth potential. Perfect for pitch competitions, investor meetings, and fundraising calls.

**Customer Pitch**: Focus on the problem you solve, key benefits, why choose you, and immediate value. Great for sales calls, demos, and customer conversations.

**Executive Pitch**: Focus on strategic fit, business impact, ROI/efficiency gains, and key differentiation. Ideal for board meetings, executive briefings, and internal alignment.

## Requirements

- Python 3.7+
- OpenAI API key ([get one here](https://platform.openai.com/account/api-keys))

## Installation

1. **Clone the repo**
   ```bash
   git clone https://github.com/yourusername/elevator-pitch-generator.git
   cd elevator-pitch-generator
   ```

2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your OpenAI API key**
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

## Usage

1. **Start the Flask app**
   ```bash
   python app.py
   ```

2. **Open your browser**
   Navigate to `http://localhost:5000`

3. **Generate Pitches**
   - Upload your PDF presentation
   - Select which audiences you want pitches for (investor, customer, executive)
   - Click "Generate Pitches"
   - Copy any pitch and use it
   - Click "Regenerate" to get different pitch variations
   - Try other audience combinations with the same PDF

## How It Works

1. **PDF Extraction**: The app reads your PDF and extracts all text content
2. **Audience Selection**: You choose which audiences you want pitches for
3. **Pitch Generation**: OpenAI GPT-3.5-turbo generates 30-second pitches tailored to each audience's priorities
4. **Regeneration**: Each regeneration creates different pitches from the same content (creative generation with temperature=0.8)
5. **Results Display**: View all pitches, copy them, and use them

## Tips for Better Pitches

1. **Quality Content Matters**: The better your presentation, the better your pitches. Detailed slides = better, more specific pitches
2. **Customize After Generation**: Use generated pitches as a starting point and customize them for your specific context
3. **Practice Delivery**: A great pitch means nothing if it's not delivered well. Practice reading each pitch aloud
4. **Test All Audiences**: Try pitches for all three audiences to see what different stakeholders care about
5. **Regenerate Multiple Times**: Generate several variations and pick your favorite or combine the best parts
6. **Audience-Specific Language**: Notice how the same content emphasizes different benefits for different audiences — that's the power of this tool

## Use Cases

- **Fundraising**: Generate investor pitches for pitch competitions, pitch days, and investor meetings
- **Sales Demos**: Create customer pitches for initial sales calls and product demos
- **Networking**: Have quick pitches ready for networking events, conferences, and chance meetings
- **Board Presentations**: Generate executive pitches for board meetings and stakeholder updates
- **Product Launches**: Use pitches for press releases, media pitches, and launch announcements
- **Team Alignment**: Generate executive pitches to align your team on key messaging

## API Costs

This app uses OpenAI's GPT-3.5-turbo model. Costs depend on:
- Your presentation length
- Number of audiences selected
- Number of regenerations
- Current OpenAI pricing (roughly $0.003-0.008 per full pitch set)

You are responsible for any OpenAI API charges. Keep an eye on your OpenAI usage dashboard!

## Troubleshooting

### "No text found in PDF"
- Your PDF might be image-based (scanned). This app works best with text-based PDFs.
- Try exporting your presentation as PDF from PowerPoint/Google Slides instead of printing/scanning

### "OPENAI_API_KEY not configured"
- Create/edit your `.env` file with your OpenAI API key
- Restart the Flask app after adding the key

### "Failed to generate pitches"
- Check your OpenAI API key is valid
- Check you have sufficient API credits
- Try with a shorter/simpler presentation

### Pitches aren't compelling
- Make sure your PDF has strong, detailed content
- More specific information in your presentation = better, more compelling pitches
- Regenerate multiple times and pick the best variation

## Advanced Usage

### Change the AI Model
Edit `app.py` and change `model="gpt-3.5-turbo"` to `model="gpt-4"` for better quality pitches (costs more).

### Adjust Pitch Tone
In `app.py`, modify the `temperature` parameter (currently 0.8):
- Lower (0.5) = more formal, consistent pitches
- Higher (0.9) = more creative, varied pitches

### Deploy to Production
For production use, consider:
- Using a proper WSGI server (Gunicorn, uWSGI)
- Hosting on Heroku, AWS, or similar
- Adding authentication if needed
- Storing API keys more securely

## File Structure

```
elevator-pitch-generator/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment file
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── LICENSE               # MIT License
├── templates/
│   └── index.html        # Web interface
└── static/
    └── style.css         # Styling
```

## License

MIT License - see LICENSE file for details

---

## 💡 Want More?

Love this tool? Want to coach your team at scale on presentation skills? Check out **[dryrunn.com](https://dryrunn.com)** — an AI-powered presentation practice platform that helps you and your team master pitches, demos, and presentations.

---

**Made with ❤️**
