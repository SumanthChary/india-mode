<p align="center">
  <img src="assets/banner.svg" alt="india-mode — Claude defaults to American. This makes it think Indian." width="100%">
</p>

<p align="center">
  <a href="https://github.com/SumanthChary/india-mode/stargazers"><img src="https://img.shields.io/github/stars/SumanthChary/india-mode?style=flat&color=FF9933" alt="Stars"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-138808" alt="MIT"></a>
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code%20·%20Claude.ai%20·%20Codex%20·%20Cursor-1E1915" alt="Works with">
  <img src="https://img.shields.io/badge/made%20in-India%20🇮🇳-FF9933" alt="Made in India">
</p>

<h3 align="center">One skill. Every output Claude makes, localised for 1.4 billion people.</h3>

---

Ask Claude for a pricing page and you get **$29/month**. Ask for a festive campaign and you get **Black Friday**. Ask for an invoice and you get **sales tax**. Ask for a signup form and you get **ZIP code** and **First name / Last name**.

None of that works in India. **india-mode** fixes it for good — it's not a GST calculator or a glossary, it's a *way of thinking* that switches Claude's defaults for anything it makes: copy, code, UI, pricing, invoices, campaigns, plans.

## ⚡ Before / after

| You ask | Claude by default | Claude with india-mode |
|---|---|---|
| Pricing for an AI tool for Indian students | `$12/month, card required for trial` | `₹149/month incl. GST`, UPI-first, no-card free tier, "Placement Pack ₹399 / 3 months" |
| Festive email for a candle brand | `🦃 Black Friday — only 3 hours left!` | `🪔 Diwali gift boxes from ₹499` + delivery cut-off dates + COD, **no fake countdown** (illegal dark pattern in India) |
| Invoice: Hyderabad → Bengaluru, ₹50,000 | `Sales tax 8%: $48` | Proper **TAX INVOICE**, SAC 998314, **IGST 18% = ₹9,000**, total `₹59,000`, *"Fifty-nine thousand rupees only"* |
| Signup form | First/Last name, ZIP, email | Full name, **+91 mobile + OTP**, PIN code → auto city/state, Landmark |
| Market size | `$1.2 billion` | `₹10,000 crore (~US$1.2B)` |

👉 Full examples in [`examples/before-after.md`](examples/before-after.md)

## 🇮🇳 The 12 Bharat defaults

1. **₹ with Indian grouping** — `₹12,34,567`, lakh & crore, never "million"
2. **Indian dates & FY** — `12 Jan 2027`, IST, FY = April–March
3. **Phone-first, WhatsApp-first** — `+91` OTP login, "WhatsApp us" CTAs
4. **UPI-first checkout** — QR/intent, UPI AutoPay for subscriptions, COD for products
5. **India-designed pricing** — charm prices like `₹499`, not `$29 × FX`; GST-inclusive for B2C
6. **GST, not sales tax** — 0/5/18/40% slabs, CGST+SGST vs IGST, Rule 46 invoices
7. **Indian forms** — Full name, PIN code, Landmark, 28 states + 8 UTs, no casual Aadhaar
8. **Indian calendar** — Diwali, Navratri, Holi, Onam, Pongal, Eid, IPL, board exams, wedding season
9. **Indian voice** — natural Indian English, Hinglish when it fits, regional when it matters, no caricature
10. **Many Indias** — metro vs tier-2 vs tier-3 vs Bharat, Android-first, vernacular, trust-hungry
11. **Indian trust signals** — COD, GST invoice, +91 support, Made in India (when true)
12. **Indian compliance** — ASCI `#ad`, CCPA's 13 dark patterns, DPDP consent, health & finance ad rules

## 📦 Install

**Claude Code (plugin marketplace)**
```bash
/plugin marketplace add SumanthChary/india-mode
/plugin install india-mode@india-mode
```

**Any agent — Claude Code, Codex, Cursor, Gemini CLI, OpenCode…**
```bash
npx skills add SumanthChary/india-mode
```

**Claude.ai / Claude desktop app**
1. Download [`dist/india-mode.zip`](dist/india-mode.zip)
2. In Claude, open **Customize → Skills** and upload the zip (skills must be enabled for your account)
3. Ask anything "for Indian customers" — the skill loads automatically

**Manual**
```bash
git clone https://github.com/SumanthChary/india-mode
cp -r india-mode/skills/india-mode ~/.claude/skills/
```

## 🧰 What's inside

