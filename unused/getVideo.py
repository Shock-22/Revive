import yt_dlp
import os

def get_video(url, output_path=None):
    """
    Downloads a YouTube video in MP4 format.

    Args:
        url (str): The YouTube video URL.
        output_path (str): Directory to save the downloaded file. Defaults to user's Downloads folder.
    """
    # Set the output directory
    if output_path is None:
        output_path = os.path.join(os.path.expanduser("~"), "Downloads")

    # Define download options for video
    ydl_opts = {
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'format': 'bestvideo[height<=720]',
        'merge_output_format': 'mp4',
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
        'ffmpeg_location': r'C:/Users/svish/OneDrive/Documents/sih/data/ffmpeg/bin',  # Update as needed
    }

    # Download the video
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("Download complete!")
    except Exception as e:
        print(f"An error occurred: {e}")

import yt_dlp
import os

def download_youtube_video(url, output_path='C:/Users/svish/OneDrive/Documents/sih/data/videos'):
    """
    Downloads a YouTube video in MP4 format.

    Args:
        url (str): The YouTube video URL.
        output_path (str): Directory to save the downloaded file. Defaults to user's Downloads folder.
    """
    # Set the output directory
    if output_path is None:
        output_path = os.path.join(os.path.expanduser("~"), "Downloads")

    # Define download options for video
    ydl_opts = {
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'format': 'bestvideo[height<=720]',
        'merge_output_format': 'mp4',
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
        'ffmpeg_location': r'C:/Users/svish/OneDrive/Documents/sih/data/ffmpeg/bin',  # Update as needed
    }

    # Download the video
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("Download complete!")
    except Exception as e:
        print(f"An error occurred: {e}")

import yt_dlp
import os

def download_youtube_video(url, output_path=None):
    """
    Downloads a YouTube video in MP4 format.

    Args:
        url (str): The YouTube video URL.
        output_path (str): Directory to save the downloaded file. Defaults to user's Downloads folder.
    """
    # Set the output directory
    if output_path is None:
        output_path = os.path.join(os.path.expanduser("~"), "Downloads")

    # Define download options for video
    ydl_opts = {
        'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
        'format': 'bestvideo[height<=720]',
        'merge_output_format': 'mp4',
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',
        }],
        'ffmpeg_location': r'C:/Users/svish/OneDrive/Documents/sih/data/ffmpeg/bin',  # Update as needed
    }

    # Download the video
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("Download complete!")
    except Exception as e:
        print(f"An error occurred: {e}")


get_video('https://www.youtube.com/watch?v=bFGnLIjbxV4')
