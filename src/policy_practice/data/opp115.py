"""Load OPP-115 and build paragraph- and sentence-level datasets.

- Category: paragraph -> multilabel over the 10 OPP-115 categories
- Polarity: sentence spans from "Does/Does Not" attribute
- Recipient: sentence spans from the third-party entity attribute
"""

CATEGORIES = [
    "First Party Collection/Use",
    "Third Party Sharing/Collection",
    "User Choice/Control",
    "User Access, Edit and Deletion",
    "Data Retention",
    "Data Security",
    "Policy Change",
    "Do Not Track",
    "International and Specific Audiences",
    "Other",
]


def load_raw(path: str):
    raise NotImplementedError


def build_category_dataset(raw):
    raise NotImplementedError


def build_polarity_dataset(raw):
    raise NotImplementedError


def build_recipient_dataset(raw):
    raise NotImplementedError
