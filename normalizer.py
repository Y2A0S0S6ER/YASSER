import re

def normalize_arabic(text: str) -> str:
    """Normalizes common Arabic character variations (Alef, Yeh, Teh Marbuta) for NLP tasks."""
    text = re.sub(r'[إأآا]', 'ا', text)
    text = re.sub(r'ى', 'ي', text)
    text = re.sub(r'ؤ', 'ء', text)
    text = re.sub(r'ئ', 'ء', text)
    text = re.sub(r'ة', 'ه', text)
    return text

if __name__ == "__main__":
    sample = "الإدارة الإسلامية والمسؤولية"
    print(normalize_arabic(sample))
