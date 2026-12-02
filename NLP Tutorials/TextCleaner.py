import re
import string
import html
import unicodedata

import emoji
import contractions

from bs4 import BeautifulSoup


class TextCleaner:

    def __init__(self, slang_dict=None):

        self.slang_dict = slang_dict or {
            "u": "you",
            "ur": "your",
            "btw": "by the way",
            "omg": "oh my god",
            "gr8": "great",
            "lol": "laughing out loud",
            "idk": "i do not know",
            "asap": "as soon as possible",
            "thx": "thanks",
            "pls": "please"
        }

    # 1. Handle missing or invalid text
    def handle_missing_text(self, text):

        if not isinstance(text, str):
            return ""

        return text

    # 2. Unicode normalization
    def normalize_unicode(self, text):

        return unicodedata.normalize("NFKC", text)

    # 3. Remove HTML tags
    def remove_html(self, text):

        return BeautifulSoup(
            text,
            "html.parser"
        ).get_text(separator=" ")

    # 4. Decode HTML entities
    def decode_html_entities(self, text):

        return html.unescape(text)

    # 5. Convert to lowercase
    def lowercase(self, text):

        return text.casefold()

    # 6. Remove URLs
    def remove_urls(self, text):

        return re.sub(
            r'https?://\S+|www\.\S+',
            '',
            text,
            flags=re.IGNORECASE
        )

    # 7. Remove email addresses
    def remove_emails(self, text):

        return re.sub(
            r'\b[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}\b',
            '',
            text
        )

    # 8. Remove social media mentions
    def remove_mentions(self, text):

        return re.sub(
            r'(?<!\w)@\w+',
            '',
            text
        )

    # 9. Process hashtags
    def process_hashtags(self, text):

        return re.sub(
            r'(?<!\w)#(\w+)',
            r'\1',
            text
        )

    # 10. Handle emoticons
    def handle_emoticons(self, text):

        happy_patterns = [
            r'[:;=8][\-o\*]?[)\]dD]'
        ]

        sad_patterns = [
            r'[:;=8][\-o\*]?[(\[]'
        ]

        for pattern in happy_patterns:

            text = re.sub(
                pattern,
                ' happy ',
                text
            )

        for pattern in sad_patterns:

            text = re.sub(
                pattern,
                ' sad ',
                text
            )

        return text

    # 11. Handle emojis
    def handle_emojis(self, text, replace=""):

        return emoji.replace_emoji(
            text,
            replace=replace
        )

    # 12. Remove image placeholders
    def remove_image_placeholders(self, text):

        return re.sub(
            r'\[(?:image|photo|img)\]',
            '',
            text,
            flags=re.IGNORECASE
        )

    # 13. Expand contractions
    def expand_contractions(self, text):

        return contractions.fix(text)

    # 14. Normalize slang
    def normalize_slang(self, text):

        if not self.slang_dict:
            return text

        pattern = re.compile(
            r'\b(' + '|'.join(
                re.escape(word)
                for word in self.slang_dict.keys()
            ) + r')\b',
            flags=re.IGNORECASE
        )

        def replace_word(match):

            word = match.group(0)

            replacement = self.slang_dict.get(
                word.lower(),
                word
            )

            if word.isupper():
                return replacement.upper()

            if word[0].isupper():
                return replacement.capitalize()

            return replacement

        return pattern.sub(
            replace_word,
            text
        )

    # 15. Normalize repeated characters
    def normalize_repeated_chars(self, text):

        return re.sub(
            r'(.)\1{2,}',
            r'\1\1',
            text
        )

    # 16. Remove numbers
    def remove_numbers(self, text):

        return re.sub(
            r'\d+',
            '',
            text
        )

    # 17. Remove punctuation
    def remove_punctuation(self, text):

        return ''.join(
            char for char in text
            if unicodedata.category(char)[0] != 'P'
        )

    # 18. Remove Unicode symbols
    def remove_symbols(self, text):

        return ''.join(
            char for char in text
            if unicodedata.category(char)[0] != 'S'
        )

    # 19. Normalize whitespace
    def normalize_whitespace(self, text):

        return re.sub(
            r'\s+',
            ' ',
            text
        ).strip()

    # Master pipeline
    def clean_text(self, text, methods=None):

        text = self.handle_missing_text(text)

        if not text:
            return ""

        # Default cleaning pipeline
        if methods is None:

            methods = [
                'normalize_unicode',
                'remove_html',
                'decode_html_entities',
                'lowercase',
                'remove_urls',
                'remove_emails',
                'remove_mentions',
                'process_hashtags',
                'handle_emoticons',
                'handle_emojis',
                'remove_image_placeholders',
                'expand_contractions',
                'normalize_slang',
                'normalize_repeated_chars',
                'remove_numbers',
                'remove_punctuation',
                'remove_symbols',
                'normalize_whitespace'
            ]

        # Apply selected methods in sequence
        for method_name in methods:

            method = getattr(
                self,
                method_name
            )

            text = method(text)

        return text

    # Display available cleaning methods
    def show_methods(self):

        methods_info = {
            "normalize_unicode": "Normalize Unicode characters using NFKC.",
            "remove_html": "Remove HTML tags from text.",
            "decode_html_entities": "Convert HTML entities into normal characters.",
            "lowercase": "Convert text into lowercase.",
            "remove_urls": "Remove URLs and web links.",
            "remove_emails": "Remove email addresses.",
            "remove_mentions": "Remove social media mentions such as @user.",
            "process_hashtags": "Remove # while retaining hashtag words.",
            "handle_emoticons": "Convert common emoticons into sentiment words.",
            "handle_emojis": "Remove or replace emojis.",
            "remove_image_placeholders": "Remove placeholders such as [image] or [photo].",
            "expand_contractions": "Expand contractions such as don't into do not.",
            "normalize_slang": "Convert slang into standard words.",
            "normalize_repeated_chars": "Reduce excessive repeated characters.",
            "remove_numbers": "Remove numeric characters.",
            "remove_punctuation": "Remove Unicode punctuation characters.",
            "remove_symbols": "Remove Unicode symbols.",
            "normalize_whitespace": "Remove extra spaces and normalize whitespace.",
            "handle_missing_text": "Handle None, NaN and non-string inputs.",
            "clean_text": "Apply multiple cleaning methods in sequence."
        }

        default_methods = [
            'normalize_unicode',
            'remove_html',
            'decode_html_entities',
            'lowercase',
            'remove_urls',
            'remove_emails',
            'remove_mentions',
            'process_hashtags',
            'handle_emoticons',
            'handle_emojis',
            'remove_image_placeholders',
            'expand_contractions',
            'normalize_slang',
            'normalize_repeated_chars',
            'remove_numbers',
            'remove_punctuation',
            'remove_symbols',
            'normalize_whitespace'
        ]

        print("=" * 100)
        print("AVAILABLE TEXT CLEANING METHODS")
        print("=" * 100)

        for method_name, description in methods_info.items():

            if method_name in default_methods:
                status = "[DEFAULT PIPELINE]"

            elif method_name == "handle_missing_text":
                status = "[AUTOMATIC]"

            elif method_name == "clean_text":
                status = "[MASTER METHOD]"

            else:
                status = "[OPTIONAL]"

            print(f"\nMethod: {method_name}")
            print(f"Purpose: {description}")
            print(f"Status: {status}")

        print("\n" + "=" * 100)