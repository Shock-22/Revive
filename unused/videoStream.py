import yt_dlp

def download_last_5_minutes(url):
    # Calculate the time limit for the last 5 minutes (in seconds)
    time_limit = 5 * 60

    # Set up the yt-dlp options
    ydl_opts = {
        'format': '137',  # Use the 137 format (MP4 DASH 1920x1080)
        'outtmpl': 'live_video_last_5_minutes.%(ext)s',  # Output filename pattern
        'quiet': False,  # Set to True to suppress logs
        'noplaylist': True,  # Avoid downloading playlists
        'live_from_start': False,  # Do not download the entire live stream
        'postprocessors': [{
            'key': 'FFmpegVideoConvertor',
            'preferedformat': 'mp4',  # You can change the format if needed
        }],
        'extractor_args': {
            'youtube': {
                'live': True  # Ensure we are downloading a live stream
            }
        },
        'source_address': '0.0.0.0',  # Optional: use this if you need a specific network interface
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        # First, extract video information
        info_dict = ydl.extract_info(url, download=False)

        # Get the duration of the live stream
        duration = info_dict.get('duration', None)
        
        if duration:
            # If the stream has a duration, calculate the start time for the last 5 minutes
            start_time = max(duration - time_limit, 0)
            ydl_opts['postprocessor_args'] = ['-ss', str(start_time)]  # Set the start time for the download
            
            # Now download the last 5 minutes
            ydl_opts['outtmpl'] = 'live_video_last_5_minutes.%(ext)s'
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
        else:
            print("The provided URL does not appear to be a live video.")

# Example usage
url = 'https://www.youtube.com/watch?v=rSYkLGtkU-8'
download_last_5_minutes(url)
