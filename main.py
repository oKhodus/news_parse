import requests
from bs4 import BeautifulSoup
import json
import config
from translator import translate_list


def get_news():
    r = requests.get(config.BBC)
    soup = BeautifulSoup(r.text, "xml")
    return soup.find_all("item")


def main():
    articles = []

    headers = []
    descriptions = []
    print(f"News from {config.BBC} were found ^_^")
    for item in get_news():
        headers.append(item.title.text)
        descriptions.append(item.description.text if item.description else "")
    print(
        """
1) headers were added to the list
2) descriptions were added to the list
3) starting translation of headers to UKR...
    """
    )
    headers_ukr = translate_list(headers)
    print("4) starting translation of descriptions to UKR...")
    descriptions_ukr = translate_list(descriptions)

    for i, item in enumerate(get_news()):
        article = {
            "header_en": headers[i],
            "describe_en": descriptions[i],
            "header_uk": headers_ukr[i],
            "describe_uk": descriptions_ukr[i],
            "href": item.link.text,
            "category": item.category.text if item.category else None,
            "time": item.pubDate.text,
            "source": "BBC news"
        }
        articles.append(article)
    print("5) articles were added to the main list")

    with open("news.json", "w", encoding="utf-8") as f:
        json.dump(articles, f, indent=2, ensure_ascii=False)
        print("6) json file was created")


if __name__ == "__main__":
    main()
