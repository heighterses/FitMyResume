const uploadArea = document.getElementById('uploadArea');
const resumeFile = document.getElementById('resumeFile');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');
const fileSize = document.getElementById('fileSize');
const removeFile = document.getElementById('removeFile');
const jobDescription = document.getElementById('jobDescription');
const charCount = document.getElementById('charCount');
const tailorBtn = document.getElementById('tailorBtn');
const resultSection = document.getElementById('resultSection');
const errorMessage = document.getElementById('errorMessage');
const errorText = document.getElementById('errorText');
const downloadBtn = document.getElementById('downloadBtn');

let selectedFile = null;

// Upload area interactions
uploadArea.addEventListener('click', () => resumeFile.click());

uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('drag-over');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('drag-over');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('drag-over');
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFileSelect(files[0]);
    }
});

resumeFile.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFileSelect(e.target.files[0]);
    }
});

function handleFileSelect(file) {
    if (file.type !== 'application/pdf') {
        showError('Please upload a PDF file');
        return;
    }
    
    if (file.size > 5 * 1024 * 1024) {
        showError('File size must be less than 5MB');
        return;
    }
    
    selectedFile = file;
    fileName.textContent = file.name;
    fileSize.textContent = formatFileSize(file.size);
    uploadArea.style.display = 'none';
    fileInfo.style.display = 'flex';
}

function formatFileSize(bytes) {
    if (bytes < 1024) return bytes + ' B';
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
    return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
}

removeFile.addEventListener('click', (e) => {
    e.stopPropagation();
    selectedFile = null;
    resumeFile.value = '';
    uploadArea.style.display = 'block';
    fileInfo.style.display = 'none';
});

// Character counter
jobDescription.addEventListener('input', (e) => {
    const count = e.target.value.length;
    charCount.textContent = `${count.toLocaleString()} characters`;
});

// Tailor button
tailorBtn.addEventListener('click', async () => {
    if (!selectedFile) {
        showError('Please upload your resume');
        return;
    }
    
    if (!jobDescription.value.trim()) {
        showError('Please paste the job description');
        return;
    }
    
    // Show loading state
    tailorBtn.disabled = true;
    tailorBtn.querySelector('.btn-text').style.display = 'none';
    tailorBtn.querySelector('.btn-loader').style.display = 'inline-flex';
    errorMessage.style.display = 'none';
    
    try {
        const formData = new FormData();
        formData.append('resume', selectedFile);
        formData.append('job_description', jobDescription.value);
        
        const response = await fetch('/process', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.error || 'Processing failed');
        }
        
        displayResults(data);
        
    } catch (error) {
        showError(error.message);
    } finally {
        tailorBtn.disabled = false;
        tailorBtn.querySelector('.btn-text').style.display = 'inline';
        tailorBtn.querySelector('.btn-loader').style.display = 'none';
    }
});

function displayResults(data) {
    const { tailored_resume, original_resume } = data;
    
    // Format tailored resume
    const tailoredContent = formatResume(tailored_resume);
    const originalContent = formatResume(original_resume);
    
    document.getElementById('tailoredResume').innerHTML = tailoredContent;
    document.getElementById('tailoredResumeCompare').innerHTML = tailoredContent;
    document.getElementById('originalResume').innerHTML = originalContent;
    
    resultSection.style.display = 'block';
    resultSection.scrollIntoView({ behavior: 'smooth' });
}

function formatResume(resume) {
    let html = `<div class="resume-content">`;
    
    html += `<h1 style="font-size: 24px; margin-bottom: 8px;">${resume.name}</h1>`;
    html += `<p style="color: #718096; margin-bottom: 20px;">${resume.contact.email} | ${resume.contact.phone}</p>`;
    
    if (resume.skills && resume.skills.length > 0) {
        html += `<h2 style="font-size: 18px; color: #667eea; margin-top: 20px; margin-bottom: 12px;">SKILLS</h2>`;
        html += `<div style="display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 20px;">`;
        resume.skills.forEach(skill => {
            html += `<span style="background: #e6f2ff; padding: 4px 12px; border-radius: 4px; font-size: 13px;">${skill}</span>`;
        });
        html += `</div>`;
    }
    
    if (resume.optimized_content) {
        html += `<div style="white-space: pre-wrap; line-height: 1.8;">${resume.optimized_content}</div>`;
    } else {
        if (resume.experience) {
            html += `<h2 style="font-size: 18px; color: #667eea; margin-top: 20px; margin-bottom: 12px;">EXPERIENCE</h2>`;
            html += `<div style="white-space: pre-wrap; line-height: 1.8;">${resume.experience}</div>`;
        }
        
        if (resume.projects) {
            html += `<h2 style="font-size: 18px; color: #667eea; margin-top: 20px; margin-bottom: 12px;">PROJECTS</h2>`;
            html += `<div style="white-space: pre-wrap; line-height: 1.8;">${resume.projects}</div>`;
        }
        
        if (resume.education) {
            html += `<h2 style="font-size: 18px; color: #667eea; margin-top: 20px; margin-bottom: 12px;">EDUCATION</h2>`;
            html += `<div style="white-space: pre-wrap; line-height: 1.8;">${resume.education}</div>`;
        }
    }
    
    html += `</div>`;
    return html;
}

// Tab switching
document.querySelectorAll('.tab').forEach(tab => {
    tab.addEventListener('click', () => {
        const targetTab = tab.dataset.tab;
        
        document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        
        tab.classList.add('active');
        document.getElementById(targetTab + 'Tab').classList.add('active');
    });
});

// Download button
downloadBtn.addEventListener('click', async () => {
    try {
        const response = await fetch('/download');
        
        if (!response.ok) {
            throw new Error('Download failed');
        }
        
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = 'tailored_resume.pdf';
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
        
    } catch (error) {
        showError('Failed to download PDF');
    }
});

function showError(message) {
    errorText.textContent = message;
    errorMessage.style.display = 'flex';
    setTimeout(() => {
        errorMessage.style.display = 'none';
    }, 5000);
}
