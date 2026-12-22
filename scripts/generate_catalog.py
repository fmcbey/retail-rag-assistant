"""Generate synthetic fashion retail product catalog for RAG demo."""

import json
import random
from pathlib import Path

random.seed(42)

CATEGORIES = {
    "Outerwear": {
        "subcategories": ["Coats", "Jackets", "Blazers", "Vests", "Parkas"],
        "fabrics": ["Wool", "Polyester", "Nylon", "Cotton blend", "Leather", "Down-filled"],
        "care": [
            "Dry clean only. Store on padded hangers.",
            "Machine wash cold, tumble dry low. Do not bleach.",
            "Spot clean with damp cloth. Professional cleaning recommended.",
        ],
    },
    "Tops": {
        "subcategories": ["T-Shirts", "Blouses", "Sweaters", "Hoodies", "Polo Shirts", "Tank Tops"],
        "fabrics": ["Cotton", "Linen", "Silk", "Viscose", "Polyester blend", "Cashmere"],
        "care": [
            "Machine wash cold with like colors. Hang dry.",
            "Hand wash recommended. Iron on low heat.",
            "Machine wash gentle cycle. Do not wring.",
        ],
    },
    "Bottoms": {
        "subcategories": ["Jeans", "Trousers", "Shorts", "Skirts", "Joggers", "Chinos"],
        "fabrics": ["Denim", "Cotton twill", "Linen", "Polyester", "Stretch cotton", "Wool blend"],
        "care": [
            "Machine wash cold, inside out. Tumble dry low.",
            "Wash dark colors separately. Iron on medium heat.",
            "Dry clean recommended for best results.",
        ],
    },
    "Dresses": {
        "subcategories": ["Casual Dresses", "Evening Dresses", "Maxi Dresses", "Shirt Dresses", "Wrap Dresses"],
        "fabrics": ["Chiffon", "Satin", "Cotton", "Jersey", "Crepe", "Velvet"],
        "care": [
            "Hand wash cold. Lay flat to dry.",
            "Dry clean only. Store in garment bag.",
            "Machine wash delicate. Do not tumble dry.",
        ],
    },
    "Accessories": {
        "subcategories": ["Scarves", "Belts", "Hats", "Bags", "Gloves"],
        "fabrics": ["Leather", "Cotton", "Wool", "Silk", "Synthetic", "Canvas"],
        "care": [
            "Wipe clean with soft cloth. Store in dust bag.",
            "Spot clean only. Avoid prolonged sun exposure.",
            "Hand wash cold. Reshape while damp.",
        ],
    },
}

COLORS = [
    "Black", "White", "Navy", "Grey", "Beige", "Burgundy", "Olive",
    "Camel", "Cream", "Charcoal", "Khaki", "Dusty Rose", "Emerald",
    "Cobalt Blue", "Terracotta", "Mustard", "Lavender", "Coral",
    "Forest Green", "Slate Blue",
]

SIZES = {
    "Outerwear": ["XS", "S", "M", "L", "XL", "XXL"],
    "Tops": ["XS", "S", "M", "L", "XL", "XXL"],
    "Bottoms": ["28", "30", "32", "34", "36", "38", "40"],
    "Dresses": ["XS", "S", "M", "L", "XL"],
    "Accessories": ["One Size"],
}

SEASONS = ["Spring/Summer", "Fall/Winter", "All Season"]

STYLE_TAGS = [
    "casual", "formal", "streetwear", "minimalist", "classic",
    "sporty", "bohemian", "preppy", "modern", "vintage-inspired",
]

ADJECTIVES = [
    "Essential", "Classic", "Modern", "Relaxed", "Tailored", "Premium",
    "Lightweight", "Oversized", "Slim-fit", "Structured", "Soft-touch",
    "Heritage", "Urban", "Everyday", "Elevated", "Textured",
]

