import yt_dlp

url = 'https://www.youtube.com/shorts/IBzv2smhnyo'  # Replace with your video URL

options = {
    'format': 'bestvideo+bestaudio/best',  # Prefer high-quality video+audio combo
    'merge_output_format': 'mp4',          # Output format (merged)
    'outtmpl': './%(title)s.%(ext)s',      # Save to current folder
}

try:
    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])
    print("✅ Download complete with audio!")
except Exception as e:
    print("❌ Error:", e)
