import os
import requests
from dotenv import load_dotenv

load_dotenv()

class AssetSourcer:
    def __init__(self):
        self.api_key = os.getenv("PEXELS_API_KEY")
        self.base_url = "https://api.pexels.com/videos/search"
        self.headers = {
            "Authorization": self.api_key
        }

    def search_video(self, query, min_width=1280, min_duration=5):
        """
        Searches Pexels for a video matching the query.
        Returns the download URL of the best matching video.
        """
        params = {
            "query": query,
            "per_page": 5,
            "orientation": "landscape"
        }
        
        response = requests.get(self.base_url, headers=self.headers, params=params)
        if response.status_code != 200:
            print(f"Pexels API Error: {{response.status_code}} - {{response.text}}")
            return None

        data = response.json()
        videos = data.get("videos", [])
        
        for video in videos:
            if video.get("duration", 0) >= min_duration:
                # Find the best file (HD/Full HD)
                files = video.get("video_files", [])
                best_file = None
                for file in files:
                    if file.get("width", 0) >= min_width:
                        # Prefer mp4
                        if file.get("file_type") == "video/mp4":
                            best_file = file
                            break
                
                if best_file:
                    return best_file.get("link")
        
        # Fallback to first video link if no perfect match
        if videos:
            files = videos[0].get("video_files", [])
            if files:
                return files[0].get("link")

        return None

    def download_video(self, url, output_path):
        """
        Downloads a video from a URL and saves it to output_path.
        """
        response = requests.get(url, stream=True)
        if response.status_code == 200:
            with open(output_path, "wb") as f:
                for chunk in response.iter_content(chunk_size=1024):
                    if chunk:
                        f.write(chunk)
            return output_path
        return None

if __name__ == "__main__":
    # Test asset sourcer
    sourcer = AssetSourcer()
    test_query = "futuristic city"
    print(f"Searching for video: '{{test_query}}'...")
    video_url = sourcer.search_video(test_query)
    if video_url:
        print(f"Found video URL: {{video_url}}")
        test_output = "test_video.mp4"
        print(f"Downloading to {{test_output}}...")
        # sourcer.download_video(video_url, test_output) # Commented out for now to avoid actual download in test
    else:
        print("No video found.")
