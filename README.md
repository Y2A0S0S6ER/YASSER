# YASSER - Arabic NLP & Text Utilities 🇲🇦

Lightweight, fast, and dependency-free Python utilities designed to simplify Arabic text preprocessing, normalization, and Natural Language Processing (NLP) workflows.

## ✨ Features
- **Diacritics Removal:** Clean Arabic text by stripping Tashkeel (harakat) accurately.
- **Character Normalization:** Standardize Alef, Yeh, and Teh Marbuta variations for consistent search and AI processing.
- **Zero External Dependencies:** Built purely using Python's standard library (`re`).

## 🚀 Quick Start

```python
from text_cleaner import clean_arabic_text
from normalizer import normalize_arabic

raw_text = "أَهْلاً وَسَهْلاً بِكُمْ فِي مَشْرُوعِ يَاسِر للإدارة والبرمجة"
cleaned = clean_arabic_text(raw_text)
normalized = normalize_arabic(cleaned)

print(normalized)
# Output: اهلا وسهلا بكم في مشروع ياسر للاداره والبرمجه
```

## 📂 Project Structure
- `text_cleaner.py` — Removes diacritics and extra whitespace.
- `normalizer.py` — Normalizes Arabic letter forms for NLP pipelines.

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
