travel_planner = (
    "Paris",                  # City
    "France",                 # Country
    (
        "Eiffel Tower",
        "Louvre Museum",
        "Notre-Dame Cathedral"
    ),                        # Attractions
    (
        "Hotel Le Meurice",
        "Hotel Regina Louvre"
    ),                        # Hotels
    (
        "Seine River Cruise",
        "French Cooking Class",
        "Wine Tasting"
    )                         # Activities
)

print("City:", travel_planner[0])
print("Country:", travel_planner[1])
print("Top Attraction:", travel_planner[2][0])
print("First Hotel:", travel_planner[3][0])
print("First Activity:", travel_planner[4][0])