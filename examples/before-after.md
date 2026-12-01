# Before / after

Same prompt, same model. Left: Claude's defaults. Right: with `india-mode` installed. (Illustrative outputs, trimmed for length.)

---

## 1. "Write the pricing section for my AI resume-builder. Target: Indian college students."

**Without india-mode**

> **Pro — $12/month**
> Unlimited resumes, ATS checks, cover letters.
> Start your 7-day free trial. Credit card required. Cancel anytime.
> *Prices in USD. Sales tax may apply.*

**With india-mode**

> **Free** — 1 resume, basic ATS check
> **Student Pro — ₹149/month** (incl. GST)
> Unlimited resumes, ATS score, cover letters in English & Hindi
> **Placement Pack — ₹399 for 3 months** — best for placement season 🎓
>
> **Pay with UPI** · GPay · PhonePe · Paytm · Cards
> No card needed to start. Verify with your college email for the student price.
> Questions? **WhatsApp us** → +91 98765 43210

What changed: India-designed price instead of FX conversion, GST-inclusive display, a sachet-style "placement season" pack tied to the Indian academic calendar, UPI-first, no card-required trial, WhatsApp CTA.

---

## 2. "Draft a festive-season email for my handmade candle brand."

**Without india-mode**

> Subject: 🦃 Our Black Friday Sale Starts NOW — 30% Off Everything!
> Hurry — only 3 hours left! Free shipping on orders over $50.

**With india-mode**

> Subject: 🪔 Diwali diyas & candles — order by 22 Oct for on-time delivery
>
> Hi Priya,
> Light up this Diwali with hand-poured soy candles made in Jaipur. Our festive gift boxes start at ₹499 (incl. GST) — perfect for family, friends and corporate gifting.
> 🚚 Free delivery above ₹999 · 💵 Cash on Delivery available · 🧾 GST invoice for corporate orders
> **Order on WhatsApp** or shop the Diwali collection →
> *Last date for delivery before Diwali: 22 Oct (metros), 20 Oct (other cities).*

What changed: Indian festival, delivery cut-off dates (very Indian gifting pain), ₹ with GST, COD, corporate-gifting angle, and **no fake "only 3 hours left" countdown** (false urgency is a banned dark pattern under India's CCPA guidelines).

---

## 3. "Create an invoice for ₹50,000 website work. I'm in Hyderabad, client is in Bengaluru."

**Without india-mode**

> INVOICE #001 — Date: 01/12/2026
> Web development services: $600.00
> Sales tax (8%): $48.00 — **Total: $648.00**

**With india-mode**

> **TAX INVOICE** — INV/26-27/0001 — 1 Dec 2026
> Place of supply: Karnataka (29) — inter-state → **IGST**
> Website design & development · SAC 998314 · ₹50,000.00
> IGST @ 18%: ₹9,000.00 — **Total: ₹59,000.00**
> *Amount in words: Fifty-nine thousand rupees only*
> GSTIN, bank details, UPI ID, authorised signatory
> *(Verified with `inr.py gst 50000 --rate 18 --interstate`)*

What changed: real Indian tax-invoice structure, IGST vs CGST+SGST chosen correctly from the two states, correct SAC code, FY-based invoice number, amount in Indian words, and arithmetic done by a script rather than guessed.

---

## 4. "Build a signup form for my D2C skincare site."

**Without india-mode:** First name · Last name · Email · Password · ZIP code · State (US list)

**With india-mode:** Full name · Mobile number (+91) → **OTP on WhatsApp/SMS** · Email (optional) · PIN code → auto-fills city & state · Landmark · Consent checkbox (unticked, plain-language, DPDP-ready)

---

Have a better before/after? [Open a PR](../CONTRIBUTING.md) — the best ones go in the README.
