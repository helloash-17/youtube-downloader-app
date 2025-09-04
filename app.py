import os
import glob
import uuid
from flask import Flask, request, render_template_string, send_file, flash, get_flashed_messages

# --- Application Setup ---
app = Flask(__name__)
app.secret_key = 'a_random_secret_key_for_your_app'
DOWNLOAD_FOLDER = "downloads"
if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

# --- Frontend with 60-Second Timed Loader ---
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>YT Downloader</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap');
        :root {
            --primary-color: #FF0000; --background-color: #f9f9f9; --container-color: #ffffff;
            --text-color: #333333; --border-color: #e0e0e0; --box-shadow: 0 10px 25px rgba(0, 0, 0, 0.08);
            --border-radius: 12px;
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Poppins', sans-serif; display: flex; justify-content: center; align-items: center; min-height: 100vh; background-color: var(--background-color); color: var(--text-color); }
        .container { width: 90%; max-width: 550px; background-color: var(--container-color); padding: 35px 40px; border-radius: var(--border-radius); box-shadow: var(--box-shadow); text-align: center; }
        .logo { display: flex; align-items: center; justify-content: center; gap: 15px; margin-bottom: 25px; }
        .logo svg { width: 50px; height: auto; fill: var(--primary-color); }
        h1 { font-size: 1.8rem; font-weight: 600; }
        .description { font-size: 1rem; color: #666; margin-bottom: 30px; }
        form { display: flex; flex-direction: column; gap: 18px; }
        .input-group { position: relative; }
        .input-group input, .input-group select { width: 100%; padding: 15px 20px; border: 1px solid var(--border-color); border-radius: var(--border-radius); font-size: 1rem; background-color: #fff; transition: border-color 0.3s; }
        .input-group input:focus, .input-group select:focus { outline: none; border-color: var(--primary-color); }
        button { padding: 15px; background: linear-gradient(135deg, var(--primary-color), #c90000); color: white; border: none; border-radius: var(--border-radius); font-size: 1.1rem; font-weight: 500; cursor: pointer; transition: transform 0.2s, box-shadow 0.3s; }
        button:hover { transform: translateY(-2px); box-shadow: 0 4px 15px rgba(255, 0, 0, 0.3); }
        .flash-messages { list-style: none; padding: 0; margin-top: 25px; text-align: left; }
        .flash-messages li { background-color: #ffebee; color: #c62828; padding: 12px 15px; border-radius: 8px; border-left: 5px solid #c62828; margin-bottom: 10px; }
        #loader-overlay { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background-color: rgba(255, 255, 255, 0.8); display: flex; flex-direction: column; justify-content: center; align-items: center; z-index: 1000; }
        #loader-overlay.hidden { display: none; }
        .spinner { width: 60px; height: 60px; border: 5px solid #f3f3f3; border-top: 5px solid var(--primary-color); border-radius: 50%; animation: spin 1s linear infinite; }
        #loader-overlay p { margin-top: 20px; font-size: 1.2rem; font-weight: 500; }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
    </style>
</head>
<body>
    <div class="container">
        <div class="logo">
            <svg viewBox="0 0 24 24"><path d="M10,15L15.19,12L10,9V15M21.56,7.17C21.69,7.64 21.78,8.27 21.78,9.07C21.78,14.44 17.4,19.33 12,19.33C6.6,19.33 2.22,14.44 2.22,9.07C2.22,8.27 2.31,7.64 2.44,7.17C2.56,6.67 2.65,5.55 2.65,5.55C2.65,5.55 4.6,4.69 6.1,4.14C7.6,3.6 9.56,3.33 12,3.33C14.44,3.33 16.4,3.6 17.9,4.14C19.4,4.69 21.35,5.55 21.35,5.55C21.35,5.55 21.44,6.67 21.56,7.17Z"></path></svg>
            <h1>YT Downloader</h1>
        </div>
        <p class="description">Convert YouTube videos to MP3 or MP4 files quickly and easily.</p>
        <form action="/download" method="post">
            <div class="input-group">
                <input type="text" name="url" placeholder="Paste YouTube Video URL here" required>
            </div>
            <div class="input-group">
                <select name="format">
                    <option value="mp3" selected>MP3 (Audio)</option>
                    <option value="mp4">MP4 (Video)</option>
                </select>
            </div>
            <button type="button" id="submit-btn">Convert & Download</button>
        </form>
        {% with messages = get_flashed_messages() %}
            {% if messages %}
                <ul class="flash-messages">
                {% for message in messages %}
                    <li>{{ message }}</li>
                {% endfor %}
                </ul>
            {% endif %}
        {% endwith %}
    </div>

    <div id="loader-overlay" class="hidden">
        <div class="spinner"></div>
        <p>Processing your request...</p>
    </div>

    <script>
        const form = document.querySelector('form');
        const button = document.getElementById('submit-btn');
        const loader = document.getElementById('loader-overlay');

        button.addEventListener('click', () => {
            if (!form.checkValidity()) {
                form.reportValidity();
                return;
            }
            
            loader.classList.remove('hidden');
            
            // **MODIFICATION: Timer is now set to 60 seconds**
            setTimeout(() => {
                if (!loader.classList.contains('hidden')) {
                    loader.classList.add('hidden');
                }
            }, 60000); // 60,000 milliseconds = 60 seconds
            
            form.submit();
        });
    </script>
</body>
</html>
"""

# --- Backend Routes (Unchanged) ---

@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route("/download", methods=["POST"])
def download():
    video_url = request.form["url"]
    file_format = request.form["format"]
    
    request_id = str(uuid.uuid4())
    temp_path = os.path.join(DOWNLOAD_FOLDER, request_id)
    os.makedirs(temp_path)

    try:
        import yt_dlp
        ydl_opts = {
            'outtmpl': os.path.join(temp_path, '%(title)s.%(ext)s'),
            'noplaylist': True,
        }

        if file_format == 'mp3':
            ydl_opts['format'] = 'bestaudio/best'
            ydl_opts['postprocessors'] = [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3', 'preferredquality': '192'}]
        else:
            ydl_opts['format'] = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=False)
            if info.get('duration', 0) > 5400:
                flash("Error: Video is longer than the 60-minute limit.")
                return render_template_string(HTML_TEMPLATE)
            
            ydl.download([video_url])

        downloaded_files = glob.glob(os.path.join(temp_path, f'*.{file_format}'))
        if not downloaded_files:
            downloaded_files = glob.glob(os.path.join(temp_path, '*'))
            if not any(f.endswith(('.mp3', '.mp4')) for f in downloaded_files):
                raise FileNotFoundError

        return send_file(downloaded_files[0], as_attachment=True)

    except FileNotFoundError:
        flash("Error: Could not retrieve the converted file. Please try a different video.")
        return render_template_string(HTML_TEMPLATE)
    except Exception as e:
        flash(f"An error occurred: {str(e)}")
        return render_template_string(HTML_TEMPLATE)

# --- Main Execution ---
if __name__ == "__main__":
    app.run(debug=True)
