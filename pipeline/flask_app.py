#Image upload & Model recognition handling
import os
from flask import Flask, request, render_template
from werkzeug.utils import secure_filename
from pipeline.predict import recognize

#Upload Folder & app basic configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, template_folder=os.path.join(BASE_DIR, "templates"), static_folder=os.path.join(BASE_DIR, "static"))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "temp_storage")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
ALLOWED_EXTENSIONS = ['png', 'jpg', 'jpeg', 'heic']
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
#Checking if provided file is allowed
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

#WebApp code
@app.route('/', methods=['GET', 'POST'])
def upload_recognize():
    result = None
    if request.method == 'POST':
        if 'file' not in request.files:
            return "No file part"
        file = request.files['file']
        if file.filename == '':
            return "No selected file"
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            try:
                # Recognition
                recognized = recognize(filepath)
                result = "dog" if recognized == 1 else "cat"
            finally:
                # Cleanup (always executed)
                if os.path.exists(filepath):
                    os.remove(filepath)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)