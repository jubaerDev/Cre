import requests
from bs4 import BeautifulSoup

URL = "https://crex.com/cricket-live-score"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Linux; Android 11) "
        "AppleWebKit/537.36 "
        "Chrome/151.0 Mobile Safari/537.36"
    )
}

print("Connecting to CREX...")

response = requests.get(
    URL,
    headers=headers,
    timeout=30
)

print("Status:", response.status_code)
print("HTML:", len(response.text), "bytes")

if response.status_code == 200:

    soup = BeautifulSoup(response.text, "html.parser")

    cards = soup.select("li.live-card")

    print("Live cards:", len(cards))

    for i, card in enumerate(cards[:3], 1):

        teams = [
            x.get_text(" ", strip=True)
            for x in card.select(".team-name")
        ]

        scores = [
            x.get_text(" ", strip=True)
            for x in card.select(".team-score")
        ]

        print()
        print("MATCH", i)
        print("Teams:", teams)
        print("Scores:", scores)

else:
    print("❌ CREX request failed")
    print(response.text[:500])
