
import os
import pandas as pd

from urllib.parse import urlparse, parse_qs
from dotenv import load_dotenv
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

load_dotenv()

api_key = os.getenv("YOUTUBE_API_KEY")

youtube = build("youtube", "v3", developerKey=api_key)


def extract_video_id(link):
    parsed = urlparse(link)
    host = parsed.hostname

    if host in ["youtu.be", "www.youtu.be"]:
        return parsed.path.strip("/")

    if host in ["youtube.com", "www.youtube.com", "m.youtube.com"]:
        return parse_qs(parsed.query).get("v", [None])[0]

    return None


with open("video_links.txt", "r", encoding="utf-8") as file:
    links = [line.strip() for line in file if line.strip()]

video_ids = []

for link in links:
    video_id = extract_video_id(link)
    if video_id and video_id not in video_ids:
        video_ids.append(video_id)

print("Videos found:", len(video_ids))

all_comments = []
seen_comment_ids = set()

def add_comment(comment, video_id, comment_type, parent_id=None):
    comment_id = comment["id"]

    if comment_id in seen_comment_ids:
        return

    seen_comment_ids.add(comment_id)

    snippet = comment["snippet"]

    all_comments.append({
        "video_id": video_id,
        "comment_id": comment["id"],
        "parent_comment_id": parent_id,
        "comment_type": comment_type,
        "author": snippet.get("authorDisplayName"),
        "text": snippet.get("textDisplay"),
        "published_at": snippet.get("publishedAt"),
        "like_count": snippet.get("likeCount", 0)
    })


for index, video_id in enumerate(video_ids, start=1):

    print(f"\nProcessing video {index}/{len(video_ids)}: {video_id}")

    try:
        next_page_token = None

        while True:
            request = youtube.commentThreads().list(
                part="snippet",
                videoId=video_id,
                maxResults=100,
                pageToken=next_page_token,
                textFormat="plainText"
            )

            response = request.execute()

            for item in response.get("items", []):
                top_comment = item["snippet"]["topLevelComment"]

                add_comment(top_comment, video_id, "top_level")

                parent_id = top_comment["id"]
                next_reply_token = None

                while True:
                    reply_request = youtube.comments().list(
                        part="snippet",
                        parentId=parent_id,
                        maxResults=100,
                        pageToken=next_reply_token,
                        textFormat="plainText"
                    )

                    reply_response = reply_request.execute()

                    for reply in reply_response.get("items", []):
                        add_comment(
                            reply,
                            video_id,
                            "reply",
                            parent_id
                        )

                    next_reply_token = reply_response.get("nextPageToken")

                    if not next_reply_token:
                        break

            next_page_token = response.get("nextPageToken")

            if not next_page_token:
                break

    except HttpError as error:
        print(f"Error with video {video_id}: {error}")


df = pd.DataFrame(all_comments)

df.to_excel("all_youtube_comments.xlsx", index=False)

print("\nExtraction completed!")
print("Videos processed:", len(video_ids))
print("Total comments and replies:", len(df))
print("Top-level comments:", len(df[df["comment_type"] == "top_level"]))
print("Replies:", len(df[df["comment_type"] == "reply"]))
print("Excel file saved: all_youtube_comments.xlsx")
