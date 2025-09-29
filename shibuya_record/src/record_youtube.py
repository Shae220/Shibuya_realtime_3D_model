# record_youtube.py

import subprocess
from yt_dlp import YoutubeDL

# --------- configuration ---------
YOUTUBE_URL = "https://www.youtube.com/watch?v=DBWgFXSMr-8"
LOCAL_DOWNLOAD = "shibuya_youtube.mp4"
FFMPEG_OUTPUT = "shibuya_ffmpeg.mp4"
# ----------------------

def download_youtube(url, filename):
    """use yt-dlp to download YouTube video"""
    ydl_opts = {
        'outtmpl': filename,               # local saved file name
        'format': '94',   # high definition display
        'merge_output_format': 'mp4',      # automatically merged into mp4
        'noplaylist': True                 # if the link is playlist，only download the first video
    }
    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

def ffmpeg_process(input_file, output_file):
    """use ffmpeg to transcode or package video"""
    cmd = [
        "ffmpeg",
        "-i", input_file,
        "-c:v", "copy",  # maintain the original video encoding
        "-c:a", "copy",  # maintain the original audio encoding
        output_file
    ]
    subprocess.run(cmd)

if __name__ == "__main__":
    print("Begin to download YouTube video...")
    download_youtube(YOUTUBE_URL, LOCAL_DOWNLOAD)
    print(f"Download completed: {LOCAL_DOWNLOAD}")

    print("Begin to FFmpeg transcode...")
    ffmpeg_process(LOCAL_DOWNLOAD, FFMPEG_OUTPUT)
    print(f"Video processing completed : {FFMPEG_OUTPUT}")
