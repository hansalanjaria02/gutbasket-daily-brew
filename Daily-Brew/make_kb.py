entries = [
 ("kb-006", "offers", "Use code BREW15 for flat 15% off on your first order. The code works once per customer and cannot be combined with other offers."),
 ("kb-007", "returns", "Unopened products can be returned within 7 days of delivery. Opened cold brew bottles cannot be returned for hygiene reasons. If the product arrives damaged, share a photo with the support team for a replacement or refund."),
 ("kb-008", "products", "Daily Brew sells three products: ready-to-drink Cold Brew (200 ml bottles, packs of 6), Coffee Beans (250 g), and Instant Coffee jars."),
 ("kb-009", "brewing", "To make instant coffee, add 1 teaspoon (about 2 g) to a cup of hot water or cold milk and stir well. Add sugar or milk as you like."),
 ("kb-010", "brewing", "For a French press, use 1 part coarse-ground coffee to 15 parts hot water (about 93 C). Steep for 4 minutes, then press the plunger slowly."),
 ("kb-011", "caffeine", "Daily Brew coffee contains caffeine. It is not recommended for children. People sensitive to caffeine should limit themselves to 1-2 servings a day."),
 ("kb-012", "payments", "We accept UPI, credit and debit cards, net banking and cash on delivery (COD). COD is available on orders up to Rs 2000 in selected pin codes."),
 ("kb-013", "shipping", "Shipping is free on orders above Rs 499. For orders below Rs 499, a flat shipping fee of Rs 49 applies."),
 ("kb-014", "storage", "Unopened cold brew bottles stay fresh for 90 days from the manufacturing date printed on the bottle. Keep them refrigerated."),
 ("kb-015", "products", "Daily Brew Classic Cold Brew contains only water and 100% Arabica coffee. There are no added preservatives. Please check the label for allergen information."),
]
for id_, topic, text in entries:
    with open(f"kb/{id_}.txt", "w", encoding="utf-8") as f:
        f.write(f"id: {id_}\ntopic: {topic}\ntext: {text}\n")
print("done:", len(entries), "files")