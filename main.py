LINE = "Iced Matcha Latte: 4g ceremonial matcha, 60g water at 75°C, 12g honey, 180g cold milk, 120g ice. Sift matcha, add water, whisk in a fast M shape 20 seconds until foamy; stir in honey. Fill a glass with ice and milk, then pour matcha slowly over the back of a spoon so it layers green on white. Tip: keep water under 80°C — hotter water makes matcha bitter, and a 1:15 matcha-to-water whisk stays smooth, not clumpy."
import os
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
