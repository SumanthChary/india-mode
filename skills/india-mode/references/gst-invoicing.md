# GST and invoicing (India)

> Not tax advice. Rates and rules change by notification. Confirm the rate for the specific HSN/SAC code with the official GST rate finder or a Chartered Accountant before invoicing.

## Rate structure (GST 2.0, effective 22 September 2025)

| Slab | Typical use |
|---|---|
| 0% / exempt | Essentials, many basic foods, some education and healthcare services |
| 5% | Everyday goods moved down from 12%/18% (many FMCG items, some appliances) |
| **18%** | **Standard rate — most services, software, SaaS, IT, marketing, consulting, most consumer durables** |
| 40% | Luxury and "sin" goods (tobacco, pan masala, aerated/caffeinated drinks, larger cars) |

The older 12% and 28% slabs were largely removed. Some items (e.g. gold, diamonds) have special rates. Do not quote 12% or 28% as current without checking.

## Which tax applies

- **Supplier and place of supply in the same state** → **CGST + SGST**, split equally (18% = 9% + 9%).
- **Different states** (or a Union Territory) → **IGST** at the full rate (18%).
- **Export of services** (client outside India, paid in foreign currency) → generally zero-rated; exporters typically file a **LUT** (Letter of Undertaking) to export without paying IGST. Confirm conditions with a CA.

Use `python3 scripts/inr.py gst <amount> --rate 18 [--inclusive] [--interstate]` for exact splits.

## Registration basics (verify thresholds)

- Aggregate-turnover thresholds are ₹20 lakh for service providers (₹10 lakh in special-category states) and ₹40 lakh for goods suppliers in most states.
- Some businesses must register regardless of turnover (e.g. certain inter-state suppliers of goods, e-commerce sellers via marketplaces with exceptions, those under reverse charge). Freelancers exporting services often still register to claim refunds.
- Registered businesses get a **GSTIN**: 15 characters = 2-digit state code + 10-character PAN + entity number + `Z` (default) + checksum. Validate with `scripts/inr.py gstin <GSTIN>`.

## Common SAC codes for digital work (verify)

- `998314` — IT design and development services
- `998313` — IT consulting and support services
- `998361` — Advertising services
- `998365` — Sale of advertising space/time (digital)
- `998431` — Online content (on-line text, audio, video)
- `997331` — Licensing of software/computer programs

## What a tax invoice must contain (Rule 46, CGST Rules — summary)

1. Supplier name, address and **GSTIN**
2. **Invoice number** — consecutive, unique for the FY, max 16 characters (letters, digits, `-` and `/`), e.g. `INV/26-27/0042`
3. **Date of issue**
4. Recipient name and address; recipient **GSTIN** if registered
5. **Place of supply** (state name + code) for inter-state supplies
6. **HSN** (goods) or **SAC** (services) code
7. Description, quantity and unit, total value
8. Taxable value after discount
9. Rate and amount of **CGST/SGST** or **IGST**, shown separately
10. Whether tax is payable on **reverse charge**
11. Signature or digital signature of the supplier
Customary (not in Rule 46, but expected by Indian clients): total **in words** ("Rupees Fifty-nine Thousand Only") — use `scripts/inr.py words` — plus bank details and a UPI ID for payment.

E-invoicing (IRN + QR code) is mandatory above a turnover threshold — check the current limit if the business is mid-sized or larger.

## Invoice layout template

```
TAX INVOICE                                   Invoice No: INV/26-27/0042
                                              Date: 12 Jan 2027
[Supplier name]                               Place of supply: Karnataka (29)
[Address], Hyderabad, Telangana – 500032
GSTIN: 36XXXXXXXXXXXZX

Bill to: [Client name], [Address], Bengaluru, Karnataka – 560001
GSTIN: 29XXXXXXXXXXXZX

# | Description                    | SAC    | Qty | Rate      | Taxable value
1 | Website design & development   | 998314 | 1   | 50,000.00 | 50,000.00

                                   IGST @ 18%            9,000.00
                                   Total                ₹59,000.00
Amount in words: Fifty-nine thousand rupees only
Tax payable on reverse charge: No
Bank: [A/c name], [A/c no], IFSC [XXXX0000000] | UPI: name@bank
                                                  For [Supplier name]
                                                  Authorised signatory
```

(Telangana → Karnataka is inter-state, so IGST. Hyderabad client → CGST 9% + SGST 9%.)

## State codes (first two digits of GSTIN)

01 Jammu & Kashmir · 02 Himachal Pradesh · 03 Punjab · 04 Chandigarh · 05 Uttarakhand · 06 Haryana · 07 Delhi · 08 Rajasthan · 09 Uttar Pradesh · 10 Bihar · 11 Sikkim · 12 Arunachal Pradesh · 13 Nagaland · 14 Manipur · 15 Mizoram · 16 Tripura · 17 Meghalaya · 18 Assam · 19 West Bengal · 20 Jharkhand · 21 Odisha · 22 Chhattisgarh · 23 Madhya Pradesh · 24 Gujarat · 26 Dadra & Nagar Haveli and Daman & Diu · 27 Maharashtra · 29 Karnataka · 30 Goa · 31 Lakshadweep · 32 Kerala · 33 Tamil Nadu · 34 Puducherry · 35 Andaman & Nicobar Islands · 36 Telangana · 37 Andhra Pradesh · 38 Ladakh · 97 Other Territory
