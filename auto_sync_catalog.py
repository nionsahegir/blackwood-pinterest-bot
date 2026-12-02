import os
import json
import shutil
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta

BASE_DIR = r"C:\Users\Nion\.gemini\antigravity\scratch\etsy-pinterest-agent"
VARIATIONS_DIR = os.path.join(BASE_DIR, "output_pins", "variations")
CALENDAR_PATH = os.path.join(BASE_DIR, "marketing_calendar_30_days.json")
os.makedirs(VARIATIONS_DIR, exist_ok=True)

# Active Shop Catalog & Board Mapping (Clean SEO, Emoji-Free)
CATALOG = [
    {
        "id": "book_14_santa",
        "book_title": "Book 14 - Santa's Workshop & Festive Express (40 Scenes, 4 Formats)",
        "etsy_url": "https://www.etsy.com/listing/4630561226/printable-christmas-paint-by-number-40",
        "board_name": "Christmas Paint by Number & Procreate Coloring",
        "pin_title": "Printable Christmas Paint by Number Book - 40 Santa Scenes (PDF, PNG, SVG, Procreate)",
        "pin_description": (
            "Unwind this holiday season with 40 festive Santa's Workshop and Festive Express scenes. "
            "Includes instant printable PDF, high-res PNG, SVG, and Procreate-ready files with easy-to-follow "
            "numbered color guides for stress-free adult and teen coloring. "
            "#ChristmasColoring #PaintByNumber #ProcreateColoring #SantaClausArt #ColorByNumber #BlackwoodArchives"
        ),
        "image_filename": "offer_12_winter_wonderland_40off.jpg",
        "tagged_topics": "Christmas Crafts, Paint by Number, Adult Coloring, Procreate"
    },
    {
        "id": "classic_hollywood",
        "book_title": "Classic Hollywood / Silver Screen (30+ Scenes)",
        "etsy_url": "https://www.etsy.com/listing/4613218937/cinematic-legends-paint-by-number-for",
        "board_name": "Adult Paint by Number & Vintage Coloring Books",
        "pin_title": "Printable Classic Hollywood Paint by Number Book - 30+ Retro Film Scenes PDF",
        "pin_description": (
            "Step back into the golden age of cinema with 30+ vintage Hollywood glamour paint-by-number scenes. "
            "Each illustration features crisp outlines, clear numbers, and a simplified color palette for "
            "relaxing, screen-free art therapy at home. "
            "#ClassicHollywood #PaintByNumber #RetroArt #AdultColoringBook #PrintablePDF #BlackwoodArchives"
        ),
        "image_filename": "conv_06_cinematic_reset_split.jpg",
        "tagged_topics": "Adult Coloring, Paint by Number, Vintage Art, Art Therapy"
    },
    {
        "id": "spooky_christmas",
        "book_title": "Spooky Christmas (Goth Holiday)",
        "etsy_url": "https://www.etsy.com/listing/4627744038/spooky-christmas-adult-coloring-book",
        "board_name": "Spooky & Gothic Coloring Pages",
        "pin_title": "Printable Spooky Christmas Paint by Number Book - Cozy Goth Holiday PDF",
        "pin_description": (
            "Celebrate a cozy goth holiday with spooky Christmas paint-by-number pages. "
            "Featuring creepy-cute winter scenes, gothic festive charm, and easy numbered color keys. "
            "Instant digital PDF download ready to print on standard Letter or A4 paper. "
            "#SpookyChristmas #GothColoring #CreepyCozy #PaintByNumber #AdultColoring #BlackwoodArchives"
        ),
        "image_filename": "conv_09_magical_fairytale_split.jpg",
        "tagged_topics": "Gothic Coloring, Christmas Crafts, Adult Coloring, Paint by Number"
    },
    {
        "id": "retro_90s_christmas",
        "book_title": "Retro 90s Christmas",
        "etsy_url": "https://www.etsy.com/listing/4624745285/90s-cartoon-christmas-paint-by-number",
        "board_name": "Christmas Paint by Number & Procreate Coloring",
        "pin_title": "Printable Retro 90s Christmas Paint by Number Book - Cozy Holiday Nostalgia PDF",
        "pin_description": (
            "Relive cozy 90s holiday nostalgia with bold and easy retro cartoon Christmas paint-by-number pages. "
            "Designed with thick outlines and a 24-color palette for effortless, stress-free winter relaxation "
            "with markers or colored pencils. "
            "#Retro90s #ChristmasColoring #NostalgiaArt #PaintByNumber #PrintableColoring #BlackwoodArchives"
        ),
        "image_filename": "offer_07_bold_easy_christmas_45off.jpg",
        "tagged_topics": "Christmas Crafts, Retro Art, Paint by Number, Adult Coloring"
    },
    {
        "id": "holiday_movie_night",
        "book_title": "Holiday Movie Night (Famous Movies Christmas)",
        "etsy_url": "https://www.etsy.com/listing/4626892582/famous-movies-christmas-coloring-book",
        "board_name": "Christmas Paint by Number & Procreate Coloring",
        "pin_title": "Printable Holiday Movie Night Paint by Number Book - Festive Cozy Scenes PDF",
        "pin_description": (
            "Bring iconic holiday movie moments to life with 39 festive paint-by-number scenes. "
            "Includes full-color reference previews and a 24-color guide so anyone can create cozy winter art. "
            "Instant printable PDF download for relaxing holiday evenings. "
            "#HolidayMovies #ChristmasColoring #PaintByNumber #CozyWinterArt #PrintablePDF #BlackwoodArchives"
        ),
        "image_filename": "offer_01_famous_movies_50off.jpg",
        "tagged_topics": "Christmas Crafts, Adult Coloring, Paint by Number, Holiday Ideas"
    },
    {
        "id": "cozy_holiday_living_room",
        "book_title": "Cozy Holiday Living Room (Festive Friends)",
        "etsy_url": "https://www.etsy.com/listing/4625510770/bold-and-easy-paint-by-number-tv-series",
        "board_name": "Christmas Paint by Number & Procreate Coloring",
        "pin_title": "Printable Cozy Holiday Living Room Paint by Number Book - Festive Scenes PDF",
        "pin_description": (
            "Curl up by the fire with cozy holiday living room and festive friends paint-by-number scenes. "
            "80 printable pages featuring bold outlines, large numbers, and full-color guides for "
            "mindful, screen-free winter crafting at home. "
            "#CozyChristmas #PaintByNumber #AdultColoringBook #HolidayCrafts #PrintablePDF #BlackwoodArchives"
        ),
        "image_filename": "conv_12_cinematic_weekend.jpg",
        "tagged_topics": "Adult Coloring, Cozy Winter, Paint by Number, Christmas Crafts"
    },
    {
        "id": "christmas_mega_bundle",
        "book_title": "4-in-1 Christmas Paint by Number Mega Bundle",
        "etsy_url": "https://blackwoodarchives.etsy.com",
        "board_name": "Christmas Paint by Number & Procreate Coloring",
        "pin_title": "Printable Christmas Paint by Number Bundle - 4 Books Cozy Holiday Pack PDF",
        "pin_description": (
            "Get 4 complete Christmas paint-by-number books in one value-packed digital bundle. "
            "Hundreds of cozy holiday scenes, bold outlines, and 24-color palettes ready to print at home "
            "for weeks of relaxing winter creativity and holiday gifting. "
            "#ChristmasBundle #PaintByNumber #ColorByNumber #HolidayGift #PrintableColoringBook #BlackwoodArchives"
        ),
        "image_filename": "offer_03_holiday_3book_bundle.jpg",
        "tagged_topics": "Christmas Gifts, Adult Coloring, Paint by Number, Coloring Pages"
    }
]

