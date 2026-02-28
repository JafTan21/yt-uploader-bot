import yt_dlp
from googleapiclient.http import MediaFileUpload
import os

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request

from helper import get_authenticated_service


class Uploader:
    def __init__(self, link):
        self.link = link

    def DownloadFromSource(self):
        # separate folder
        os.makedirs('videos', exist_ok=True)

        with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
            info_dict = ydl.extract_info(self.link, download=False)

        # Extract metadata
        metadata = {
            'title': info_dict.get('title', 'video'),
            'description': info_dict.get('description', ''),
            'tags': info_dict.get('tags', []),
            'upload_date': info_dict.get('upload_date', ''),
            'duration': info_dict.get('duration', 0),
            'view_count': info_dict.get('view_count', 0),
            'like_count': info_dict.get('like_count', 0),
            'thumbnail': info_dict.get('thumbnail', ''),
            'channel': info_dict.get('channel', ''),
            'channel_id': info_dict.get('channel_id', ''),
            'categories': info_dict.get('categories', []),
            'webpage_url': info_dict.get('webpage_url', ''),
        }

        # Sanitize title for filename
        safe_title = "".join(c for c in metadata['title'] if c.isalnum() or c in (
            ' ', '.', '_', '-')).rstrip()
        output_path = os.path.join('videos', f"{safe_title}.mp4")

        ydl_opts = {
            'format': 'bestvideo+bestaudio/best',
            'merge_output_format': 'mp4',
            'outtmpl': output_path,  # Set output template here
            'quiet': False,
            # 'writethumbnail': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([self.link])

        # Download thumbnail if available
        # if metadata['thumbnail']:
        #     ydl.download([metadata['thumbnail']])
        #     metadata['thumbnail_path'] = f"{safe_title}.webp"

        return output_path, metadata

    def UploadToYoutube(self,
                        file_path,
                        title="Uploaded Video",
                        description="Uploaded with Python bot",
                        categoryId="22",
                        privacyStatus="public"):
        scopes = ["https://www.googleapis.com/auth/youtube.upload"]

        youtube = get_authenticated_service(scopes)

        request_body = {
            "snippet": {
                "title": title,
                "description": description,
                "categoryId": categoryId
            },
            "status": {
                "privacyStatus": privacyStatus
            }
        }

        media = MediaFileUpload(file_path)

        response = youtube.videos().insert(
            part="snippet,status",
            body=request_body,
            media_body=media
        ).execute()

        # print(f"https://www.youtube.com/watch?v={response['id']}")

        return f"https://www.youtube.com/watch?v={response['id']}"

    async def VideoDownloadAndUpload(self):
        downloaded_file, metadata = self.DownloadFromSource()
        vid_url = self.UploadToYoutube(
            downloaded_file,
            title=metadata['title'],
            description=metadata['description'],
            privacyStatus="public"
        )
        return vid_url
