from langchain_community.document_loaders import YoutubeLoader

url = "https://www.youtube.com/watch?v=mwN75EiGfCE"

try:
    loader = YoutubeLoader.from_youtube_url(url, add_video_info=False, language=["en", "hi", "en-US", "es", "fr", "de", "ru", "zh", "ja", "ko", "ar"])
    docs = loader.load()
    print("Success! Transcript length:", len(docs[0].page_content))
    print(docs[0].page_content[:100])
except Exception as e:
    print("Error:", type(e))
    import traceback
    traceback.print_exc()