def sync_calendar():
    with open(CALENDAR_PATH, "r", encoding="utf-8") as f:
        existing_cal = json.load(f)

    # Preserve all already-posted pins
    posted_pins = [x for x in existing_cal if x.get("posted")]
    print(f"Preserving {len(posted_pins)} posted historical pins.")

    # Schedule 1 to 2 pins per day starting today (2026-12-02)
    # 2 pins/day: Slot 1 at 14:00 BST, Slot 2 at 20:00 BST
    start_date = datetime(2026, 12, 2)
    time_slots = [("02:00 PM", "14:00"), ("08:00 PM", "20:00")]

    new_pending = []
    # Create a 14-day safe queue (2 cycles of the 7-item catalog = 14 pins, 2 per day = 7 days)
    for cycle in range(2):
        for idx, item in enumerate(CATALOG):
            global_idx = cycle * len(CATALOG) + idx
            day_offset = global_idx // 2
            slot_idx = global_idx % 2
            sched_date = (start_date + timedelta(days=day_offset)).strftime("%Y-%m-%d")
            s_time, s_time_24 = time_slots[slot_idx]

            new_pending.append({
                "book_title": item["book_title"],
                "angle_style": "clean_seo_catalog",
                "pin_title": item["pin_title"][:100],
                "pin_description": item["pin_description"],
                "board_name": item["board_name"],
                "etsy_url": item["etsy_url"],
                "image_filename": item["image_filename"],
                "image_path": os.path.join(VARIATIONS_DIR, item["image_filename"]),
                "scheduled_date": sched_date,
                "scheduled_time": s_time,
                "scheduled_time_24h": s_time_24,
                "tagged_topics": item["tagged_topics"],
                "posted": None,
                "posted_at": None
            })

    full_cal = posted_pins + new_pending
    with open(CALENDAR_PATH, "w", encoding="utf-8") as f:
        json.dump(full_cal, f, indent=2, ensure_ascii=False)

    print(f"Synced {len(new_pending)} clean SEO pins (2 pins/day) starting {start_date.strftime('%Y-%m-%d')}.")
    print(f"Total calendar items: {len(full_cal)} ({len(posted_pins)} posted, {len(new_pending)} pending).")

if __name__ == "__main__":
    sync_calendar()
