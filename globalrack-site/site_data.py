# ============================================================
# site_data.py
# ALL editable content for the website lives in this one file.
# Change company name, phone, categories, specs, etc. here,
# then re-run:  python3 build_site.py
# ============================================================

COMPANY = {
    "name": "GlobalRack Industries",          # <-- change to the real client business name
    "tagline": "MS Rack Manufacturers & Suppliers",
    "phone_display": "+91 96435 72706",       # <-- change to client's real number
    "phone_raw": "919643572706",               # digits only, used for tel: and wa.me links
    "email": "sales@theglobalrack.com",        # <-- change to client's real email
    "address": "Delhi, India — PAN India Supply",
    "years_experience": "10+",
    "clients_served": "500+",
    "varieties": "50+",
}

# Height/unit options the client asked for (in feet), used on every product page
HEIGHT_OPTIONS_FT = [6, 7, 8, 10]

# Material is MS (Mild Steel) everywhere — client specifically said NOT stainless steel
MATERIAL = "MS (Mild Steel) with anti-corrosive powder coating"

# ------------------------------------------------------------
# Product categories. "images" = how many placeholder images to
# generate for that category (filenames auto-created as
# <slug>-1.jpg, <slug>-2.jpg ...). Replace these files later with
# real HD photos using the exact same filenames.
# ------------------------------------------------------------
CATEGORIES = [
    {
        "slug": "supermarket-display-racks",
        "name": "Supermarket Display Racks",
        "icon": "🏬",
        "featured": True,
        "tagline": "Wall-end, gondola & island racks built for retail merchandising",
        "description": (
            "Our supermarket display racks are engineered for maximum shelf visibility and "
            "product rotation in hypermarkets, kirana stores and retail chains. Available as "
            "wall-mounted units, centre gondola runs, and end-cap islands, every rack is built "
            "in MS sheet with adjustable shelving so you can reconfigure a store layout in minutes."
        ),
        "features": [
            "Adjustable shelf heights on peg/slot system",
            "Wall-end, gondola & island configurations",
            "Heavy-gauge MS sheet, powder coated finish",
            "Optional side wings & header/signage panel",
            "Custom width to fit any aisle",
        ],
        "images": 4,
    },
    {
        "slug": "heavy-duty-racks",
        "name": "Heavy Duty Racks",
        "icon": "🏗️",
        "tagline": "Pallet-grade racks engineered for high load capacity storage",
        "description": (
            "Built for warehouses and godowns that need serious load-bearing storage. Our heavy "
            "duty racks use thick MS angle and box-section uprights, rated for pallet and bulk-carton "
            "storage, with beam levels adjustable to your ceiling height and load spread."
        ),
        "features": [
            "High load-bearing MS box/angle uprights",
            "Adjustable beam levels every 50mm",
            "Bolted or boltless (slotted) assembly",
            "Forklift & pallet compatible",
            "Optional safety locking pins",
        ],
        "images": 4,
    },
    {
        "slug": "medium-duty-racks",
        "name": "Medium Duty Racks",
        "icon": "📦",
        "tagline": "Versatile racks for godowns, stores & bulk retail storage",
        "description": (
            "A middle-weight storage solution for stockrooms, back-of-store areas and small "
            "godowns — strong enough for cartons and stacked stock, easy to reconfigure as your "
            "inventory changes."
        ),
        "features": [
            "MS angle frame, bolted construction",
            "Adjustable shelf/beam spacing",
            "Ideal for cartons, sacks & bins",
            "Easy to dismantle & relocate",
        ],
        "images": 4,
    },
    {
        "slug": "slotted-angle-racks",
        "name": "Slotted Angle Racks",
        "icon": "🔩",
        "tagline": "Adjustable, boltable angle racks for offices, godowns & stores",
        "description": (
            "Our classic slotted-angle system bolts together without welding on site, so racks "
            "can be assembled, resized, and moved with basic tools. A flexible option for offices, "
            "record rooms, godowns and stores."
        ),
        "features": [
            "No welding required — nut/bolt assembly",
            "Fully adjustable shelf spacing",
            "MS slotted angle, powder coated",
            "Can be extended or reduced anytime",
        ],
        "images": 4,
    },
    {
        "slug": "trolley-basket",
        "name": "Trolley Baskets",
        "icon": "🛒",
        "tagline": "Durable MS shopping trolleys with smooth-glide wheels",
        "description": (
            "Shopping trolleys and hand baskets built on an MS wire frame with a durable finish, "
            "smooth-rolling castor wheels, and a comfortable push handle — made for daily heavy use "
            "on supermarket floors."
        ),
        "features": [
            "MS wire basket, smooth weld finish",
            "Heavy-duty swivel castor wheels",
            "Stack/nest design to save floor space",
            "Available in multiple basket sizes",
        ],
        "images": 3,
    },
    {
        "slug": "kitchen-racks",
        "name": "Kitchen Racks",
        "icon": "🍳",
        "tagline": "Hygienic racks for kitchen utensils, vessels & storage",
        "description": (
            "Storage racks designed for commercial and cloud kitchens — easy to wipe down, corrosion "
            "resistant, and shaped to hold vessels, trays and utensils in a working kitchen without "
            "taking up unnecessary floor space."
        ),
        "features": [
            "Easy-clean MS construction",
            "Perforated / wire shelf options",
            "Wall-mounted or free-standing",
            "Custom sizing for kitchen layout",
        ],
        "images": 3,
    },
    {
        "slug": "cash-counter",
        "name": "Cash Counter",
        "icon": "💳",
        "tagline": "Stylish billing counters with built-in storage",
        "description": (
            "Retail billing counters built to anchor your store's checkout zone — a clean front "
            "facade, under-counter storage for bags and stationery, and a durable top surface for "
            "daily billing traffic."
        ),
        "features": [
            "MS frame with laminate/steel top",
            "Under-counter storage drawers/shelf",
            "Cash drawer & POS-ready surface",
            "Custom branding panel on the front face",
        ],
        "images": 3,
    },
    {
        "slug": "dumpbin",
        "name": "Dumpbin",
        "icon": "🧺",
        "tagline": "Open promotional bins for fast-moving & bulk display items",
        "description": (
            "Dumpbins are the go-to fixture for promotional and clearance merchandising — an open "
            "MS bin that lets shoppers dig in, perfect for fast-moving or bulk-packed items near "
            "the store entrance or checkout."
        ),
        "features": [
            "Open-top MS bin, powder coated",
            "Castor wheels for easy repositioning",
            "Optional header card/signage clip",
            "Multiple size options",
        ],
        "images": 3,
    },
    {
        "slug": "broom-stand",
        "name": "Broom Stand",
        "icon": "🧹",
        "tagline": "Vertical display stands for brooms, mops & household cleaners",
        "description": (
            "A dedicated vertical display for brooms, mops, and cleaning tools — keeps a fast-selling "
            "category tidy, upright, and easy to browse instead of piled in a corner."
        ),
        "features": [
            "MS rod/wire vertical slots",
            "Free-standing, floor-mounted base",
            "Space-saving footprint",
            "Powder coated finish",
        ],
        "images": 3,
    },
    {
        "slug": "chips-racks",
        "name": "Chips Racks",
        "icon": "🍟",
        "tagline": "Multi-hook hanging display racks for chips & snack pouches",
        "description": (
            "A hook-style hanging display for chips, namkeen and snack pouches — built to maximise "
            "the number of SKUs visible in a small footprint near billing counters and store entries."
        ),
        "features": [
            "Multi-row MS hook rack",
            "Counter-top or free-standing versions",
            "High SKU density in small footprint",
            "Rotates easily for restocking",
        ],
        "images": 3,
    },
    {
        "slug": "alligator-bin",
        "name": "Alligator Bin",
        "icon": "🦎",
        "tagline": "Open bins with alligator rim for grains, candy & loose goods",
        "description": (
            "Alligator bins feature a distinctive scooped rim for easy scooping of grains, candy, "
            "dry fruits and other loose/bulk goods — a supermarket staple for self-serve bulk sections."
        ),
        "features": [
            "Signature alligator-mouth scoop rim",
            "MS construction, food-safe coating",
            "Stackable / modular bin sizes",
            "Easy-clean interior surface",
        ],
        "images": 3,
    },
    {
        "slug": "rice-storage-bin",
        "name": "Rice Storage Bin",
        "icon": "🍚",
        "tagline": "Hygienic gravity-flow bins for rice, dal & grains in bulk",
        "description": (
            "Gravity-flow storage bins for rice, dal, atta and other grains sold loose in bulk — a "
            "sloped internal chute keeps stock moving forward and makes daily dispensing simple "
            "and hygienic."
        ),
        "features": [
            "Gravity-flow sloped MS chute",
            "Hinged lid, dust-proof design",
            "Front dispensing flap/tray",
            "Multiple capacity options",
        ],
        "images": 3,
    },
    {
        "slug": "wooden-racks",
        "name": "Wooden Racks",
        "icon": "🪵",
        "tagline": "Elegant wooden display racks for boutique stores & cafes",
        "description": (
            "For stores that want a warmer, boutique look — our wooden display racks bring a "
            "premium finish to cafes, gift stores and specialty retail, while still being built to "
            "commercial-use durability standards."
        ),
        "features": [
            "Solid wood / engineered wood panels",
            "Polished or matte finish options",
            "Custom sizing to fit boutique layouts",
            "Combination wood + MS frame available",
        ],
        "images": 3,
    },
    {
        "slug": "fruit-vegetable-rack",
        "name": "Fruit & Vegetable Rack",
        "icon": "🥦",
        "tagline": "Hygienic racks designed for supermarkets & fresh produce zones",
        "description": (
            "Purpose-built for fresh produce sections — tiered, ventilated shelving that displays "
            "fruits and vegetables at an appealing angle while keeping airflow around the stock to "
            "slow spoilage."
        ),
        "features": [
            "Tiered, sloped display shelves",
            "Ventilated / mesh shelf surface",
            "Splash-resistant powder coated MS",
            "Single-sided & double-sided island units",
        ],
        "images": 4,
    },
]

# Pages that are not products
STATIC_PAGES = ["about", "gallery", "contact"]
