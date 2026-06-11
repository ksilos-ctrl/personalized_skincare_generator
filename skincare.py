"""Skincare routine generator code for COGS 18"""

import random

# Product database used by the recommendation functions.
products = [  {
        "name": "La Roche-Posay Toleriane Hydrating Gentle Face Cleanser",
        "category": "cleanser",
        "targets": ["dry", "dryness", "sensitive", "redness"]
    },
    {
        "name": "La Roche-Posay Toleriane Purifying Foaming Face Wash",
        "category": "cleanser",
        "targets": ["oily", "oiliness", "sensitive", "acne-prone"]
    },
    {
        "name": "SKIN1004 Madagascar Centella Ampoule Foam",
        "category": "cleanser",
        "targets": ["dry", "dryness", "sensitive", "redness", "acne-prone"]
    },
    {
        "name": "Haruharu Wonder Black Rice Moisture 5.5 Soft Cleansing Gel",
        "category": "cleanser",
        "targets": ["dry", "dryness", "sensitive", "normal"]
    },
    {
        "name": "Krave Beauty Matcha Hemp Hydrating Cleanser",
        "category": "cleanser",
        "targets": ["dry", "dryness", "sensitive", "redness", "normal"]
    },
    {
        "name": "SKIN1004 Madagascar Centella Poremizing Deep Cleansing Foam",
        "category": "cleanser",
        "targets": ["oily", "oiliness", "acne-prone"]
    },
    {
        "name": "ROUND LAB Soybean Cleanser",
        "category": "cleanser",
        "targets": ["dry", "dryness", "sensitive", "normal"]
    },
    {
        "name": "Naturium Niacinamide Cleansing Gelee 3%",
        "category": "cleanser",
        "targets": ["oily", "oiliness", "acne-prone"]
    },

    {
        "name": "Banila Co Clean It Zero Cleansing Balm",
        "category": "oil_cleanser",
        "targets": ["all", "normal"]
    },
    {
        "name": "Haruharu Wonder Black Rice Moisture Deep Cleansing Oil",
        "category": "oil_cleanser",
        "targets": ["dry", "dryness", "sensitive"]
    },
    {
        "name": "Beauty of Joseon Ginseng Cleansing Oil",
        "category": "oil_cleanser",
        "targets": ["normal", "dry", "dryness"]
    },
    {
        "name": "ROUND LAB Dokdo Cleansing Oil",
        "category": "oil_cleanser",
        "targets": ["sensitive", "redness", "dry", "dryness"]
    },
    {
        "name": "iUNIK Calendula Complete Cleansing Oil",
        "category": "oil_cleanser",
        "targets": ["sensitive", "redness", "acne-prone"]
    },

    {
        "name": "e.l.f. Fragrance Free Holy Hydration! Face Cream",
        "category": "moisturizer",
        "targets": ["dry", "dryness", "sensitive", "normal"]
    },
    {
        "name": "HARUHARU Wonder Black Rice 5 Ceramide Barrier Moisturizing Cream",
        "category": "moisturizer",
        "targets": ["dry", "dryness", "sensitive", "redness"]
    },
    {
        "name": "Purito SEOUL Mighty Bamboo Panthenol Cream",
        "category": "moisturizer",
        "targets": ["oily", "oiliness", "sensitive", "acne-prone"]
    },
    {
        "name": "Purito SEOUL Hydro Wave Deep Sea Cream",
        "category": "moisturizer",
        "targets": ["oily", "oiliness", "normal"]
    },
    {
        "name": "AESTURA Ato Barrier 365 Cream",
        "category": "moisturizer",
        "targets": ["dry", "dryness", "sensitive", "redness"]
    },
    {
        "name": "AXIS-Y Dark Spot Correcting Glow Cream",
        "category": "moisturizer",
        "targets": ["normal", "acne-prone", "redness"]
    },
    {
        "name": "Good Molecules Lightweight Daily Moisturizer",
        "category": "moisturizer",
        "targets": ["oily", "oiliness", "normal", "acne-prone"]
    },

    {
        "name": "SKIN1004 Madagascar Centella Hyalu-Cica Water-Fit Sun Serum",
        "category": "sunscreen",
        "targets": ["dry", "dryness", "sensitive", "acne-prone"]
    },
    {
        "name": "HARUHARU Wonder Black Rice Moisture Airyfit Sunscreen",
        "category": "sunscreen",
        "targets": ["oily", "oiliness", "sensitive", "acne-prone"]
    },
    {
        "name": "Krave Beauty Beet The Sun SPF 40",
        "category": "sunscreen",
        "targets": ["all", "normal", "sensitive"]
    },
    {
        "name": "AXIS-Y Complete No-Stress Physical Sunscreen",
        "category": "sunscreen",
        "targets": ["sensitive", "redness", "acne-prone"]
    },
    {
        "name": "SOMEBYMI V10 Hyal Air Fit Sunscreen",
        "category": "sunscreen",
        "targets": ["all", "normal", "oily", "oiliness"]
    },

    {
        "name": "Good Molecules Overnight Exfoliating Treatment",
        "category": "serum",
        "targets": ["oiliness", "acne-prone"]
    },
    {
        "name": "medicube PDRN Pink Niacinamide Milky Toner",
        "category": "serum",
        "targets": ["dry", "dryness", "oily", "oiliness", "acne-prone"]
    },
    {
        "name": "Krave Beauty Great Barrier Relief",
        "category": "serum",
        "targets": ["dry", "dryness", "sensitive", "redness"]
    },
    {
        "name": "Krave Beauty Kale-Lalu-yAHA",
        "category": "serum",
        "targets": ["oiliness", "acne-prone"]
    },
    {
        "name": "Beauty of Joseon Glow Deep Serum: Rice + Alpha Arbutin",
        "category": "serum",
        "targets": ["normal", "dry", "dryness"]
    },
    {
        "name": "Dr. Althea Vitamin C Boosting Serum",
        "category": "serum",
        "targets": ["normal", "dryness"]
    },
    {
        "name": "SKIN1004 Madagascar Centella Tone Brightening Capsule Ampoule",
        "category": "serum",
        "targets": ["sensitive", "redness", "normal"]
    },
    {
        "name": "Haruharu Wonder Black Rice Probiotics Barrier Essence",
        "category": "serum",
        "targets": ["dry", "dryness", "sensitive", "redness"]
    },
    {
        "name": "Beauty of Joseon Calming Serum Jumbo",
        "category": "serum",
        "targets": ["sensitive", "redness", "acne-prone"]
    },
    {
        "name": "Naturium Niacinamide Serum 12% Plus Zinc 2%",
        "category": "serum",
        "targets": ["oily", "oiliness", "acne-prone"]
    },
    {
        "name": "The INKEY List Hyaluronic Acid Hydrating Face Serum",
        "category": "serum",
        "targets": ["dry", "dryness", "normal"]
    },
    {
        "name": "The INKEY List Succinic Acid Acne Treatment",
        "category": "serum",
        "targets": ["acne-prone", "oiliness"]
    }
]
              


