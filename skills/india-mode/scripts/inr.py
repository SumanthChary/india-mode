#!/usr/bin/env python3
"""
inr.py — Indian number, money and tax helpers for the india-mode skill.

Pure Python 3 standard library. No network, no dependencies.

Commands
  format <amount> [--decimals N]          ₹12,34,567.50
  short  <amount>                         ₹12.5 crore / ₹4.5 lakh
  words  <amount>                         Twelve lakh thirty-four thousand ... rupees only
  gst    <amount> --rate R [--inclusive] [--interstate]
  gstin  <GSTIN>                          format + state + checksum validation
  ppp    <usd> --fx RATE [--factor F]     USD price -> India charm-price suggestions
  pin    <PINCODE>                        PIN code -> postal region (approx.)

Add --json to any command for machine-readable output.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

# --------------------------------------------------------------------------- #
# Indian digit grouping
# --------------------------------------------------------------------------- #

def _group_indian(int_digits: str) -> str:
    """'1234567' -> '12,34,567' (last 3 digits, then groups of 2)."""
    if len(int_digits) <= 3:
        return int_digits
    head, tail = int_digits[:-3], int_digits[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts) + "," + tail


def to_decimal(value) -> Decimal:
    if isinstance(value, Decimal):
        return value
    s = str(value).strip().replace(",", "").replace("₹", "").replace("Rs.", "").replace("Rs", "").strip()
    try:
        return Decimal(s)
    except InvalidOperation as exc:
        raise ValueError(f"Not a number: {value!r}") from exc


def q2(d: Decimal) -> Decimal:
    return d.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def format_inr(amount, decimals: int | None = None, symbol: bool = True) -> str:
    """Format with Indian grouping. decimals=None -> 0 if whole, else 2."""
    d = to_decimal(amount)
    neg = d < 0
    d = abs(d)
    if decimals is None:
        decimals = 0 if d == d.to_integral_value() else 2
    quant = Decimal(1).scaleb(-decimals) if decimals else Decimal(1)
    d = d.quantize(quant, rounding=ROUND_HALF_UP)
    s = f"{d:.{decimals}f}"
    int_part, _, frac = s.partition(".")
    out = _group_indian(int_part) + (("." + frac) if frac else "")
    out = ("₹" if symbol else "") + out
    return ("-" + out) if neg else out


def short_inr(amount) -> str:
    """₹12.5 crore, ₹4.5 lakh, ₹45,000. Keeps up to 2 decimals, trims zeros."""
    d = to_decimal(amount)
    neg = d < 0
    d = abs(d)

    def trim(x: Decimal) -> str:
        s = f"{q2(x):.2f}".rstrip("0").rstrip(".")
        int_part, _, frac = s.partition(".")
        return _group_indian(int_part) + (("." + frac) if frac else "")

    if d >= Decimal(10) ** 7:
        out = f"₹{trim(d / Decimal(10) ** 7)} crore"
    elif d >= Decimal(10) ** 5:
        out = f"₹{trim(d / Decimal(10) ** 5)} lakh"
    else:
        out = format_inr(d)
    return ("-" + out) if neg else out


# --------------------------------------------------------------------------- #
# Number to words (Indian system)
# --------------------------------------------------------------------------- #

_ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
         "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
         "seventeen", "eighteen", "nineteen"]
_TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]


def _two(n: int) -> str:
    if n < 20:
        return _ONES[n]
    t, o = divmod(n, 10)
    return _TENS[t] + ("-" + _ONES[o] if o else "")


def _three(n: int) -> str:
    h, r = divmod(n, 100)
    parts = []
    if h:
        parts.append(_ONES[h] + " hundred")
    if r:
        parts.append(_two(r))
    return " ".join(parts)


def int_to_words_indian(n: int) -> str:
    if n == 0:
        return "zero"
    if n < 0:
        return "minus " + int_to_words_indian(-n)
    parts = []
    crore, n = divmod(n, 10 ** 7)
    lakh, n = divmod(n, 10 ** 5)
    thousand, n = divmod(n, 1000)
    if crore:
        parts.append(int_to_words_indian(crore) + " crore")
    if lakh:
        parts.append(_two(lakh) + " lakh")
    if thousand:
        parts.append(_two(thousand) + " thousand")
    if n:
        parts.append(_three(n))
    return " ".join(parts)


def amount_in_words(amount) -> str:
    d = q2(to_decimal(amount))
    if d < 0:
        raise ValueError("Amount in words needs a non-negative amount")
    rupees = int(d)
    paise = int((d - rupees) * 100)
    text = int_to_words_indian(rupees) + (" rupee" if rupees == 1 else " rupees")
    if paise:
        text += " and " + int_to_words_indian(paise) + (" paisa" if paise == 1 else " paise")
    text += " only"
    return text[0].upper() + text[1:]


# --------------------------------------------------------------------------- #
# GST
# --------------------------------------------------------------------------- #

def gst_breakup(amount, rate, inclusive: bool = False, interstate: bool = False) -> dict:
    amt = to_decimal(amount)
    r = to_decimal(rate)
    if r < 0 or amt < 0:
        raise ValueError("Amount and rate must be non-negative")
    if inclusive:
        taxable = q2(amt * 100 / (100 + r))
        total = q2(amt)
        tax = total - taxable
    else:
        taxable = q2(amt)
        tax = q2(taxable * r / 100)
        total = taxable + tax
    result = {
        "taxable_value": str(taxable),
        "rate_percent": str(r.normalize()),
        "total_tax": str(tax),
        "total": str(total),
        "mode": "IGST" if interstate else "CGST+SGST",
    }
    if interstate:
        result["igst"] = str(tax)
    else:
        cgst = q2(tax / 2)
        result["cgst"] = str(cgst)
        result["sgst"] = str(tax - cgst)
        result["cgst_rate_percent"] = str((r / 2).normalize())
        result["sgst_rate_percent"] = str((r / 2).normalize())
    result["total_in_words"] = amount_in_words(total)
    return result


# --------------------------------------------------------------------------- #
# GSTIN
# --------------------------------------------------------------------------- #

STATE_CODES = {
    "01": "Jammu and Kashmir", "02": "Himachal Pradesh", "03": "Punjab", "04": "Chandigarh",
    "05": "Uttarakhand", "06": "Haryana", "07": "Delhi", "08": "Rajasthan", "09": "Uttar Pradesh",
    "10": "Bihar", "11": "Sikkim", "12": "Arunachal Pradesh", "13": "Nagaland", "14": "Manipur",
    "15": "Mizoram", "16": "Tripura", "17": "Meghalaya", "18": "Assam", "19": "West Bengal",
    "20": "Jharkhand", "21": "Odisha", "22": "Chhattisgarh", "23": "Madhya Pradesh",
    "24": "Gujarat", "25": "Daman and Diu (merged into 26)",
    "26": "Dadra and Nagar Haveli and Daman and Diu", "27": "Maharashtra",
    "28": "Andhra Pradesh (old code)", "29": "Karnataka", "30": "Goa", "31": "Lakshadweep",
    "32": "Kerala", "33": "Tamil Nadu", "34": "Puducherry", "35": "Andaman and Nicobar Islands",
    "36": "Telangana", "37": "Andhra Pradesh", "38": "Ladakh", "97": "Other Territory",
    "99": "Centre Jurisdiction",
}

_GSTIN_CHARS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
_GSTIN_RE = re.compile(r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$")


def gstin_checksum_char(first14: str) -> str:
    total = 0
    for i, ch in enumerate(first14):
        val = _GSTIN_CHARS.index(ch)
        product = val * (2 if i % 2 else 1)
        total += product // 36 + product % 36
    return _GSTIN_CHARS[(36 - total % 36) % 36]


def validate_gstin(gstin: str) -> dict:
    g = gstin.strip().upper()
    result = {"gstin": g, "valid": False, "errors": []}
    if len(g) != 15:
        result["errors"].append(f"Must be 15 characters (got {len(g)})")
        return result
    if not _GSTIN_RE.match(g):
        result["errors"].append(
            "Pattern must be: 2-digit state code + 10-char PAN + entity number + 'Z' + checksum")
        return result
    state = STATE_CODES.get(g[:2])
    if not state:
        result["errors"].append(f"Unknown state code {g[:2]}")
    expected = gstin_checksum_char(g[:14])
    if expected != g[14]:
        result["errors"].append(f"Checksum mismatch: last character should be {expected}")
    result.update({
        "state_code": g[:2],
        "state": state,
        "pan": g[2:12],
        "entity_number": g[12],
        "checksum_ok": expected == g[14],
    })
    result["valid"] = not result["errors"]
    return result


# --------------------------------------------------------------------------- #
# PPP / charm pricing
# --------------------------------------------------------------------------- #

CHARM_PRICES = [9, 19, 29, 49, 79, 99, 149, 199, 249, 299, 349, 399, 499, 599, 699, 799, 899,
                999, 1299, 1499, 1799, 1999, 2499, 2999, 3499, 3999, 4999, 5999, 6999, 7999,
                9999, 12999, 14999, 19999, 24999, 29999, 39999, 49999, 99999]


def ppp_suggest(usd, fx, factor=0.35) -> dict:
    usd_d, fx_d, f_d = to_decimal(usd), to_decimal(fx), to_decimal(factor)
    if fx_d <= 0 or usd_d < 0 or f_d <= 0:
        raise ValueError("usd must be >= 0, fx and factor must be > 0")
    straight = q2(usd_d * fx_d)
    raw = q2(straight * f_d)
    idx = min(range(len(CHARM_PRICES)), key=lambda i: abs(Decimal(CHARM_PRICES[i]) - raw))
    nearest = CHARM_PRICES[idx]
    lower = CHARM_PRICES[max(idx - 1, 0)]
    upper = CHARM_PRICES[min(idx + 1, len(CHARM_PRICES) - 1)]
    return {
        "usd_price": str(usd_d),
        "fx_rate": str(fx_d),
        "factor": str(f_d),
        "straight_conversion": format_inr(straight, 0),
        "ppp_adjusted_raw": format_inr(raw, 0),
        "suggestions": {
            "value": format_inr(lower),
            "balanced": format_inr(nearest),
            "premium": format_inr(upper),
        },
        "note": "Starting point only. Sanity-check against what Indian buyers pay for similar products, "
                "and show B2C prices inclusive of GST.",
    }


# --------------------------------------------------------------------------- #
# PIN code
# --------------------------------------------------------------------------- #

_PIN_FIRST = {
    "1": "North: Delhi, Haryana, Punjab, Himachal Pradesh, Jammu & Kashmir, Ladakh, Chandigarh",
    "2": "North: Uttar Pradesh, Uttarakhand",
    "3": "West: Rajasthan, Gujarat, Dadra & Nagar Haveli and Daman & Diu",
    "4": "West: Maharashtra, Goa, Madhya Pradesh, Chhattisgarh",
    "5": "South: Telangana, Andhra Pradesh, Karnataka",
    "6": "South: Tamil Nadu, Kerala, Puducherry, Lakshadweep",
    "7": "East: West Bengal, Odisha, North-East states, Sikkim, Andaman & Nicobar",
    "8": "East: Bihar, Jharkhand",
    "9": "Army Postal Service / Field Post Office",
}

_PIN_TWO = {
    "11": "Delhi", "12": "Haryana", "13": "Haryana", "14": "Punjab", "15": "Punjab",
    "16": "Punjab / Chandigarh", "17": "Himachal Pradesh", "18": "Jammu & Kashmir",
    "19": "Jammu & Kashmir / Ladakh",
    **{str(i): "Uttar Pradesh / Uttarakhand" for i in range(20, 29)},
    **{str(i): "Rajasthan" for i in range(30, 35)},
    **{str(i): "Gujarat" for i in range(36, 40)},
    **{str(i): "Maharashtra" for i in range(40, 45)},
    **{str(i): "Madhya Pradesh" for i in range(45, 49)},
    "49": "Chhattisgarh", "50": "Telangana",
    "51": "Andhra Pradesh", "52": "Andhra Pradesh", "53": "Andhra Pradesh",
    **{str(i): "Karnataka" for i in range(56, 60)},
    **{str(i): "Tamil Nadu" for i in range(60, 65)},
    **{str(i): "Kerala" for i in range(67, 70)},
    **{str(i): "West Bengal" for i in range(70, 75)},
    **{str(i): "Odisha" for i in range(75, 78)},
    "78": "Assam",
    "79": "North-East (Arunachal Pradesh, Manipur, Meghalaya, Mizoram, Nagaland, Tripura)",
    **{str(i): "Bihar / Jharkhand" for i in range(80, 86)},
}

_PIN_THREE = {
    "160": "Chandigarh", "194": "Ladakh", "396": "Gujarat / Dadra & Nagar Haveli and Daman & Diu",
    "403": "Goa", "605": "Puducherry / Tamil Nadu", "682": "Kerala / Lakshadweep",
    "737": "Sikkim", "744": "Andaman & Nicobar Islands",
}


def pin_lookup(pin: str) -> dict:
    p = pin.strip().replace(" ", "")
    if not re.fullmatch(r"[1-9][0-9]{5}", p):
        return {"pin": p, "valid": False, "error": "PIN code must be 6 digits and cannot start with 0"}
    return {
        "pin": p,
        "valid": True,
        "region": _PIN_FIRST[p[0]],
        "likely_state": _PIN_THREE.get(p[:3]) or _PIN_TWO.get(p[:2]) or _PIN_FIRST[p[0]],
        "note": "Approximate. Use an India Post PIN lookup for exact post office, district and state.",
    }


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def _print(result, as_json: bool):
    if as_json:
        print(json.dumps(result if isinstance(result, dict) else {"result": result},
                         ensure_ascii=False, indent=2))
    elif isinstance(result, dict):
        for k, v in result.items():
            if isinstance(v, dict):
                print(f"{k}:")
                for k2, v2 in v.items():
                    print(f"  {k2}: {v2}")
            else:
                print(f"{k}: {v}")
    else:
        print(result)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="inr.py", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", action="store_true", help="JSON output")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("format"); p.add_argument("amount"); p.add_argument("--decimals", type=int)
    p = sub.add_parser("short"); p.add_argument("amount")
    p = sub.add_parser("words"); p.add_argument("amount")
    p = sub.add_parser("gst"); p.add_argument("amount"); p.add_argument("--rate", required=True)
    p.add_argument("--inclusive", action="store_true"); p.add_argument("--interstate", action="store_true")
    p = sub.add_parser("gstin"); p.add_argument("gstin")
    p = sub.add_parser("ppp"); p.add_argument("usd"); p.add_argument("--fx", required=True)
    p.add_argument("--factor", default="0.35")
    p = sub.add_parser("pin"); p.add_argument("pin")

    # allow --json anywhere
    argv = list(sys.argv[1:] if argv is None else argv)
    as_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    args = ap.parse_args(argv)

    try:
        if args.cmd == "format":
            res = format_inr(args.amount, args.decimals)
        elif args.cmd == "short":
            res = short_inr(args.amount)
        elif args.cmd == "words":
            res = amount_in_words(args.amount)
        elif args.cmd == "gst":
            res = gst_breakup(args.amount, args.rate, args.inclusive, args.interstate)
            if not as_json:
                for key in ("taxable_value", "total_tax", "igst", "cgst", "sgst", "total"):
                    if key in res:
                        res[key] = format_inr(res[key], 2)
        elif args.cmd == "gstin":
            res = validate_gstin(args.gstin)
        elif args.cmd == "ppp":
            res = ppp_suggest(args.usd, args.fx, args.factor)
        elif args.cmd == "pin":
            res = pin_lookup(args.pin)
        else:  # pragma: no cover
            ap.error("unknown command")
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    _print(res, as_json)
    if isinstance(res, dict) and res.get("valid") is False:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
