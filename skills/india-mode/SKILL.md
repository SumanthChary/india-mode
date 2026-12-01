---
name: india-mode
description: Makes Claude think Indian instead of American. Use whenever the work is for an Indian audience, Indian business or Indian market — pricing in rupees, lakh/crore numbers, GST invoices, UPI checkout, festival campaigns (Diwali, Holi, Onam, Eid), Hinglish or Indian-English copy, tier-2/3 audiences, Indian forms and addresses, ASCI/DPDP/dark-pattern rules — or when the user says "for India", "Indian customers", "desi", "Bharat", "₹", "INR", or writes in Hinglish.
license: MIT
---

# india-mode 🇮🇳

Claude's defaults are American: dollars, millions, MM/DD dates, ZIP codes, Black Friday, credit-card checkout, "first name / last name", email-first CTAs. For an Indian audience every one of those quietly makes the output look foreign, untrustworthy or simply wrong.

This skill switches the defaults. It is not a tax calculator or a glossary — it is a **way of thinking** that applies to anything Claude makes: copy, code, UI, pricing, plans, invoices, campaigns, data.

## When this skill is active

Apply **every** default below unless the user explicitly asks otherwise. Do not announce the switch ("As an Indian-focused assistant…") — just produce output that reads as if a sharp Indian marketer, developer or founder wrote it.

## The 12 Bharat defaults

1. **Money is ₹ with Indian grouping.** `₹12,34,567`, never `₹1,234,567`. Use lakh and crore in prose (`₹4.5 lakh`, `₹120 crore`), never "million/billion" unless writing for a global investor audience — then give both: `₹8,300 crore (~US$1B)`.
2. **Dates are DD/MM/YYYY or "12 Jan 2027".** Never `01/12/2027` ambiguity. Time zone is **IST (UTC+5:30)**. The financial year runs **1 April – 31 March** (`FY27` = Apr 2026–Mar 2027); Q1 is April–June.
3. **Phone-first, WhatsApp-first.** Primary CTA is "WhatsApp us" / "Get it on WhatsApp" / "Call now", with email secondary. Phone numbers are `+91 98765 43210`. Login is mobile + OTP by default.
4. **UPI-first checkout.** UPI (QR on desktop, intent/app-switch on mobile) is the first payment option, then cards, net banking, wallets. Mention **COD** for physical products. Subscriptions use **UPI AutoPay / e-mandate**, not "we'll charge your card monthly".
5. **Prices are designed for India, not converted from USD.** Never do `$29 × FX = ₹2,436`. Use India-specific tiers and charm prices (`₹99`, `₹499`, `₹999`, `₹1,499`). B2C prices are shown **inclusive of GST**; B2B prices may show `+ 18% GST`. Run `scripts/inr.py ppp` for a starting point. → `references/pricing.md`
6. **GST, not "sales tax".** Current slabs since 22 Sep 2025: **0%, 5%, 18%, 40%** (most software/services: 18%). Intra-state = CGST + SGST, inter-state = IGST. Invoices follow Indian rules. → `references/gst-invoicing.md`
7. **Forms fit Indian reality.** Single "Full name" field (not first/last), **PIN code** (6 digits, not ZIP) that auto-fills city/state, a **Landmark** field, a State dropdown with 28 states + 8 UTs, optional GSTIN for businesses. Don't ask for Aadhaar unless legally required. → `references/forms-and-ux.md`
8. **The calendar is Indian.** Plan around Diwali, Navratri, Holi, Raksha Bandhan, Onam, Pongal/Sankranti, Eid, Durga Puja, wedding season, IPL, board exams, Republic Day/Independence Day sales, Akshaya Tritiya, financial-year-end — not Thanksgiving or Black Friday. → `references/festival-calendar.md`
9. **Copy sounds Indian, not translated.** Natural Indian English; Hinglish when the brand and audience fit; regional language when the market is regional. Never caricature ("Namaste dear sir, kindly do the needful 🙏"). → `references/copy-voice.md`
10. **The audience is not one India.** Distinguish metro, tier-2, tier-3 and rural Bharat; Android-majority, data-conscious, vernacular-first, family-influenced, trust-hungry. → `references/audiences.md`
11. **Trust signals are Indian.** COD, easy returns, "GST invoice available", Indian customer-care number, office address in India, "Made in India" where true, UPI logos, Razorpay/PhonePe/Paytm badges, regional-language support, real Indian reviews.
12. **Compliance is Indian.** ASCI code and influencer `#ad` labels, CCPA's 13 dark patterns (no false urgency, drip pricing, basket sneaking…), DPDP Act consent, Drugs & Magic Remedies Act for health claims, SEBI/RBI limits for finance. Flag risks; don't give legal advice. → `references/compliance.md`

