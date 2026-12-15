# Pilot check: pairs where the hand label and the AI disagree

9 of 12 pilot pairs (P001 to P012). AI label = majority of 3 Gemini runs. Hand labels are unchanged from commit 269b792.

## P002: hand **Same**, AI **Different**
- `SG-SEC-01` (Personal Data Protection Act 2012, s 24): Put reasonable security in place to stop unauthorised access to personal data and loss of devices holding it.
- `MY-IND-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(2) (inserted by s 6 of Act A1727)): Tell affected people without unnecessary delay if significant harm is likely.
- AI reason: Duty A is a general obligation to implement security safeguards to protect personal data, whereas Duty B requires notifying data subjects when a breach causes significant harm.

## P005: hand **Different**, AI **Same**
- `SG-SEC-01` (Personal Data Protection Act 2012, s 24): Put reasonable security in place to stop unauthorised access to personal data and loss of devices holding it.
- `IN-SEC-01` (Digital Personal Data Protection Act 2023, s 8(5)): Take reasonable security safeguards to prevent breaches, including for processing done by your processors.
- AI reason: Both duties require organisations to take reasonable security safeguards to protect personal data in their possession or control from unauthorized access, breaches, or loss, without specifying a notification deadline.

## P006: hand **Partial**, AI **Same**
- `SG-SEC-01` (Personal Data Protection Act 2012, s 24): Put reasonable security in place to stop unauthorised access to personal data and loss of devices holding it.
- `IN-SEC-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 6(1)(a)-(d), (g)): Minimum security: encryption or masking, access control, access logs and monitoring, backups, and measures to make it all work.
- AI reason: Both duties require organisations to implement reasonable security safeguards to protect personal data against unauthorised access, loss, or similar risks without a specific reporting deadline.

## P007: hand **Same**, AI **Partial**
- `SG-SEC-01` (Personal Data Protection Act 2012, s 24): Put reasonable security in place to stop unauthorised access to personal data and loss of devices holding it.
- `IN-CTL-01` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 6(1)(f)): Contracts with processors must require them to take reasonable security safeguards.
- AI reason: Both duties relate to ensuring reasonable security safeguards for personal data, but Duty A is a general obligation to protect data against unauthorized access or loss, whereas Duty B specifically mandates contractual provisions when engaging a data processor.

## P008: hand **Same**, AI **Partial**
- `SG-NOT-01` (Personal Data Protection Act 2012, s 26C(2)): Once you suspect a breach, quickly assess whether it must be reported.
- `MY-NOT-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(1) (inserted by s 6 of Act A1727)): Report a breach to the PDP Commissioner as soon as practicable.
- AI reason: While both duties share the same theme (notifying the regulator) and trigger (reason to believe a breach occurred), Duty A requires assessing if the breach is notifiable in a reasonable and expeditious manner, whereas Duty B directly requires notifying the Commissioner as soon as practicable.

## P009: hand **Same**, AI **Partial**
- `SG-NOT-01` (Personal Data Protection Act 2012, s 26C(2)): Once you suspect a breach, quickly assess whether it must be reported.
- `MY-NOT-03` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 5.2, 5.3, 5.5): Check the breach against the significant-harm list (including over 1,000 people affected); if any applies, it is notifiable.
- AI reason: Both duties require the organization to conduct an assessment of a data breach against specific criteria to determine if notification is required, but Duty A sets a statutory trigger and timeline ('reasonable and expeditious') while Duty B outlines specific substantive criteria (harm criteria and a 1,000 affected subjects threshold) without a specified statutory deadline.

## P010: hand **Same**, AI **Different**
- `SG-NOT-01` (Personal Data Protection Act 2012, s 26C(2)): Once you suspect a breach, quickly assess whether it must be reported.
- `MY-IND-02` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 8.1, 9.1): Tell affected people within 7 days of reporting to the Commissioner.
- AI reason: Duty A requires assessing and notifying the regulator upon a belief of a breach, whereas Duty B requires notifying affected individuals within a specific deadline tied to the regulator's notification.

## P011: hand **Same**, AI **Different**
- `SG-NOT-01` (Personal Data Protection Act 2012, s 26C(2)): Once you suspect a breach, quickly assess whether it must be reported.
- `MY-IND-03` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 10.1, 10.2): The notice to people must explain what happened, likely effects, what was done, how to protect themselves and a contact.
- AI reason: Duty A requires the organisation to assess a potential breach to determine if notification is needed, whereas Duty B governs the specific content and manner of notifying individuals once a breach meets the harm threshold.

## P012: hand **Same**, AI **Different**
- `SG-NOT-01` (Personal Data Protection Act 2012, s 26C(2)): Once you suspect a breach, quickly assess whether it must be reported.
- `IN-SEC-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 6(1)(a)-(d), (g)): Minimum security: encryption or masking, access control, access logs and monitoring, backups, and measures to make it all work.
- AI reason: Duty A is about notifying the regulator of a suspected data breach, whereas Duty B concerns implementing technical security safeguards to protect personal data.
