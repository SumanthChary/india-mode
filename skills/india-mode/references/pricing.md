# Pricing for India

## The core mistake

Converting a US price at the exchange rate (`$29 → ₹2,436/month`) produces a price that most Indian buyers read as "not for me". Indian willingness to pay for software and digital products is a fraction of US levels, but volume can be much higher. Design India prices from scratch.

## Rules

1. **Start from local anchors, not FX.** What does the buyer already pay for comparable things? A Netflix/Spotify-class subscription, a ChatGPT/Gemini India plan, a Canva India plan, a ₹99 OTT top-up, a Swiggy One membership. Those anchor "monthly software" in the buyer's head.
2. **Use a purchasing-power factor as a starting point only.** A factor of roughly 0.25–0.5 of the FX-converted price is a common range for consumer and prosumer SaaS. Run:
   `python3 scripts/inr.py ppp <usd_price> --fx <current_rate> --factor 0.35`
   It returns the raw number plus the nearest Indian charm prices. Pick one, then sanity-check against local anchors.
3. **Charm prices that look native:** `₹49, ₹99, ₹149, ₹199, ₹249, ₹299, ₹399, ₹499, ₹699, ₹799, ₹999, ₹1,299, ₹1,499, ₹1,999, ₹2,499, ₹2,999, ₹3,999, ₹4,999, ₹9,999`. Avoid `₹2,436` or `₹1,000.00`.
4. **B2C: show the GST-inclusive price.** Indian consumers expect the final price ("inclusive of all taxes"). For packaged goods, MRP is legally inclusive of all taxes. Adding 18% at checkout feels like drip pricing (a CCPA dark pattern).
5. **B2B: `₹4,999/month + 18% GST`** is normal and expected — businesses claim input tax credit. Offer a GST invoice prominently.
6. **Annual plans need a reason.** Indian buyers are wary of large upfront payments. Show monthly equivalent ("₹333/month, billed ₹3,999 yearly") and a clear refund policy.
7. **"Per day" framing works:** "Less than a cup of chai a day" for ≤ ₹300/month products. Use sparingly; it's become a cliché in some categories.
8. **Students and early-career users** are a huge segment. Consider a student plan (verify via college email/ID) or a low "Lite" tier rather than discounting the main plan.
9. **Free trials:** card-required trials convert poorly and annoy users (and recurring card charges need e-mandate). Prefer freemium, a usage-based free tier, or a ₹1/₹9 paid trial via UPI.
10. **Sachet pricing** (small, cheap, one-time packs) fits India well: "₹49 for 10 credits", "₹99 one-time report", "₹29 day pass".
11. **Show savings in rupees, not just percent,** when the rupee number is impressive: "Save ₹1,200".
12. **Never fake an MRP to show a discount.** Strike-through prices must be real prices you actually charged.

## Pricing-page checklist (India)

- [ ] Toggle or auto-detect INR for Indian visitors (don't make them convert).
- [ ] GST treatment stated clearly ("incl. GST" or "+18% GST").
- [ ] UPI logo row near the button; "Pay with UPI, cards, net banking".
- [ ] Monthly option exists; annual shows monthly equivalent.
- [ ] Refund / cancel-anytime policy in one line under the button.
- [ ] WhatsApp / call link for "talk to us" — many Indian buyers want a human before paying.
- [ ] For B2B: "GST invoice provided", GSTIN field at checkout.

## Example tiering (illustrative)

US product: Free / $19 / $49 per month.
India version: Free / ₹299 / ₹799 per month (incl. GST), annual ₹2,999 / ₹7,999, plus a ₹49 one-time "Starter pack" for people who won't subscribe.
