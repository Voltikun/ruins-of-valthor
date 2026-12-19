# Stripe Payment Link texts (2026-12-09)

Checked all 24 live Payment Links on 2026-12-09. Problems:
- 23 of 24 product descriptions say "non-refundable" / "all sales are final" / "Strictly NO REFUNDS" (only the
  Verified Merchant Pass is clean). This contradicts terms.html and is abmahnfaehig in Germany.
- Supporter and Ironman ranks are described as "cosmetic in-game rewards", but they give loot boost (not cosmetic).
- The checkout only has the generic "I accept the Terms of Service and Privacy Policy" box. The express consent for
  immediate delivery + loss of the right of withdrawal (section 356 (5) BGB) is missing, so the 14-day withdrawal right
  may stay open even after the Gold is spent. terms.html says this consent is on the checkout page.
- Currency: the store says "final prices in US dollars", but 21 links charge EUR (e.g. Supporter 7: store $140,
  checkout EUR 130) and the 3 Public Event Chest links charge USD.

Owner 2026-12-09: keep each link's currency as it is; the store now shows each product in the currency its link charges
(21 in EUR, the 3 Public Event Chests in USD). No Stripe price change needed.

## A. Consent checkbox text (same for ALL 24 links)

Stripe Dashboard -> Payment Links -> open the link -> Edit -> "Require customers to accept your terms of service"
(already on) -> custom text for the terms of service checkbox. If the dashboard does not offer a custom checkbox text,
use "Add custom text" -> "Near the Pay button" with the same text (then the box still says Terms + Privacy and this text
sits right above the Pay button).

```
I agree to the [Terms of Service](https://store.rovspawner.com/terms.html) and the [Privacy Policy](https://store.rovspawner.com/privacy.html). I expressly request that delivery of the digital content starts immediately after payment, and I understand that I lose my right of withdrawal once delivery has started. I am 18 or older, or I have the consent of my parent or legal guardian.
```

## B. Product descriptions (Stripe Dashboard -> Product catalog -> product -> Edit -> Description)

Remove every "non-refundable", "all sales are final", "no refunds" and "no chargebacks" sentence. New texts:

| Product (Stripe name) | New description |
|---|---|
| 750 Gold | 750 Gold for your Ruins of Valthor account, delivered automatically after payment. Spend it in game on Mystery Boxes, dungeon keys, Guild Rush runs, skins and more. Enter your exact in-game name and Discord ID at checkout. |
| 1600 Gold | 1,600 Gold (1,500 + 100 bonus) for your Ruins of Valthor account, delivered automatically after payment. Enter your exact in-game name and Discord ID at checkout. |
| 3500 Gold | 3,500 Gold (3,000 + 500 bonus) for your Ruins of Valthor account, delivered automatically after payment. Enter your exact in-game name and Discord ID at checkout. |
| 9000 Gold | 9,000 Gold (7,500 + 1,500 bonus) for your Ruins of Valthor account, delivered automatically after payment. Enter your exact in-game name and Discord ID at checkout. |
| 19500 Gold | 19,500 Gold (15,000 + 4,500 bonus) for your Ruins of Valthor account, delivered automatically after payment. Enter your exact in-game name and Discord ID at checkout. |
| ROV Supporter Tier 1 | Supporter 1 rank for your Ruins of Valthor account: 10% loot boost, chat color, glow, party size 4, 250 Gold and the Discord supporter role. Delivered automatically after payment. |
| ROV Supporter Tier 2 | Supporter 2 rank for your Ruins of Valthor account: 15% loot boost, chat color, glow, party size 5, 500 Gold and the Discord supporter role. Delivered automatically after payment. |
| ROV Supporter Tier 3 | Supporter 3 rank for your Ruins of Valthor account: 20% loot boost, chat color, glow, all skins (except custom skins), party size 6, 750 Gold and the Discord supporter role. Delivered automatically after payment. |
| ROV Supporter Tier 4 | Supporter 4 rank for your Ruins of Valthor account: 25% loot boost, chat color, glow, all skins (except custom skins), party size 7, 1,000 Gold and the Discord supporter role. Delivered automatically after payment. |
| ROV Supporter Tier 5 | Supporter 5 rank for your Ruins of Valthor account: 30% loot boost, chat color, glow, all skins (except custom skins), party size 8, 1,750 Gold and the Discord supporter role. Delivered automatically after payment. |
| ROV Supporter Tier 6 | Supporter 6 rank for your Ruins of Valthor account: 40% loot boost, chat color, glow, all skins (except custom skins), party size 10, 2,500 Gold and the Discord supporter role. Delivered automatically after payment. |
| ROV Supporter Tier 7 | Supporter 7 rank for your Ruins of Valthor account: 60% loot boost, chat color, glow, all skins (except custom skins), party size 12, 3,500 Gold and the Discord supporter role. Delivered automatically after payment. |
| ROV Ironman Supporter I | Ironman S1 rank for your Ironman account only: +175% loot bonus, 1,250 Gold, donator perks (chat color, glow, /size) and the [Ironman S1] chat tag. Delivered automatically after payment. Not usable on normal accounts. |
| ROV Ironman Supporter 2 | Ironman S2 rank for your Ironman account only: +250% loot bonus, 3,125 Gold, donator perks (chat color, glow, /size), all skins (except custom skins) and the [Ironman S2] chat tag. Delivered automatically after payment. Not usable on normal accounts. |
| ROV Ironman Supporter 3 | Ironman S3 rank for your Ironman account only: +525% loot bonus (never reduced by the +500% loot boost cap; your other boosts still count towards it), 5,000 Gold, donator perks (chat color, glow, /size), all skins (except custom skins) and the [Ironman S3] chat tag. Delivered automatically after payment. Not usable on normal accounts. |
| ROV Ironman Private Chest 1 | 5 Ironman Private Chests for your Ironman account. Spawn them inside your own Vault with /ironchest. Contents are random; the exact chances are on store.rovspawner.com/drop-rates.html. |
| ROV Ironman Private Chest 2 | 15 Ironman Private Chests for your Ironman account. Spawn them inside your own Vault with /ironchest. Contents are random; the exact chances are on store.rovspawner.com/drop-rates.html. |
| ROV Ironman Private Chest 3 | 30 Ironman Private Chests for your Ironman account. Spawn them inside your own Vault with /ironchest. Contents are random; the exact chances are on store.rovspawner.com/drop-rates.html. |
| ROV Public Event Chest | 15 Public Event Chests. Call them in the Nexus with /spawnchest; everyone online can join the fight. Contents are random; the exact chances are on store.rovspawner.com/drop-rates.html. |
| ROV Public Event Chest 3 | 50 Public Event Chests + 3 Public Statues + 1 Special Statue. Call them in the Nexus with /spawnchest; everyone online can join the fight. Contents are random; the exact chances are on store.rovspawner.com/drop-rates.html. |
| ROV Public Event Chest 2 | 100 Public Event Chests + 10 Public Statues + 5 Special Statues. Call them in the Nexus with /spawnchest; everyone online can join the fight. Contents are random; the exact chances are on store.rovspawner.com/drop-rates.html. |
| ROV Big Cosmetic Pet | One Big Pet of your choice from our Big Pet collection for your Ruins of Valthor account (not exclusive). Tell us your choice in a Discord ticket after payment. |
| ROV Custom Order Pet | An exclusive 32x32 custom pet designed for you. After payment, open a support ticket on our Discord and describe the pet; we create it and add it to your account. The pet belongs to your account only and is not replaced if you trade it away or lose it through your own actions. |
| Verified Merchant Pass | (no change needed) |

Note: the Public Event Chest x100 link is named "ROV Public Event Chest 2" in Stripe and the x50 link "3" - check the
amounts in each product before pasting.