def score_product(product, profile):
    """
    Calculate how well a product matches the user's skincare profile.

    Parameters
    ----------
    product : dict
        A product dictionary from the product database.
    profile : dict
        A dictionary containing the user's skin type, concerns,
        sensitivity, makeup habits, and routine level.

    Returns
    -------
    int
        The number of matches between the product and the user's profile.
    """

    score = 0

    if "all" in product["targets"]:
        score += 1

    if profile["skin_type"] in product["targets"]:
        score += 1

    if profile["sensitive"] and "sensitive" in product["targets"]:
        score += 1

    for concern in profile["concerns"]:
        if concern in product["targets"]:
            score += 1

    return score


def recommend_product(category, profile):
    """
    Recommend one product from a category based on the user's profile.

    Parameters
    ----------
    category : str
        The product category, such as 'cleanser', 'moisturizer',
        'sunscreen', 'serum', or 'oil_cleanser'.
    profile : dict
        The user's skincare profile.

    Returns
    -------
    dict
        A recommended product dictionary.
    """

    matching_products = []
    
    for product in products:
        if product["category"] == category:
            matching_products.append(product)

    best_score = -1
    best_products = []

    for product in matching_products:
        score = score_product(product, profile)

        if score > best_score:
            best_score = score
            best_products = [product]
        elif score == best_score:
            best_products.append(product)

    # Randomly choose between products that are equally good matches.
    return random.choice(best_products)


