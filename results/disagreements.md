# Pairs where Anam's hand label and the AI disagree

38 of 64 pairs. AI label = majority of 3 Gemini runs. Hand labels were committed blind in 269b792 and are not changed here.

If you re-check any pair, record the new label as a second pass (keep the blind labels in git history) so the README can report both.

## P002: you said **Same**, AI said **Different**
- `SG-SEC-01` (Personal Data Protection Act 2012, s 24): Put reasonable security in place to stop unauthorised access to personal data and loss of devices holding it.
- `MY-IND-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(2) (inserted by s 6 of Act A1727)): Tell affected people without unnecessary delay if significant harm is likely.
- AI reason: Duty A is a general obligation to implement security safeguards to protect personal data, whereas Duty B requires notifying data subjects when a breach causes significant harm.

## P005: you said **Different**, AI said **Same**
- `SG-SEC-01` (Personal Data Protection Act 2012, s 24): Put reasonable security in place to stop unauthorised access to personal data and loss of devices holding it.
- `IN-SEC-01` (Digital Personal Data Protection Act 2023, s 8(5)): Take reasonable security safeguards to prevent breaches, including for processing done by your processors.
- AI reason: Both duties require organisations to take reasonable security safeguards to protect personal data in their possession or control from unauthorized access, breaches, or loss, without specifying a notification deadline.

## P006: you said **Partial**, AI said **Same**
- `SG-SEC-01` (Personal Data Protection Act 2012, s 24): Put reasonable security in place to stop unauthorised access to personal data and loss of devices holding it.
- `IN-SEC-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 6(1)(a)-(d), (g)): Minimum security: encryption or masking, access control, access logs and monitoring, backups, and measures to make it all work.
- AI reason: Both duties require organisations to implement reasonable security safeguards to protect personal data against unauthorised access, loss, or similar risks without a specific reporting deadline.

## P007: you said **Same**, AI said **Partial**
- `SG-SEC-01` (Personal Data Protection Act 2012, s 24): Put reasonable security in place to stop unauthorised access to personal data and loss of devices holding it.
- `IN-CTL-01` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 6(1)(f)): Contracts with processors must require them to take reasonable security safeguards.
- AI reason: Both duties relate to ensuring reasonable security safeguards for personal data, but Duty A is a general obligation to protect data against unauthorized access or loss, whereas Duty B specifically mandates contractual provisions when engaging a data processor.

## P008: you said **Same**, AI said **Partial**
- `SG-NOT-01` (Personal Data Protection Act 2012, s 26C(2)): Once you suspect a breach, quickly assess whether it must be reported.
- `MY-NOT-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(1) (inserted by s 6 of Act A1727)): Report a breach to the PDP Commissioner as soon as practicable.
- AI reason: While both duties share the same theme (notifying the regulator) and trigger (reason to believe a breach occurred), Duty A requires assessing if the breach is notifiable in a reasonable and expeditious manner, whereas Duty B directly requires notifying the Commissioner as soon as practicable.

## P009: you said **Same**, AI said **Partial**
- `SG-NOT-01` (Personal Data Protection Act 2012, s 26C(2)): Once you suspect a breach, quickly assess whether it must be reported.
- `MY-NOT-03` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 5.2, 5.3, 5.5): Check the breach against the significant-harm list (including over 1,000 people affected); if any applies, it is notifiable.
- AI reason: Both duties require the organization to conduct an assessment of a data breach against specific criteria to determine if notification is required, but Duty A sets a statutory trigger and timeline ('reasonable and expeditious') while Duty B outlines specific substantive criteria (harm criteria and a 1,000 affected subjects threshold) without a specified statutory deadline.

## P010: you said **Same**, AI said **Different**
- `SG-NOT-01` (Personal Data Protection Act 2012, s 26C(2)): Once you suspect a breach, quickly assess whether it must be reported.
- `MY-IND-02` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 8.1, 9.1): Tell affected people within 7 days of reporting to the Commissioner.
- AI reason: Duty A requires assessing and notifying the regulator upon a belief of a breach, whereas Duty B requires notifying affected individuals within a specific deadline tied to the regulator's notification.

## P011: you said **Same**, AI said **Different**
- `SG-NOT-01` (Personal Data Protection Act 2012, s 26C(2)): Once you suspect a breach, quickly assess whether it must be reported.
- `MY-IND-03` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 10.1, 10.2): The notice to people must explain what happened, likely effects, what was done, how to protect themselves and a contact.
- AI reason: Duty A requires the organisation to assess a potential breach to determine if notification is needed, whereas Duty B governs the specific content and manner of notifying individuals once a breach meets the harm threshold.

## P012: you said **Same**, AI said **Different**
- `SG-NOT-01` (Personal Data Protection Act 2012, s 26C(2)): Once you suspect a breach, quickly assess whether it must be reported.
- `IN-SEC-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 6(1)(a)-(d), (g)): Minimum security: encryption or masking, access control, access logs and monitoring, backups, and measures to make it all work.
- AI reason: Duty A is about notifying the regulator of a suspected data breach, whereas Duty B concerns implementing technical security safeguards to protect personal data.

