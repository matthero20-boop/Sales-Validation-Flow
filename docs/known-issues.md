# Known issues in the current blueprint

Found while documenting the export of 18 Dec 2026. The committed blueprint is unchanged.

1. **It only ever checks one hard-coded sale.** [2] searches column A for a fixed client name,
   and [12] fetches a fixed Close call ID. There's no trigger and no loop over the tracker,
   so every run re-checks the same test sale. To run it for real, search the rows that need
   validating (e.g. Closed Sale = yes and Invoice Paid empty), and take the call ID from the
   row or from the Close lead's latest call.
2. **"Paid" is written even when the client hasn't paid.** Both artwork branches [51] and [57]
   set *Invoice Paid* = `Paid`. The payment branch only runs when artwork is approved, so an
   unpaid order with no artwork approval stays marked `Paid`. Remove column O from [51]/[57]
   and let the payment branch run regardless of artwork.
3. **Payment is only checked after artwork approval.** The "Payemnt Check" route filter
   requires the artwork message, so unpaid orders without approval are never flagged.
4. **Call validation isn't wired in.** [13] fetches the transcript and summary, but nothing uses
   them. The QA agent [5] (with Iterator [14] and Parse JSON [8]) sits disconnected, and column N
   *Call Validation* is never written. See `prompts/call-qa-scorecard.md`.
5. **Printavo match is fragile.** Orders are searched by `{{21.contacts[].name}}` (all contact
   names joined) and filtered with *equal* against the same array, then only the first match
   `28.array[1]` is used. Leads with several contacts, or customers with several orders, can
   miss or pick the wrong order. Match on email, or on the Printavo invoice link already stored
   on the Close lead (`Printavo Invoice Link` custom field).
6. **Two different Close connections.** [12] and [21] use one Close account and [13] another.
   Use one so permissions match.
7. **QA prompt names the wrong company.** It calls VWN "a custom uniforms and sportswear
   company". The calls are XPA Gear's, so the prompt should describe XPA.
8. **Small things:**
   - Column A's header is a stray sentence ("I also see there's about 52."), so restore its name.
   - The tab name `July-Sep` is hard-coded and has to change each quarter.
   - The route name has a typo, "Payemnt Check".
   - Parse JSON [8] uses a placeholder data structure.