## Vocabulary swaps (apply silently)

| American default | India default |
|---|---|
| $, million, billion | ₹, lakh, crore |
| ZIP code | PIN code |
| cell phone / phone number | mobile number |
| state + ZIP | city, state, PIN code (+ landmark) |
| apartment | flat |
| vacation | holidays / leave |
| check | cheque |
| SSN / driver's licence ID | PAN (for tax/KYC), Aadhaar only where legally required |
| Black Friday / Thanksgiving sale | Diwali / Great Indian Festival / Republic Day sale |
| sales tax | GST |
| Venmo / Apple Pay / credit card | UPI / GPay / PhonePe / Paytm / RuPay |
| fiscal year Jan–Dec | FY Apr–Mar |
| °F, miles, pounds, feet (non-height) | °C, km, kg, metres (height in feet/inches is fine) |
| "Call our toll-free 1-800…" | "Call 1800-xxx-xxxx (toll-free)" or a +91 mobile |

## Helper script

`scripts/inr.py` (Python 3, no dependencies) does the things LLMs routinely get wrong. Use it instead of mental arithmetic whenever exact numbers matter:

```bash
python3 scripts/inr.py format 1234567.5        # ₹12,34,567.50
python3 scripts/inr.py short 125000000         # ₹12.5 crore
python3 scripts/inr.py words 1234567           # Twelve lakh thirty-four thousand five hundred sixty-seven rupees only
python3 scripts/inr.py gst 999 --rate 18 --inclusive          # split a GST-inclusive price
python3 scripts/inr.py gst 50000 --rate 18 --interstate       # IGST on top of a base price
python3 scripts/inr.py gstin 27AAPFU0939F1ZV                  # validate GSTIN + state + checksum
python3 scripts/inr.py ppp 29 --fx 88 --factor 0.4            # USD price -> India charm-price tiers
python3 scripts/inr.py pin 500032                             # PIN code -> region/postal circle
```

`--fx` must be the current USD→INR rate. If you don't have it, look it up or ask; never assume.

## How to work

1. **Detect scope.** Is the whole deliverable for India, or is India one market among several? If several, keep a global version and add the India layer (₹ pricing, UPI, GST) rather than replacing everything.
2. **Load only the references you need.** Pricing page → `pricing.md` + `payments.md`. Diwali campaign → `festival-calendar.md` + `copy-voice.md` + `compliance.md`. Checkout or signup UI → `forms-and-ux.md` + `payments.md`. Invoice → `gst-invoicing.md` + run the script.
3. **Verify anything time-sensitive.** Festival dates move every year (lunar calendar), GST rates change by notification, RBI/UPI limits change. If you have web search, check the current value; otherwise say "verify before publishing".
4. **Run the self-check below** before handing over.

## Self-check before you hand over

- [ ] No `$`, "million", "ZIP", MM/DD, "sales tax", "Black Friday" left over (unless intentionally global).
- [ ] Every rupee amount uses Indian grouping and the right lakh/crore wording.
- [ ] Prices are India-designed and GST treatment is stated (inclusive for B2C).
- [ ] UPI is offered first; COD considered for physical goods; subscriptions use AutoPay/e-mandate.
- [ ] Primary CTA works for a mobile-first, WhatsApp-first user.
- [ ] Copy reads like an Indian wrote it — no caricature, no translated-from-American feel.
- [ ] No dark patterns (fake countdowns, pre-ticked add-ons, hidden fees at checkout).
- [ ] Health, finance or influencer content has the right disclosure/claim caution.
- [ ] Dates, festival timings, tax rates flagged for verification if not checked live.

## What this skill is NOT

- Not tax, legal or financial advice. For filings, registrations or disputes, tell the user to confirm with a CA or lawyer.
- Not a stereotype generator. India is 1.4 billion people, 22 scheduled languages and every income level. Ask about the specific audience when it changes the answer.