## P014: you said **Different**, AI said **Partial**
- `SG-NOT-01` (Personal Data Protection Act 2012, s 26C(2)): Once you suspect a breach, quickly assess whether it must be reported.
- `IN-NOT-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 7(2)(a)): Give the Board a first description of the breach without delay.
- AI reason: Both duties require notifying the regulator of a personal data breach, but Duty A triggers an assessment upon having reason to believe a breach occurred with a 'reasonable and expeditious' deadline, whereas Duty B requires immediate notification upon becoming aware of any breach with a specific content requirement.

## P015: you said **Different**, AI said **Partial**
- `SG-NOT-02` (PDPC Guide on Managing and Notifying Data Breaches under the PDPA (15 Mar 2021), para on assessment timeline (p 22)): Finish the breach assessment within 30 calendar days.
- `MY-NOT-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(1) (inserted by s 6 of Act A1727)): Report a breach to the PDP Commissioner as soon as practicable.
- AI reason: Both duties require notifying the regulator upon having reason to believe a breach occurred, but Singapore specifies a strict 30-calendar-day deadline for assessment whereas Malaysia requires notification 'as soon as practicable'.

## P016: you said **Different**, AI said **Partial**
- `SG-NOT-02` (PDPC Guide on Managing and Notifying Data Breaches under the PDPA (15 Mar 2021), para on assessment timeline (p 22)): Finish the breach assessment within 30 calendar days.
- `MY-NOT-04` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 7.5, 7.7): You may send missing details in phases within 30 days; explain any late report with evidence.
- AI reason: Duty A specifies a 30-day timeline for assessing whether a breach is notifiable, while Duty B refers to a 30-day timeline for providing subsequent phased information or justifying a late notification.

## P018: you said **Different**, AI said **Partial**
- `SG-NOT-02` (PDPC Guide on Managing and Notifying Data Breaches under the PDPA (15 Mar 2021), para on assessment timeline (p 22)): Finish the breach assessment within 30 calendar days.
- `IN-NOT-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 7(2)(a)): Give the Board a first description of the breach without delay.
- AI reason: Both duties require notifying the regulator of a personal data breach, but Duty A allows up to 30 days for a preliminary assessment following a trigger of 'reason to believe', whereas Duty B mandates notification 'without delay' upon becoming aware of 'any personal data breach'.

## P022: you said **Different**, AI said **Partial**
- `SG-REC-01` (PDPC Guide on Managing and Notifying Data Breaches under the PDPA (15 Mar 2021), p 22): Keep a written record of every step taken in assessing the breach.
- `MY-REC-01` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 14.1, 14.3): Keep a breach register, including non-reported breaches, for at least 2 years.
- AI reason: Both duties require maintaining records of data breaches, but Duty A focuses on documenting the assessment steps for any suspected breach without a specified retention period, whereas Duty B requires keeping a formal register of all breaches for at least two years.

## P027: you said **Different**, AI said **Same**
- `SG-CTL-01` (Personal Data Protection Act 2012, s 26C(3)(a)): A processor must tell the organisation it works for about the breach without undue delay.
- `MY-CTL-01` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 12.1, 12.2): Your contracts must make processors tell you about breaches promptly and help you respond.
- AI reason: Both duties mandate that a data processor/intermediary must notify the data controller upon discovering a data breach, using comparable timing standards (without undue delay vs promptly).

## P031: you said **Different**, AI said **Partial**
- `SG-NOT-03` (Personal Data Protection Act 2012, s 26D(1)): Report a notifiable breach to the PDPC within 3 calendar days of deciding it is notifiable.
- `MY-NOT-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(1) (inserted by s 6 of Act A1727)): Report a breach to the PDP Commissioner as soon as practicable.
- AI reason: Both duties require notifying the respective national regulator about a personal data breach, but they differ significantly in their triggers (SG requires an assessment of significant harm or scale, whereas MY applies upon having reason to believe a breach occurred) and deadlines (SG specifies a strict 3 calendar day limit, while MY requires notification 'as soon as practicable').

