import os

TEXT = """MIDNIGHT TUNA AGLIO E OLIO
Serves 1 · 12 min · crisp, garlicky, briny
INGREDIENTS: 100g spaghetti; 80g drained tuna in oil; 3 tbsp olive oil incl. tuna oil; 3 garlic cloves, thinly sliced; 1/2 tsp chilli flakes; 1/4 tsp black pepper; 3 tbsp dry breadcrumbs; 1 tsp capers/olives; salt, 10g/litre pasta water.
METHOD
1. Boil pasta in salted water to 1 min shy of packet time. Save 250ml water.
2. Meanwhile toast crumbs in 1 tbsp oil, medium heat, 2-3 min to deep gold; plate, pinch of salt.
3. Same pan, low heat: remaining 2 tbsp oil + garlic, 2 min to pale gold, never brown. Chilli + pepper, 20 sec.
4. Add pasta + 120ml pasta water; toss hard 1 min until glossy. Fold in tuna in big flakes + capers; warm 30 sec only.
5. Taste, salt if needed, shower with crumbs.
PRO TIP: Slice, don't mince, garlic — slices sweeten before burning; starchy water, not more oil, makes sauce cling.
SWAP: No tuna? Crisp 100g drained chickpeas with the crumbs."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
