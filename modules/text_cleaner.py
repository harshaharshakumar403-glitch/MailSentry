from bs4 import BeautifulSoup
import re

def clean_text(text):
    soup = BeautifulSoup(text, "html.parser")
    text = soup.get_text()

    text = re.sub(r"\s+", " ", text)

    return text.strip()