DESCRIPTION_TEMPLATES = [
    "A {adj} {subcat} crafted from {fabric} in a versatile {color} tone. {feature} Perfect for {occasion}.",
    "This {adj} {subcat} features {fabric} construction with a {color} finish. {feature} Ideal for {occasion}.",
    "{adj} {subcat} made from premium {fabric}. The {color} colorway pairs well with both casual and dressed-up looks. {feature}",
    "Designed for {occasion}, this {color} {subcat} combines {fabric} comfort with {adj} styling. {feature}",
]

FEATURES = [
    "Features reinforced stitching and quality hardware.",
    "Includes interior pockets and adjustable cuffs.",
    "Breathable fabric ensures all-day comfort.",
    "Water-resistant coating for unpredictable weather.",
    "Wrinkle-resistant finish for easy travel.",
    "Sustainable materials sourced from certified suppliers.",
    "Detailed with contrast topstitching.",
    "Lined interior for added warmth.",
    "Stretch fabric allows freedom of movement.",
    "Finished with branded metal buttons.",
    "Side-seam pockets for everyday convenience.",
    "Relaxed silhouette for effortless layering.",
]

OCCASIONS = [
    "weekend outings and casual get-togethers",
    "office wear and business meetings",
    "outdoor activities and travel",
    "evening events and dinner dates",
    "everyday versatility and commuting",
    "layering in transitional weather",
    "smart-casual occasions",
]


def generate_sku(category: str, index: int) -> str:
    prefix = category[:3].upper()
    return f"{prefix}-{index:04d}"


def generate_price(category: str, subcategory: str) -> float:
    base_ranges = {
        "Outerwear": (89.99, 349.99),
        "Tops": (24.99, 129.99),
        "Bottoms": (39.99, 159.99),
        "Dresses": (49.99, 249.99),
        "Accessories": (19.99, 149.99),
    }
    low, high = base_ranges[category]
    price = round(random.uniform(low, high), 2)
    if price % 1 > 0.5:
        price = int(price) + 0.99
    else:
        price = int(price) + 0.49
    return price


def generate_description(adj: str, subcat: str, fabric: str, color: str) -> str:
    template = random.choice(DESCRIPTION_TEMPLATES)
    feature = random.choice(FEATURES)
    occasion = random.choice(OCCASIONS)
    return template.format(
        adj=adj.lower(), subcat=subcat.lower(), fabric=fabric.lower(),
        color=color.lower(), feature=feature, occasion=occasion,
    )


def generate_product(index: int) -> dict:
    category = random.choice(list(CATEGORIES.keys()))
    cat_data = CATEGORIES[category]
    subcategory = random.choice(cat_data["subcategories"])
    fabric = random.choice(cat_data["fabrics"])
    color = random.choice(COLORS)
    adj = random.choice(ADJECTIVES)
    name = f"{adj} {color} {subcategory.rstrip('s') if subcategory.endswith('s') else subcategory}"
    if random.random() > 0.7:
        name = f"{color} {adj} {subcategory.rstrip('s') if subcategory.endswith('s') else subcategory}"

    return {
        "id": index,
        "sku": generate_sku(category, index),
        "name": name,
        "category": category,
        "subcategory": subcategory,
        "color": color,
        "sizes": SIZES[category],
        "price": generate_price(category, subcategory),
        "fabric": fabric,
        "care_instructions": random.choice(cat_data["care"]),
        "season": random.choice(SEASONS),
        "style_tags": random.sample(STYLE_TAGS, k=random.randint(2, 4)),
        "in_stock": random.random() > 0.15,
        "description": generate_description(adj, subcategory, fabric, color),
    }


def main():
    products = [generate_product(i + 1) for i in range(500)]

    output_path = Path(__file__).parent.parent / "data" / "catalog" / "products.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(products, f, indent=2, ensure_ascii=False)

    print(f"Generated {len(products)} products -> {output_path}")

    cats = {}
    for p in products:
        cats[p["category"]] = cats.get(p["category"], 0) + 1
    for cat, count in sorted(cats.items()):
        print(f"  {cat}: {count}")


if __name__ == "__main__":
    main()