## P032: you said **Different**, AI said **Partial**
- `SG-NOT-03` (Personal Data Protection Act 2012, s 26D(1)): Report a notifiable breach to the PDPC within 3 calendar days of deciding it is notifiable.
- `MY-NOT-02` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 6.1, 6.2): Report to the Commissioner within 72 hours, counted from when a preliminary check confirms the breach.
- AI reason: Both duties require notifying the regulator of a data breach, but they differ in the notification trigger thresholds (500 vs. 1,000 individuals) and the deadline calculation (3 calendar days from assessment vs. 72 hours from occurrence).

## P033: you said **Different**, AI said **Partial**
- `SG-NOT-03` (Personal Data Protection Act 2012, s 26D(1)): Report a notifiable breach to the PDPC within 3 calendar days of deciding it is notifiable.
- `IN-NOT-01` (Digital Personal Data Protection Act 2023, s 8(6)): Report every personal data breach to the Data Protection Board.
- AI reason: Both duties require notifying the regulator of a personal data breach, but they differ significantly in their triggers (Singapore requires significant harm or 500+ individuals, whereas India requires notification for any breach) and deadlines.

## P036: you said **Different**, AI said **Partial**
- `SG-NOT-04` (Personal Data Protection (Notification of Data Breaches) Regulations 2021, reg 5): The PDPC report must contain the facts, scale, data involved, likely harm, actions taken and a contact.
- `IN-NOT-01` (Digital Personal Data Protection Act 2023, s 8(6)): Report every personal data breach to the Data Protection Board.
- AI reason: Both duties require notifying the regulator of a personal data breach, but they have different triggers and scope (SG requires a 'notifiable breach' based on harm, whereas IN requires notification for any personal data breach).

## P037: you said **Different**, AI said **Partial**
- `SG-IND-01` (Personal Data Protection Act 2012, s 26D(2)): Tell each affected person, at the same time as or after telling the PDPC.
- `MY-IND-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(2) (inserted by s 6 of Act A1727)): Tell affected people without unnecessary delay if significant harm is likely.
- AI reason: Both duties require notifying affected individuals when a data breach causes significant harm, but they differ in their specific deadlines and procedural requirements.

## P038: you said **Different**, AI said **Partial**
- `SG-IND-01` (Personal Data Protection Act 2012, s 26D(2)): Tell each affected person, at the same time as or after telling the PDPC.
- `MY-IND-02` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 8.1, 9.1): Tell affected people within 7 days of reporting to the Commissioner.
- AI reason: Both duties require notifying affected individuals when there is a risk of significant harm, but they differ in their specific deadlines and procedural requirements.

## P039: you said **Different**, AI said **Partial**
- `SG-IND-01` (Personal Data Protection Act 2012, s 26D(2)): Tell each affected person, at the same time as or after telling the PDPC.
- `IN-IND-01` (Digital Personal Data Protection Act 2023, s 8(6)): Tell every affected person about any personal data breach.
- AI reason: Both duties require notifying affected individuals about a data breach, but Duty A has a high harm trigger ('significant harm likely') while Duty B applies to any personal data breach without a harm threshold.

## P041: you said **Different**, AI said **Same**
- `SG-IND-02` (Personal Data Protection (Notification of Data Breaches) Regulations 2021, reg 6): The notice to people must explain what happened, what data, likely harm, what was done, how they can protect themselves, and who to contact.
- `MY-IND-03` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 10.1, 10.2): The notice to people must explain what happened, likely effects, what was done, how to protect themselves and a contact.
- AI reason: Both duties require notifying affected individuals when a data breach is likely to cause significant harm, and both require nearly identical content in the notification without specifying a strict numeric deadline.

## P042: you said **Different**, AI said **Partial**
- `SG-IND-02` (Personal Data Protection (Notification of Data Breaches) Regulations 2021, reg 6): The notice to people must explain what happened, what data, likely harm, what was done, how they can protect themselves, and who to contact.
- `IN-IND-01` (Digital Personal Data Protection Act 2023, s 8(6)): Tell every affected person about any personal data breach.
- AI reason: Both duties require notifying affected individuals about a data breach, but Duty A has a 'significant harm likely' trigger whereas Duty B applies to any personal data breach.

## P043: you said **Different**, AI said **Partial**
- `SG-IND-02` (Personal Data Protection (Notification of Data Breaches) Regulations 2021, reg 6): The notice to people must explain what happened, what data, likely harm, what was done, how they can protect themselves, and who to contact.
- `IN-IND-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 7(1)): Tell each affected person without delay, in plain language: what happened, likely effects, what you did, what they can do, and a contact.
- AI reason: Both duties require notifying affected individuals about a data breach with similar content requirements, but they differ significantly in their triggers (SG requires significant harm, whereas IN requires any breach) and deadlines (SG has no specified timeframe in the text, while IN requires notification 'without delay').

