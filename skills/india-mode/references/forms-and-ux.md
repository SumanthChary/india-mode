# Forms, data formats and UX for India

## Names

- Use a single **"Full name"** field. Many Indians have one name, a name with an initial ("P. Sumanth Chary", "K. Lakshmi"), a father's name or village name, or no surname.
- Don't validate names against Western patterns; allow dots, spaces and initials.
- Greet with the name the user typed, not a parsed "first name" that may be an initial.

## Mobile numbers

- Default country code **+91**, 10-digit mobile number, starting with 6, 7, 8 or 9.
- Display as `+91 98765 43210`. Validation regex: `^[6-9]\d{9}$` (after stripping `+91`, `0` and spaces).
- **Phone + OTP** is the default login method; email is secondary. Add "Get OTP on WhatsApp" when possible.

## Address

```
Full name
Mobile number (+91)
Flat / House no., Building, Street
Area / Locality
Landmark (e.g. "Near Ratnadeep Supermarket")
PIN code  → auto-fills City and State
City / District
State (dropdown)
```

- **PIN code** is 6 digits, first digit never 0: regex `^[1-9][0-9]{5}$`. The first digit is the postal region; use a PIN lookup API to auto-fill city/state. Run `scripts/inr.py pin <PIN>` for the region.
- **Landmark** matters: Indian addresses are often located by landmark more than by street number.
- Don't require "Address line 2" or "County".

## States and Union Territories (as of 2026)

**28 States:** Andhra Pradesh, Arunachal Pradesh, Assam, Bihar, Chhattisgarh, Goa, Gujarat, Haryana, Himachal Pradesh, Jharkhand, Karnataka, Kerala, Madhya Pradesh, Maharashtra, Manipur, Meghalaya, Mizoram, Nagaland, Odisha, Punjab, Rajasthan, Sikkim, Tamil Nadu, Telangana, Tripura, Uttar Pradesh, Uttarakhand, West Bengal.

**8 Union Territories:** Andaman and Nicobar Islands, Chandigarh, Dadra and Nagar Haveli and Daman and Diu, Delhi, Jammu and Kashmir, Ladakh, Lakshadweep, Puducherry.

## IDs

| ID | Format | When to ask |
|---|---|---|
| PAN | `ABCDE1234F` (5 letters, 4 digits, 1 letter) — regex `^[A-Z]{5}[0-9]{4}[A-Z]$` | Tax, payouts, high-value transactions, KYC |
| GSTIN | 15 chars — validate with `scripts/inr.py gstin` | B2B invoices (optional field "GSTIN for business purchases") |
| Aadhaar | 12 digits | **Avoid.** Only where law permits (e.g. regulated KYC via licensed entities). Never store full numbers casually |
| IFSC | `ABCD0123456` (4 letters, `0`, 6 alphanumeric) — regex `^[A-Z]{4}0[A-Z0-9]{6}$` | Bank payouts |
| UPI ID | `name@bank` — regex `^[\w.\-]{2,256}@[a-zA-Z]{2,64}$` | Payouts/refunds |

## Numbers, dates, units

- Indian grouping: `12,34,56,789`. In JavaScript: `new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR', maximumFractionDigits: 0 }).format(1234567)` → `₹12,34,567`. In Python use `scripts/inr.py`.
- Dates: `DD/MM/YYYY` or `12 Jan 2027`; JS locale `en-IN`. Time zone `Asia/Kolkata` (IST, UTC+5:30, no daylight saving).
- Business hours: "Mon–Sat, 10 am–7 pm IST" is a common pattern; many businesses work Saturdays.
- Metric units, °C. Heights in feet/inches are common in everyday speech.

## UX defaults

- Design for a 360–400 px wide Android screen and slow 4G; ship light pages.
- Add **"Share on WhatsApp"** buttons on products, results and referral pages.
- Show **UPI** on payment screens with app icons; support COD for physical goods.
- Offer language switch (at least English + Hindi, plus the main regional language of the target market).
- Show support phone/WhatsApp and hours prominently.
- Indic fonts: Noto Sans Devanagari / Telugu / Tamil etc.; test conjuncts render correctly.
