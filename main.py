# One sentence, 195 characters: broth, noodles, toppings, and the lime trick.
recipe = (
    "Simmer 600ml stock 5 min with 2 tbsp miso, 1 tbsp soy, 1 tsp sesame oil, "
    "garlic and ginger; cook 90g ramen in it 2 min; top with 6.5-min egg, "
    "spring onion, torched sweetcorn, chilli oil and lime."
)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(recipe)