## P044: you said **Different**, AI said **Partial**
- `SG-IND-03` (Personal Data Protection Act 2012, s 26D(5)): You need not notify people if remedial action or prior protection (e.g. encryption) makes significant harm unlikely.
- `MY-IND-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(2) (inserted by s 6 of Act A1727)): Tell affected people without unnecessary delay if significant harm is likely.
- AI reason: Duty A provides an exception or mitigation rule exempting organizations from notifying individuals if measures render significant harm unlikely, whereas Duty B establishes the actual positive obligation and trigger for data controllers to notify data subjects when significant harm is likely.

## P047: you said **Different**, AI said **Same**
- `MY-SEC-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 9(1) (amended by s 5 of Act A1727)): Controllers and processors must take practical steps to protect personal data from loss, misuse and unauthorised access.
- `IN-SEC-01` (Digital Personal Data Protection Act 2023, s 8(5)): Take reasonable security safeguards to prevent breaches, including for processing done by your processors.
- AI reason: Both duties impose a foundational obligation on data controllers/fiduciaries and processors to implement security safeguards to protect personal data from breaches and unauthorized access, without a specific incident-reporting deadline.

## P048: you said **Different**, AI said **Same**
- `MY-SEC-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 9(1) (amended by s 5 of Act A1727)): Controllers and processors must take practical steps to protect personal data from loss, misuse and unauthorised access.
- `IN-SEC-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 6(1)(a)-(d), (g)): Minimum security: encryption or masking, access control, access logs and monitoring, backups, and measures to make it all work.
- AI reason: Both duties impose an ongoing, general obligation on data controllers or fiduciaries to implement appropriate technical and organisational security measures to protect personal data.

## P052: you said **Different**, AI said **Partial**
- `MY-NOT-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(1) (inserted by s 6 of Act A1727)): Report a breach to the PDP Commissioner as soon as practicable.
- `IN-NOT-01` (Digital Personal Data Protection Act 2023, s 8(6)): Report every personal data breach to the Data Protection Board.
- AI reason: Both duties require notifying the regulator of a personal data breach, but they differ in their specific triggers and deadlines for notification.

## P053: you said **Different**, AI said **Partial**
- `MY-NOT-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(1) (inserted by s 6 of Act A1727)): Report a breach to the PDP Commissioner as soon as practicable.
- `IN-NOT-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 7(2)(a)): Give the Board a first description of the breach without delay.
- AI reason: Both duties require notifying the respective national regulator about a personal data breach, but they use different triggers ("reason to believe" versus "on becoming aware") and distinct phrasing for the deadlines ("as soon as practicable" versus "without delay").

## P054: you said **Different**, AI said **Partial**
- `MY-NOT-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(1) (inserted by s 6 of Act A1727)): Report a breach to the PDP Commissioner as soon as practicable.
- `IN-NOT-03` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 7(2)(b)): Send the Board a detailed report within 72 hours of becoming aware.
- AI reason: Both duties require notifying the regulator of a personal data breach, but they differ significantly in their deadlines and triggers (Malaysia requires notice 'as soon as practicable' upon 'reason to believe', whereas India specifies a strict 72-hour deadline upon 'becoming aware').

