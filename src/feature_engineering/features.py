import pandas as pd
import re

# ----------------------------------------------------
# 1. LANDING COST / GRAND TOTAL
# ----------------------------------------------------

def add_cost_features(df):
    """
    Adds total_cost / landed cost based features.
    """
    df["grand_total_inr"] = (
        df["total_value_inr"].fillna(0) +
        df["duty_paid_inr"].fillna(0)
    )

    return df


# ----------------------------------------------------
# 2. CATEGORY + SUBCATEGORY LOGIC
# ----------------------------------------------------

CATEGORY_KEYWORDS = {
    "Electronics": ["adapter", "charger", "led", "battery", "diode", "sensor"],
    "Glass": ["glass", "borosilicate", "opalware", "jar"],
    "Steel": ["steel", "ss", "inox"],
    "Plastic": ["plastic", "poly", "polymer"],
    "Machinery": ["machine", "motor", "compressor", "pump"],
    "Wooden": ["wood", "wooden"],
    "Packaging": ["carton", "box", "pack"],
}

SUBCATEGORY_KEYWORDS = {
    "Borosilicate": ["borosilicate"],
    "Opalware": ["opal"],
    "Spoon": ["spoon"],
    "Fork": ["fork"],
    "Glass Jar": ["jar"],
    "Motor": ["motor"],
    "Pump": ["pump"]
}

def detect_keyword(text, mapping):
    """
    Generic helper to detect first matching category/subcategory.
    """
    text = str(text).lower()

    for label, keywords in mapping.items():
        for k in keywords:
            if k in text:
                return label
    return "Others"


def add_category_features(df):
    """
    Adds category and sub_category columns using HSN + goods description.
    """

    df["category"] = df.apply(
        lambda row: detect_keyword(
            f"{row.get('hsn_description', '')} {row.get('goods_description', '')}",
            CATEGORY_KEYWORDS),
        axis=1
    )

    df["sub_category"] = df.apply(
        lambda row: detect_keyword(
            f"{row.get('hsn_description', '')} {row.get('goods_description', '')}",
            SUBCATEGORY_KEYWORDS),
        axis=1
    )

    return df


# ----------------------------------------------------
# 3. MODEL NAME + MODEL NUMBER EXTRACTION
# ----------------------------------------------------

def extract_model_name(text):
    """
    Extracts alphanumeric model names like ABC-123 or M500 or X-90
    """
    if not isinstance(text, str):
        return None
    
    pattern = r"([A-Za-z]{1,}[A-Za-z0-9\-]{2,})"
    m = re.findall(pattern, text)
    return m[0] if m else None


def extract_model_number(text):
    """
    Extracts purely numeric model numbers like 500, 350, 1200, 20L, 500ML
    """
    if not isinstance(text, str):
        return None

    pattern = r"(\b\d{2,5}\b)"
    m = re.findall(pattern, text)
    return m[0] if m else None


def add_model_features(df):
    """
    Adds model_name and model_number columns.
    """
    df["model_name"] = df["goods_description"].apply(extract_model_name)
    df["model_number"] = df["goods_description"].apply(extract_model_number)

    return df


# ----------------------------------------------------
# 4. UNIT STANDARDIZATION
# ----------------------------------------------------

UNIT_MAP = {
    "nos": "pcs",
    "no": "pcs",
    "piece": "pcs",
    "pieces": "pcs",
    "pc": "pcs",
    "pcs": "pcs",
    "kg": "kg",
    "kgs": "kg",
    "g": "g",
    "gram": "g",
    "grams": "g"
}

def standardize_unit(u):
    if not isinstance(u, str):
        return u
    u = u.strip().lower()
    return UNIT_MAP.get(u, u)


def add_unit_features(df):
    df["unit_standard"] = df["unit"].apply(standardize_unit)
    return df


# ----------------------------------------------------
# 5. MAIN FUNCTION – PIPELINE ENTRY
# ----------------------------------------------------

def add_feature_engineering(df):
    """
    Main function called from main.py
    """
    df = add_cost_features(df)
    df = add_category_features(df)
    df = add_model_features(df)
    df = add_unit_features(df)

    return df
