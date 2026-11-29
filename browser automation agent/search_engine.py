
import os
from dotenv import load_dotenv
from tavily import TavilyClient

# Load API key
load_dotenv()

api_key = os.getenv("TAVILY_API_KEY")

if not api_key:
    raise ValueError("Tavily API key not found in .env file!")

# Connect to Tavily
client = TavilyClient(api_key=api_key)


def search_web(query):

    print("\nSearching the latest information...")

    response = client.search(
        query=query,
        topic="news",
        search_depth="advanced",
        max_results=5,
        include_answer=False
    )

    results = response.get("results", [])

    print("\nSearch completed!")

    return results


if __name__ == "__main__":

    results = search_web("Latest developments in artificial intelligence")

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")

        print("Title:", result.get("title"))
        print("URL:", result.get("url"))
        print("Published Date:", result.get("published_date", "Not available"))
        print("Content:", result.get("content"))
