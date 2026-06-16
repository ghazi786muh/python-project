import os

import yt_dlp
from models.tool import Tool
class VideoDownloader(Tool):
    def __init__(self):
        super().__init__("Video Downloader")

    def download_video(self):
        url = input("Enter the video URL: ")
        # playlist_choice = input("Is this a playlist? (y/n): ").lower()
        # if playlist_choice == 'y':
        #     playlist = True
        # else:
        #     playlist = False
        output_folder = "output/videos"
        os.makedirs(output_folder, exist_ok=True)
        options = {
            "outtmpl":
            f"{output_folder}/%(title)s.%(ext)s",
            "noplaylist": True
    }
        try:
            with yt_dlp.YoutubeDL(options) as downloader:
                downloader.download([url])
            print(f"Video Downloaded Successfully at {output_folder}")
        except Exception as error:
            print("Error:", error)
