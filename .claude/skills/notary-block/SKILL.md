---
name: notary-block
description: Florida notary certificate wording with square check boxes. Use whenever a document involves a notary - notarize, notarized, notary block, acknowledgment, jurat, sworn, affidavit, affirmation, power of attorney, witnesses, hold harmless, lien release, permit application for signature.
---

# Notary block: square boxes, always

Owner directive NOTARY-SQUARE-BOXES-01, Jorge, 2026-12-21.

**Every choice in a notary certificate is a square box (the character ☐, U+2610). Never brackets, braces or parentheses.**

Why: it matches the printed Florida short forms (section 117.05(13), F.S.). The statute asks for "substantially the same form"; the square is the owner's rule. The statute page itself was not opened from the cloud on 2026-12-21 (site blocked).

## Acknowledgment (signer acknowledges; used for a power of attorney)

STATE OF FLORIDA
COUNTY OF ______________

The foregoing instrument was acknowledged before me by means of ☐ physical presence or ☐ online notarization, this ____ day of ______________, 20____, by ______________ (name of signer), who is ☐ personally known to me or ☐ has produced ______________ as identification.

Notary Public signature, print name, commission expiration, seal.

## Jurat (signer swears; used for an affidavit)

STATE OF FLORIDA
COUNTY OF ______________

Sworn to (or affirmed) and subscribed before me by means of ☐ physical presence or ☐ online notarization, this ____ day of ______________, 20____, by ______________ (name of signer), who is ☐ personally known to me or ☐ has produced ______________ as identification.

Notary Public signature, print name, commission expiration, seal.

## Making the file

1. PDF with reportlab: the built-in Times and Helvetica fonts have no square. Register DejaVuSans (Windows: Segoe UI Symbol) and wrap each square in that font.
2. Before delivering, run `python3 check_notary_boxes.py FILE` and look at the rendered page: the square must be visible.
Keep each square on the same line as its words (use a non-breaking space).
3. Do not retype County or agency printed forms. Fill them as issued.
4. The notary marks the box, and seals only after every blank is filled and the signer has signed in front of them.
