import json
import re

def search_mobiles(user_query):

    # LOAD DATABASE
    with open("data/mobiles.json", "r") as file:

        mobiles = json.load(file)

    query = user_query.lower()

    results = []

    # BUDGET FILTER
    budget_match = re.search(
        r'under\s*(\d+)',
        query
    )

    max_price = None

    if budget_match:

        max_price = int(
            budget_match.group(1)
        )

    # SEARCH LOOP
    for mobile in mobiles:

        score = 0

        mobile_text = str(mobile).lower()

        # BUDGET
        if max_price:

            if mobile["price"] <= max_price:

                score += 3

            else:

                continue

        # GAMING
        if "gaming" in query:

            if (
                "snapdragon 8" in mobile["processor"].lower()
                or mobile["type"].lower() == "gaming"
            ):

                score += 5

        # CAMERA
        if "camera" in query:

            if (
                "108mp" in mobile["camera"].lower()
                or "200mp" in mobile["camera"].lower()
            ):

                score += 5

        # BATTERY
        if "battery" in query:

            if (
                "6000mah" in mobile["battery"].lower()
                or "5500mah" in mobile["battery"].lower()
            ):

                score += 5

        # RAM
        if "12gb" in query:

            if mobile["ram"] == "12GB":

                score += 5

        # PERFORMANCE
        if "performance" in query:

            if "snapdragon 8" in mobile["processor"].lower():

                score += 5

        # GENERAL MATCHING
        for word in query.split():

            if word in mobile_text:

                score += 1

        # SAVE
        if score > 0:

            mobile["score"] = score

            results.append(mobile)

    # SORT
    results = sorted(
        results,
        key=lambda x: x["score"],
        reverse=True
    )

    return results[:5]