def build_routine(profile):
    """
    Build a morning and night skincare routine based on the user's profile.

    Parameters
    ----------
    profile : dict
        The user's skincare profile.

    Returns
    -------
    dict
        A dictionary containing morning and night routines.
    """

    routine = {
        "morning": [],
        "night": []
    }

    # Everyone gets the basic morning routine.
    routine["morning"].append(recommend_product("cleanser", profile))
    routine["morning"].append(recommend_product("moisturizer", profile))
    routine["morning"].append(recommend_product("sunscreen", profile))

    # Makeup users get an oil cleanser before their regular cleanser.
    if profile["wears_makeup"]:
        routine["night"].append(recommend_product("oil_cleanser", profile))

    routine["night"].append(recommend_product("cleanser", profile))

    # Advanced routines include a targeted night serum.
    if profile["routine_level"] == "advanced":
        routine["night"].append(recommend_product("serum", profile))

    routine["night"].append(recommend_product("moisturizer", profile))

    return routine


def display_routine(profile, routine):
    """
    Display the user's skincare routine in a readable format.

    Parameters
    ----------
    profile : dict
        The user's skincare profile.
    routine : dict
        The routine created by build_routine().

    Returns
    -------
    None
    """

    print(f"Curated Skincare Routine for {profile['name']} 🌟✨")
    print()

    print("Morning Routine:")
    for index, product in enumerate(routine["morning"], start=1):
        print(f"{index}. {product['name']}")

    print()

    print("Night Routine:")
    for index, product in enumerate(routine["night"], start=1):
        print(f"{index}. {product['name']}")

    print()
    print("Personalized Skincare Tip:")
    print(recommend_tip(profile))


def recommend_tip(profile):
    """
    Generate a personalized skincare tip based on the user's profile.

    Parameters
    ----------
    profile : dict
        The user's skincare profile containing information about
        skin type, concerns, sensitivity, makeup habits,
        and routine preferences.

    Returns
    -------
    str
        A personalized skincare tip.
    """

    if profile["sensitive"]:
        return (
            "Introduce new products slowly and patch test them before "
            "using them regularly."
        )

    if profile["wears_makeup"]:
        return (
            "Double cleansing can help effectively remove makeup, "
            "sunscreen, and other impurities."
        )

    if "acne-prone" in profile["concerns"]:
        return (
            "Avoid picking at blemishes, as this can increase irritation "
            "and lead to scarring."
        )

    if "redness" in profile["concerns"]:
        return (
            "Soothing ingredients such as centella asiatica and panthenol "
            "may help calm visible redness."
        )
        
    if "dryness" in profile["concerns"]:
        return (
            "Look for hydrating products with ingredients like glycerin, "
            "hyaluronic acid, or ceramides."
        )

    if "oiliness" in profile["concerns"]:
        return (
            "Lightweight products can help support oily skin without "
            "feeling too heavy."
        )

    return (
        "Consistency is one of the most important parts of a skincare "
        "routine. Results often take several weeks to appear."
    )


def get_user_profile():
    """
    Ask the user questions and create a skincare profile.

    Returns
    -------
    dict
        A dictionary containing the user's name, skin type, concerns,
        sensitivity, makeup habits, and desired routine level.
    """

    name = input("What is your name? ")

    skin_type = input(
        "What is your skin type? Choose dry, oily, combination, or normal: "
    ).lower()

    sensitive_answer = input("Do you have sensitive skin? yes or no: ").lower()
    sensitive = sensitive_answer == "yes"

    acne_answer = input("Are you acne-prone? yes or no: ").lower()

    concerns = []

    if acne_answer == "yes":
        concerns.append("acne-prone")

    concern_answer = input(
        "Do you have another concern? Choose dryness, redness, oiliness or none: "
    ).lower()

    if concern_answer != "none":
        concerns.append(concern_answer)

    makeup_answer = input("Do you wear makeup often? yes or no: ").lower()
    wears_makeup = makeup_answer == "yes"

    routine_level = input("Do you want a minimal or advanced routine? ").lower()

    profile = {
        "name": name,
        "skin_type": skin_type,
        "concerns": concerns,
        "sensitive": sensitive,
        "wears_makeup": wears_makeup,
        "routine_level": routine_level
    }

    return profile

