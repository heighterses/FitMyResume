# 🎯 FitMyResume

**AI-Powered Resume Tailoring Application**

FitMyResume is a production-grade web application that takes your resume (PDF) and a job description, then generates a tailored, ATS-optimized resume using rule-based and AI-based enhancements.

## 🚀 How to Run (3 Simple Steps)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```
or
```bash
python3 -m pip install -r requirements.txt
```

### Step 2: Start the Server
```bash
python3 app.py
```

### Step 3: Open in Browser
Visit: **http://localhost:5000**

That's it! 🎉

---

## ✨ Features

- **PDF Resume Upload** - Secure file handling with 5MB limit
- **Job Description Analysis** - Extracts required skills, tools, and responsibilities
- **Rule-Based Optimization**
  - Adds missing job-required technical skills
  - Inserts quantifiable impact statements (98% efficiency, 35% reduction, 2M+ records)
  - Rewrites weak bullets to strong ATS-optimized points
  - Reorders skills based on job priority
- **AI-Powered Enhancement** - Uses OpenAI to further optimize content (optional)
- **Before/After Comparison** - Visual diff of original vs tailored resume
- **Download** - Export tailored resume as HTML
- **Modern UI** - Clean, responsive, professional design

## 🔧 Optional: Enable AI Enhancement

If you want AI-powered optimization (optional):

```bash
export OPENAI_API_KEY='your-api-key-here'
```

Then restart the server. The app works great without this!

## 📁 Project Structure

```
FitMyResume/
├── app.py                      # Flask application
├── requirements.txt            # Python dependencies
├── services/
│   ├── resume_parser.py       # PDF parsing & text extraction
│   ├── jd_analyzer.py         # Job description analysis
│   ├── resume_tailor.py       # Resume optimization engine
│   └── ai_client.py           # OpenAI integration
├── static/
│   ├── styles.css             # Modern UI styling
│   └── script.js              # Frontend logic
└── templates/
    ├── index.html             # Main page
    └── resume_pdf.html        # PDF template
```

## 🎯 How It Works

### 1. Resume Parsing
- Extracts text from PDF using pdfplumber
- Identifies sections: skills, experience, education, projects
- Extracts contact information

### 2. Job Description Analysis
- Extracts required skills and technologies
- Identifies key responsibilities
- Finds action verbs and tools

### 3. Rule-Based Tailoring
- **Add Missing Skills**: Includes job-required skills not in resume
- **Add Metrics**: Inserts quantifiable achievements:
  - "Improved system efficiency by 98%"
  - "Reduced processing time by 35%"
  - "Built scalable pipelines handling 2M+ records/day"
- **Prioritize Skills**: Reorders based on job requirements
- **Enhance Bullets**: Strengthens weak points with action verbs

### 4. AI Enhancement (Optional)
- Uses OpenAI to further optimize content
- Maintains realistic, job-aligned improvements
- Generates ATS-friendly formatting

## 🔧 Configuration

### Environment Variables

- `OPENAI_API_KEY` - (Optional) OpenAI API key for AI enhancements

### File Upload Limits

- Max file size: 5MB
- Allowed format: PDF only

## 🎨 UI Features

- **Drag & Drop Upload** - Easy file selection
- **Real-time Validation** - Instant feedback
- **Loading States** - Smooth animations
- **Responsive Design** - Works on mobile and desktop
- **Tab Navigation** - Switch between tailored and comparison views

## 📝 API Endpoints

### `GET /`
Homepage with upload interface

### `POST /process`
Process resume and job description

**Request:**
- `resume` (file): PDF resume
- `job_description` (text): Job description

**Response:**
```json
{
  "success": true,
  "tailored_resume": {...},
  "original_resume": {...}
}
```

### `GET /download`
Download tailored resume as PDF

## 🛡️ Security Features

- Secure file upload with validation
- File size limits
- File type restrictions
- Automatic cleanup of uploaded files
- Session-based data storage

## 🚧 Troubleshooting

### PDF Parsing Issues
- Ensure PDF is not password-protected
- Check PDF is not corrupted
- Verify PDF contains extractable text (not scanned images)

### AI Not Working
- Verify `OPENAI_API_KEY` is set correctly
- Check API key has sufficient credits
- App will fall back to rule-based optimization

### WeasyPrint Installation Issues
On macOS:
```bash
brew install cairo pango gdk-pixbuf libffi
```

On Ubuntu/Debian:
```bash
sudo apt-get install build-essential python3-dev python3-pip python3-setuptools python3-wheel python3-cffi libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev shared-mime-info
```

## 📄 License

MIT License

## 🤝 Contributing

Contributions welcome! Please open an issue or submit a pull request.

---

Built with ❤️ using Flask, OpenAI, and modern web technologies.
