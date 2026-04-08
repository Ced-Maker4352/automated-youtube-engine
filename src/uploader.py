import os
import google_auth_oauthlib.flow
import googleapiclient.discovery
import googleapiclient.errors
from googleapiclient.http import MediaFileUpload

class YouTubeUploader:
    def __init__(self, client_secrets_file="client_secrets.json"):
        self.scopes = ["https://www.googleapis.com/auth/youtube.upload"]
        self.client_secrets_file = client_secrets_file
        self.api_service_name = "youtube"
        self.api_version = "v3"
        self.youtube = None

    def authenticate(self):
        # Local server flow for the initial token generation
        flow = google_auth_oauthlib.flow.InstalledAppFlow.from_client_secrets_file(
            self.client_secrets_file, self.scopes)
        credentials = flow.run_local_server(port=0)
        self.youtube = googleapiclient.discovery.build(
            self.api_service_name, self.api_version, credentials=credentials)

    def upload_video(self, file_path, title, description, tags, category_id="27", privacy_status="private"):
        if not self.youtube:
            print("Error: Not authenticated. Call authenticate() first.")
            return None

        body = {
            "snippet": {
                "title": title,
                "description": description,
                "tags": tags,
                "categoryId": category_id
            },
            "status": {
                "privacyStatus": privacy_status
            }
        }

        # Call the API's videos().insert method to create and upload the video.
        media = MediaFileUpload(file_path, chunksize=-1, resumable=True)
        request = self.youtube.videos().insert(
            part="snippet,status",
            body=body,
            media_body=media
        )
        
        response = None
        while response is None:
            status, response = request.next_chunk()
            if status:
                print(f"Uploaded {int(status.progress() * 100)}%")

        print(f"Upload Complete! Video ID: {response.get('id')}")
        return response

    def set_thumbnail(self, video_id, file_path):
        if not self.youtube:
            print("Error: Not authenticated. Call authenticate() first.")
            return None

        request = self.youtube.thumbnails().set(
            videoId=video_id,
            media_body=MediaFileUpload(file_path)
        )
        response = request.execute()
        print(f"Thumbnail set successfully for Video ID: {video_id}")
        return response

if __name__ == "__main__":
    print("YouTubeUploader logic implemented.")
