from flask import Flask, render_template, request, jsonify, session, send_file
from werkzeug.utils import secure_filename
import os
import secrets
from services.resume_parser import ResumeParser
from services.jd_analyzer import JDAnalyzer
from services.resume_tailor import ResumeTailor
from services.ai_client import AIClient
import io

# Try to import WeasyPrint, but make it optional
try:
    from weasyprint import HTML
    WEASYPRINT_AVAILABLE = True
except (ImportError, OSError):
    WEASYPRINT_AVAILABLE = False
    print("WeasyPrint not available - PDF download will use HTML fallback")

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB max
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['ALLOWED_EXTENSIONS'] = {'pdf'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    try:
        # Validate inputs
        if 'resume' not in request.files:
            return jsonify({'error': 'No resume file uploaded'}), 400
        
        file = request.files['resume']
        job_description = request.form.get('job_description', '').strip()
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not job_description:
            return jsonify({'error': 'Job description is required'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only PDF files are allowed'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Process resume
        parser = ResumeParser()
        resume_data = parser.parse(filepath)
        
        # Analyze job description
        analyzer = JDAnalyzer()
        jd_data = analyzer.analyze(job_description)
        
        # Tailor resume
        tailor = ResumeTailor()
        tailored_resume = tailor.tailor(resume_data, jd_data)
        
        # Store in session
        session['original_resume'] = resume_data
        session['tailored_resume'] = tailored_resume
        session['job_description'] = job_description
        
        # Clean up uploaded file
        os.remove(filepath)
        
        return jsonify({
            'success': True,
            'tailored_resume': tailored_resume,
            'original_resume': resume_data
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download')
def download():
    try:
        tailored_resume = session.get('tailored_resume')
        if not tailored_resume:
            return jsonify({'error': 'No resume data found'}), 404
        
        # Generate HTML for PDF
        html_content = render_template('resume_pdf.html', resume=tailored_resume)
        
        if WEASYPRINT_AVAILABLE:
            # Convert to PDF using WeasyPrint
            pdf = HTML(string=html_content).write_pdf()
            
            return send_file(
                io.BytesIO(pdf),
                mimetype='application/pdf',
                as_attachment=True,
                download_name='tailored_resume.pdf'
            )
        else:
            # Fallback: return HTML file
            return send_file(
                io.BytesIO(html_content.encode('utf-8')),
                mimetype='text/html',
                as_attachment=True,
                download_name='tailored_resume.html'
            )
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
