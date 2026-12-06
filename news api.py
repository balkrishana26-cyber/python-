import os
import sys
from urllib.parse import urlencode

script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path[:] = [path for path in sys.path if os.path.abspath(path or os.getcwd()) != script_dir]

from urllib.request import urlopen


query = input("What type of news are you interested in? ").strip()
api_key = os.getenv("NEWS_API_KEY")

if not query:
    raise ValueError("News topic cannot be empty")
if not api_key:
    raise RuntimeError("Set the NEWS_API_KEY environment variable")

url = "https://newsapi.org/v2/everything?" + urlencode({
    "q": query,
    "sortBy": "publishedAt",
    "apiKey": api_key,
})

with urlopen(url, timeout=10) as response:
    print(response.read().decode("utf-8"))
