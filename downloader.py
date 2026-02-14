import yt_dlp
import os
import uuid

def download_instagram_media(url):
    """
    Instagram videosini va audiosini yuklab oladi.
    Qaytaradi: (video_path, audio_path, error_message)
    """
    unique_id = str(uuid.uuid4())
    video_filename = f"video_{unique_id}.mp4"
    audio_filename = f"audio_{unique_id}.mp3"
    
    # Video yuklash sozlamalari
    ydl_opts_video = {
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': video_filename,
        'quiet': True,
        'no_warnings': True,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }
    if os.path.exists('cookies.txt'):
        ydl_opts_video['cookiefile'] = 'cookies.txt'
    
    # Audio yuklash sozlamalari
    ydl_opts_audio = {
        'format': 'bestaudio/best',
        'outtmpl': audio_filename.replace('.mp3', ''), # yt-dlp adds extension
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': True,
        'no_warnings': True,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }
    if os.path.exists('cookies.txt'):
        ydl_opts_audio['cookiefile'] = 'cookies.txt'
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts_video) as ydl:
            ydl.download([url])
        
        # Check if file exists (sometimes yt-dlp adds extensions or changes them)
        if not os.path.exists(video_filename):
            # Try to find the file if extension changed
            for f in os.listdir('.'):
                if f.startswith(f"video_{unique_id}"):
                    video_filename = f
                    break
        
        with yt_dlp.YoutubeDL(ydl_opts_audio) as ydl:
            ydl.download([url])
            
        if not os.path.exists(audio_filename):
            for f in os.listdir('.'):
                if f.startswith(f"audio_{unique_id}"):
                    audio_filename = f
                    break
                    
        return video_filename, audio_filename, None
    except Exception as e:
        return None, None, str(e)

def cleanup_files(*filenames):
    for filename in filenames:
        if filename and os.path.exists(filename):
            try:
                os.remove(filename)
            except:
                pass
