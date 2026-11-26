import re

def clean_arabic_text(text: str) -> str:
    """Removes extra whitespace and Arabic diacritics (Tashkeel) for clean NLP processing."""
    tashkeel_pattern = re.compile(r'[\u0617-\u061A\u064B-\u0652]')
    text = re.sub(tashkeel_pattern, '', text)
    return ' '.join(text.split())

if __name__ == "__main__":
    sample = "مَرْحَباً   بِكُمْ   فِي   مَشْرُوعِ   يَاسِر"
    print(clean_arabic_text(sample))
