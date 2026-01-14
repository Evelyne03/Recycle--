def get_recycling_advice(class_name):
    advice = {
        "cardboard": {
            "icon": "📦",
            "msg": "Flatten completely to save space. Ensure it is dry and free of food grease (like pizza boxes)."
        },
        "glass": {
            "icon": "🍾",
            "msg": "Rinse thoroughly. Remove caps/lids if they are plastic/metal. Do not break the glass."
        },
        "metal": {
            "icon": "🥫",
            "msg": "Rinse out food residue. Crush cans to save space if possible. Labels usually don't need removal."
        },
        "paper": {
            "icon": "📰",
            "msg": "Keep dry. Do not recycle shredded paper (it clogs machines) or dirty napkins."
        },
        "plastic": {
            "icon": "🥤",
            "msg": "Check for the recycling symbol (#1, #2, #5 are most common). Rinse and crush bottles."
        },
        "trash": {
            "icon": "🗑️",
            "msg": "This item cannot be recycled. Place it in the general waste bin to avoid contamination."
        }
    }
    
    return advice.get(class_name, {"icon": "❓", "msg": "No specific advice available."})