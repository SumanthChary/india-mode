# Payments and checkout for India

## Order of payment options

1. **UPI** — show first. On mobile, use intent/app-switch (GPay, PhonePe, Paytm, BHIM, any UPI app). On desktop, show a QR code plus "Enter UPI ID".
2. **Cards** — debit cards matter as much as credit cards; show RuPay alongside Visa/Mastercard.
3. **Net banking** — still used by older and business buyers.
4. **Wallets / BNPL / EMI** — useful for higher-ticket items ("No-cost EMI from ₹1,250/month").
5. **COD (cash on delivery)** — for physical products, often the trust unlock for first-time buyers in tier-2/3. Consider a small COD fee or prepaid discount ("Pay online, save ₹50") to reduce returns (RTO).

## Subscriptions and recurring payments

- Recurring charges in India run on **e-mandates** under RBI rules: the customer registers a mandate (UPI AutoPay or card e-mandate) and may have to authenticate charges above a set value. Limits and rules are revised from time to time — check the current RBI/NPCI limits before quoting numbers.
- Copy should say **"Set up UPI AutoPay"** or "Auto-renews via UPI AutoPay — cancel anytime from your UPI app", not "we'll keep your card on file".
- Pre-debit notifications are part of the flow; tell users they'll get one.

## Gateways and processors (verify current availability)

- **Domestic gateways:** Razorpay, Cashfree, PhonePe Payment Gateway, PayU, Paytm, CCAvenue, Juspay (orchestration).
- **Selling abroad from India / merchant of record:** Paddle, Lemon Squeezy, Dodo Payments and similar handle global tax and payouts.
- **Stripe:** its India onboarding has been restricted in recent years — check current status before recommending it to an Indian business.
- Payouts in India need KYC (PAN, bank account, business proof). Mention this in setup guides; it is the step founders get stuck on.

## Checkout copy that works

- Button: **"Pay ₹499 securely"** (amount on the button builds trust).
- Under it: "UPI • Cards • Net banking • 100% secure payments via Razorpay" (use the actual gateway).
- After payment: "Payment successful! Your GST invoice has been emailed to you." + WhatsApp confirmation.
- Failure: UPI payments sometimes stay "pending". Say: "If money was debited, it will be auto-refunded within X working days or your order will be confirmed — no need to pay again." (Use the gateway's real timeline.)

## Developer notes

- Store amounts in **paise** (integer), not rupees with decimals. ₹499.00 = `49900`.
- Always verify webhook signatures; never trust the client-side "success" callback alone.
- Handle the `pending` state for UPI explicitly — don't mark it failed after a short timeout.
- Show prices in INR without decimals for whole rupees (`₹499`), with two decimals on invoices (`₹499.00`).