```
skills/india-mode/
├── SKILL.md                    # the 12 defaults, vocabulary swaps, self-check
├── references/
│   ├── pricing.md              # India-designed pricing, charm prices, GST display
│   ├── payments.md             # UPI, AutoPay, COD, gateways, checkout copy
│   ├── gst-invoicing.md        # slabs, CGST/SGST/IGST, Rule 46 invoice, SAC codes
│   ├── festival-calendar.md    # 12-month marketing calendar + campaign rules
│   ├── copy-voice.md           # Indian English, Hinglish, regional, CTAs
│   ├── audiences.md            # metro → Bharat segments, behaviour patterns
│   ├── compliance.md           # ASCI, CCPA dark patterns, DPDP, health, finance
│   └── forms-and-ux.md         # names, +91, PIN, states, PAN/GSTIN/IFSC regexes
└── scripts/inr.py              # zero-dependency helper (tested)
```

### `inr.py` — because LLMs are bad at Indian arithmetic

```console
$ python3 inr.py format 1234567.5
₹12,34,567.50

$ python3 inr.py words 1234567
Twelve lakh thirty-four thousand five hundred sixty-seven rupees only

$ python3 inr.py gst 999 --rate 18 --inclusive
taxable_value: ₹846.61   cgst: ₹76.20   sgst: ₹76.19   total: ₹999.00

$ python3 inr.py gstin 27AAPFU0939F1ZV
valid: True   state: Maharashtra   pan: AAPFU0939F   checksum_ok: True

$ python3 inr.py ppp 29 --fx 88 --factor 0.35
straight_conversion: ₹2,552   ->   value: ₹799   balanced: ₹899   premium: ₹999

$ python3 inr.py pin 500032
likely_state: Telangana
```

Add `--json` to any command for machine-readable output.

## 🎯 Who it's for

- **Indian founders & indie hackers** shipping SaaS, D2C and apps for Indian users
- **Marketers & agencies** running campaigns for Indian brands
- **Developers** building checkout, forms and invoices for India
- **Global companies** entering India who don't want to look foreign
- **Freelancers** who invoice Indian clients

## ⚠️ Honest limits

- Not tax, legal or financial advice. Rates and rules change — the skill tells Claude to flag what needs verifying and to suggest a CA or lawyer for anything consequential.
- Festival dates follow lunar calendars; the skill tells Claude to verify each year.
- India isn't one market. The skill pushes Claude to ask *which* India when it matters.

## 🗺️ Roadmap

- [ ] Regional packs: Telugu, Tamil, Kannada, Malayalam, Bengali, Marathi, Gujarati
- [ ] Industry packs: healthcare, ed-tech, D2C, fintech, real estate
- [ ] `inr.py` PIN → district lookup (offline dataset)
- [ ] Hinglish ↔ English tone slider examples
- [ ] Bangladesh / Sri Lanka / Nepal sister modes?

## 🤝 Contributing

India is too big for one person. Regional packs, corrections (with official sources) and before/after examples are very welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

## 🧩 More free skills by Sumanth

| Skill | What it does |
|---|---|
| 🇮🇳 **india-mode** | You're here |
| 🚀 [launch-check](https://github.com/SumanthChary/launch-check) | Pre-launch audit for AI-built apps: leaked keys, RLS, webhooks, SEO, with a Launch Score out of 100 |
| 📝 [exam-mode](https://github.com/SumanthChary/exam-mode) | Turns any syllabus topic into exam-ready answers for 2, 5 and 10 marks, plus viva questions |
| 💼 [pitch-pack](https://github.com/SumanthChary/pitch-pack) | Turns any local business into a ready-to-send pitch: website audit, WhatsApp, email, call script |

## 👋 Author

Built by **Sumanth Chary** — indie developer and digital marketer from Hyderabad, building AI products and running campaigns for Indian businesses.

[Portfolio](https://sumanthchary.vercel.app) · [X @SumanthChary07](https://x.com/SumanthChary07) · [LinkedIn](https://www.linkedin.com/in/sumanthchary) · [hello@sumanthdev.me](mailto:hello@sumanthdev.me)

If india-mode saved you from one more `$29/month` pricing page, **⭐ star the repo** — it helps other Indian builders find it.

<p align="center">
  <a href="https://star-history.com/#SumanthChary/india-mode&Date">
    <img src="https://api.star-history.com/svg?repos=SumanthChary/india-mode&type=Date" alt="Star history" width="600">
  </a>
</p>

<p align="center"><sub>MIT © 2026 Sumanth Chary · Made with ☕ and chai in Hyderabad</sub></p>