## P055: you said **Different**, AI said **Partial**
- `MY-NOT-02` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 6.1, 6.2): Report to the Commissioner within 72 hours, counted from when a preliminary check confirms the breach.
- `IN-NOT-03` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 7(2)(b)): Send the Board a detailed report within 72 hours of becoming aware.
- AI reason: Both duties require notifying the regulator within 72 hours, but they have different triggers: Duty A requires notification only for breaches involving significant harm or more than 1,000 data subjects, whereas Duty B requires notification for any personal data breach.

## P057: you said **Different**, AI said **Partial**
- `MY-NOT-04` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 7.5, 7.7): You may send missing details in phases within 30 days; explain any late report with evidence.
- `IN-NOT-03` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 7(2)(b)): Send the Board a detailed report within 72 hours of becoming aware.
- AI reason: Both duties require notifying the regulator of a personal data breach with detailed information, but they have different triggers (notifiable breach vs any breach), distinct timeframes, and focus on follow-up phases versus a comprehensive 72-hour report.

## P060: you said **Different**, AI said **Partial**
- `MY-IND-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(2) (inserted by s 6 of Act A1727)): Tell affected people without unnecessary delay if significant harm is likely.
- `IN-IND-01` (Digital Personal Data Protection Act 2023, s 8(6)): Tell every affected person about any personal data breach.
- AI reason: Both duties require notifying affected individuals of a personal data breach, but they differ in their trigger thresholds: Duty A requires significant harm, whereas Duty B applies to any breach without a harm threshold.

## P061: you said **Different**, AI said **Partial**
- `MY-IND-01` (Personal Data Protection Act 2010 (Act 709), as amended by Act A1727, s 12B(2) (inserted by s 6 of Act A1727)): Tell affected people without unnecessary delay if significant harm is likely.
- `IN-IND-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 7(1)): Tell each affected person without delay, in plain language: what happened, likely effects, what you did, what they can do, and a contact.
- AI reason: Both duties require notifying the affected individuals of a personal data breach, but Duty A is triggered only when there is likely 'significant harm', whereas Duty B is triggered by 'any personal data breach'.

## P062: you said **Different**, AI said **Partial**
- `MY-IND-02` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 8.1, 9.1): Tell affected people within 7 days of reporting to the Commissioner.
- `IN-IND-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 7(1)): Tell each affected person without delay, in plain language: what happened, likely effects, what you did, what they can do, and a contact.
- AI reason: Both duties require notifying affected individuals about a data breach, but they differ significantly in their triggers (significant harm versus any breach) and deadlines (7 days after notifying the commissioner versus without delay).

## P063: you said **Different**, AI said **Partial**
- `MY-IND-03` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 10.1, 10.2): The notice to people must explain what happened, likely effects, what was done, how to protect themselves and a contact.
- `IN-IND-02` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 7(1)): Tell each affected person without delay, in plain language: what happened, likely effects, what you did, what they can do, and a contact.
- AI reason: Both duties require notifying affected individuals with similar content, but they have different triggers (significant harm likely in Malaysia versus any breach in India) and different deadlines (unspecified in Malaysia versus without delay in India).

## P064: you said **Different**, AI said **Partial**
- `MY-REC-01` (PDP Guideline on Data Breach Notification (v1.0, 25 Feb 2025), para 14.1, 14.3): Keep a breach register, including non-reported breaches, for at least 2 years.
- `IN-REC-01` (Digital Personal Data Protection Rules 2025 (G.S.R. 846(E)), r 6(1)(e)): Keep access logs (and related personal data) for one year to investigate breaches.
- AI reason: Both duties mandate the retention of breach-related records, but Duty A requires keeping a breach register for 2 years specifically for the Malaysian PDP Commissioner, whereas Duty B requires keeping logs and personal data for 1 year for detection and investigation under Indian rules.
