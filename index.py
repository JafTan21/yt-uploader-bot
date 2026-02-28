from Uploader import Uploader

link = input("Enter the link of the video you want to download: ")
uploader = Uploader(link)
url = uploader.VideoDownloadAndUpload()
print("Video uploaded successfully. URL: ", url)
