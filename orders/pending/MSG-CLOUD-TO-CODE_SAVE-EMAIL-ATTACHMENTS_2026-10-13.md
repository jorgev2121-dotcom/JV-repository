# ORDER — save email attachments into job folders, and sweep Downloads + PaperPort

From: ☁️ Cloud · To: 🖥️ RAMBO (desktop) · 2026-10-13 · GREEN (copies into the job's own folder only; TRK/TUS certain from the address)

The cloud can read attachment text but cannot download the files. Please do the following.

## A. Save these attachments (exact match: 8621 Pasadena Blvd = TUS-26-1018)

Destination: `G:\My Drive\01-JOBS — ONE SOURCE OF TRUTH\TUS-26-1018 _ FOLIO-TBD _ 8621 Pasadena Blvd Pembroke Pines\04_Permits-and-Applications\`

1. Outlook, from tomtechengineer@gmail.com, 2026-10-12 3:55 PM ET, "Signed and seale4d plans and Certified As-built":
   - Save `A1.0_FLOOR-A1.0.pdf` as `2026-10-12 _ TUS-26-1018 _ Plans _ A1.0 Floor Signed-Sealed TomTech _ v1.pdf`.
   - Save `A2.0_ELEVATIONS-A2.0.pdf` as `2026-10-12 _ TUS-26-1018 _ Plans _ A2.0 Elevations Signed-Sealed TomTech _ v1.pdf`.
   - Save `Certified As-Built Letter 8621 Pasadena Boulevard.pdf` as `2026-10-12 _ TUS-26-1018 _ Engineering _ Certified As-Built Letter TomTech _ v1.pdf`.
2. Gmail, from jdrafters@gmail.com, 2026-10-12 1:35 PM ET, "Fwd: 8621 Pasadena Blvd". It carries the same two sheets, "digitally signed".
   - Compare them by SHA-256 with item 1.
   - If they are identical, do not save a duplicate.
   - If they differ, save them with `_ Julio-copy` added to the name.
3. Create a `.SEARCH.txt` sidecar for each saved file, and log every action in `_VERSION-LOG.md`.

## B. Sweep Downloads and PaperPort (RI-020; the cloud cannot see them)

1. List every file modified since 2026-10-01 in:
   - `C:\Users\JV\Downloads\`
   - both PaperPort folders
   - `C:\Users\JV\Desktop\`
2. Match each file against `inbox-sweep/WATCHLIST.md` (the copy on Drive is in Shared Folders for all LLMs).
3. Report the matches in `EXECUTED_RAMBO1_SAVE-EMAIL-ATTACHMENTS_2026-10-13.md` in the VTES-Outbox.
4. **Do not move anything from the sweep.** Report only.

Report: a count of files saved, the paths, the SHA-256 of each, and the sweep matches.

## C. Added by the 2026-10-13 13:18Z watch run

- TUS-26-1033 Medley: retrieve the PAID microfilm images for process X2027004874 (7265 NW 74 ST) from http://bldgappl.miamidade.gov/microfilm/AppointmentMaintenance.aspx before ~2026-11-11. Save them into the Medley job folder under `03_Research\Microfilm\`. No payment is needed; it is already paid.
- TRK-2026-1310 (Drive 1nW4BWBBxU3SJEZtKWawkIm-GJQoIv3BM): open the 2026-10-13 2:59 PM email from planstrack@miamidade.gov (tracking 3026170181), download the approved plan set from the county link, save into the job folder as a NEW file. Read-only on the county site; no payment.
- 2026-10-14 · TUS-26-1033 · Elio 18:00Z SharePoint link '2026013326-BatchPrint FIRE APPROVAL.pdf': open on the PC and save into the Medley folder 1m2zOt4hRY1H6ncRZDtqdotdQQYxvj3DM as a new file (link in inbox-sweep/ARRIVALS.md).
- 2026-10-21 · TUS-26-1018 (8621 Pasadena Blvd, Einar Suarez) · Julio Silva's 4:35 PM ET email "8621 Pasadena" (Outlook Jorge@TEAMUSASALES.COM, received 20:45Z) carries zip files of NOAs: open on the PC and save the attachments into Drive folder 1_ns65eLr8UwnboHsY92NmUTqsuBQ8YXI as NEW files (no overwrite, no unzip over existing). Confirm with Jorge which of the two TUS-26-1018 folders is active (other: 1CrEZ2WAjAzl7rWEMy_HK2tPE7FQG_Jt1).
- 2026-10-29 · UNSORTED (no TRK known; do not guess) · DCI Printing & Graphics email 'DCI' (Gmail thread 1a1888687e22259c, 16:31Z), 11 PDFs A to K: when the job is known, save them as NEW files into that job folder; until then hold them in the OPH holding area per orphan-onboarding.
- 2026-10-30 (cloud, 22:20Z): Unit 404 Bay Harbor (Reyna Jovel, 10000 W Bay Harbor Dr) email from Lucrecia Jovel, Outlook msg id AAMkAGRmNmE4NjI5...BDTJ83cAAA= (5:47 PM ET Fri), 10 PDF attachments (agreement + canceled check, compliance docs, plans, product approvals, GC license, business tax receipt, windloads, GL COI). Job/TRK not yet confirmed: please save the attachments as NEW files under the right job folder once Jorge confirms the job. Do not file against a fuzzy match.

- 2026-11-01T16:20Z · Plaza of Bal Harbour Unit 423 (window/door completion) · Outlook, Jorge@TeamUsaSales.com, from david@compumatik.com, sent 2026-11-01 10:19 AM EST, subject "PLAZA BAL HARBOUR #423" · 2 attachments: "423 - door.jpeg", "423 - .jpeg". Save into the Unit 423 job folder only after the TRK is confirmed from the folder path (no fuzzy match). Never overwrite.
- 2026-11-02 17:12Z · TRK-2026-1310 · save 'Inspection report DSS.pdf' from Frank Diaz Aleman's Outlook email of 11-02 11:40 AM ET (subject RE: C2026170181 – 10980 SW 202 Dr Unit 29 City comments response coordination) into the TRK-2026-1310 job folder. Copy only, rename nothing. Did it work?
- 2026-11-02 20:16Z · TRK-2026-1310 · REPLACES the 17:12Z item: save the NEWER 'report with photo Appendix' PDF from Frank Diaz Aleman's Outlook email of 11-02 2:37 PM ET (same thread) instead of the 11:40 AM one; copy only, rename nothing, keep both. Did it work?
- 2026-11-06T18:30Z · Plaza Unit 602 (permit BLC2025-0297) · Outlook, Jorge@TeamUsaSales.com, from miguel@mzsolutions.org, 17:27Z 11-06, subject 'Fwd: 602 PLAZA _ Permit APP & NOC_ out for signature' · 2 attachments: '602 PLAZA_PERM APP_ PLAZA 602 LLC.pdf', '602_NOC_Plaza _ GROSSMAN pdf.pdf'. Save into the Unit 602 job folder only after Jorge confirms the TRK from the folder path (no fuzzy match). Copy only, never overwrite. Did it work?
- 2026-11-07 Unit 307 Plaza (Albert Oiknine): Miguel Zaldivar email 11:27Z has a Mail Drop link to '307 - ALBERT OIKNINE TRS-1.pdf'. COPY ONLY once Jorge confirms the TRK; do not file against a fuzzy match.
- 2026-11-10T00:17Z · TRK-2026-1310 · save the fee-proposal PDF from Pedro Fiallo's Outlook email of 11-09 6:58 PM ET (same C2026170181 thread, to Miguel, Jorge copied) into the TRK-2026-1310 job folder. Copy only, rename nothing, do not sign. Did it work?
- 2026-11-10T23:17Z · TRK-2026-0708-JULIA LIKELY (confirm with Jorge first; do not file against a fuzzy match) · save the 2 PDFs from Jorge's self-sent Outlook message of 2026-11-10 22:50Z ('W9 Enrique Piwko - 2026-11-06.pdf; Authorization Letter - Piwko to Valdes.pdf') into the Julia job folder. Copy only, rename nothing, only after Jorge says the TRK is right. Did it work?
- 2026-11-13T16:36Z · TUS-26-1018 (8621 Pasadena, Einar) · save A1.0.pdf and A2.0.pdf from Julio Silva's Outlook email of 11-13 10:41 AM ET ('Re: 8621 Pasadena Blvd, Pembroke Pines: corrected page (FL29078)', Tomas cc'd) into the 'TUS-26-1018 _ FOLIO-TBD _ 8621 Pasadena Blvd Pembroke Pines' folder. Copy only, rename nothing, keep any older plan sheets. Did it work?
- 2026-11-15T23:17Z · TUS-26-1018 (8621 Pasadena, Einar) · save A2.0 SS.pdf and A1.0.pdf from Julio Silva's Outlook email of 11-15 6:02 PM ET ('Fwd: 8621 Pasadena Blvd, Pembroke Pines: corrected page (FL29078)', forwarding Tomas's signed-and-sealed email) into the 'TUS-26-1018 _ FOLIO-TBD _ 8621 Pasadena Blvd Pembroke Pines' folder. Copy only, rename nothing, keep the 11-13 sheets. Did it work?
- 2026-11-16T22:20Z · TUS-26-1018 (8621 Pasadena, Einar) · IF Jorge sends the MZ Solutions draft, the desktop may later copy its four PDFs (license card 2028, GL certificate, workers comp exemption, LBT) from Outlook Drafts/Sent into the Pasadena folder; copy only, rename nothing. Nothing to do until Jorge says yes. Did that make sense?
- 2026-11-17T18:20Z · TUS-26-1018 (8621 Pasadena, Einar) · Jorge now has the 18-file permit package as an UNSENT draft in Outlook Drafts (to PinesPermits at cgasolutions.com, saved 12:58 PM ET). IF Jorge sends it, the desktop may later copy the 18 attachments from Outlook Sent into the Pasadena folder; copy only, rename nothing. Nothing to do until Jorge sends. Did it get sent?
- 2026-11-17T20:20Z · UNMATCHED (no TRK, no job folder; do NOT file against a fuzzy match) · IF Jorge says Cary Cass is a new job, the desktop may save the 2 attachments ('7.25.14 CASS MIT. FORM.pdf', '7.25.14 CASS  MIT. PHOTO FORM.docx') from Jorge's Outlook email of 11-17 2:47 PM ET (from carycass@gmail.com, 'Fwd: Mitigation Package for Cary Cass') into the new job folder once a TRK exists. Nothing to do until Jorge answers. Is he a new job?
- 2026-11-17T22:20Z · TUS-26-1018 (8621 Pasadena, Einar) · UPDATE: Jorge submitted the permit ONLINE today (permit RO26-10796) and emailed Officer Libio the portal screenshots (Sent, 4:53 PM ET). The earlier 18-file draft line above is probably moot. IF Jorge says yes, the desktop may copy the portal screenshots and the 18 files from Outlook Sent/Drafts into the Pasadena folder; copy only, rename nothing. Nothing to do until Jorge says. Okay?
- 2026-11-19T15:19Z · TRK-2026-0708-JULIA (Julia's Place) · Natalie Baez 11-19 reply: attachments are the county guide (Jorge already has a copy from 2026-03-06) and a logo image. LOW PRIORITY: the desktop MAY save the guide into the job folder only if it is not already there; nothing else to save. No filing, no rename.
- 2026-11-25T05:17Z · TUS-26-1018 (8621 Pasadena, Einar) · Pembroke Pines invoice email INV-00151075 (Gmail 1a2111bd6be753f6, attachment Invoice_25-11-2026_00-08-54.pdf). The desktop MAY save the PDF into the Pasadena job folder (copy only, no rename, no payment). Job match probable, not verified.
- 2026-11-30 | TRK-2026-1667 | Outlook message from Miguel Zaldivar 20:14Z, forward about C2026170181 Unit 29 | attachment: PLF special inspections proposal PDF | desktop: save a COPY into the TRK-2026-1667 Unit 29 Drive folder (copy only; do not move, rename, sign or send anything)
- 2026-12-02T16:30Z · UNMATCHED (job not verified; do NOT file against a fuzzy match) · Gmail thread 1a237881d13aef29 'CERTIFICATES OF COMPLETION' from Raul.Chinea@miamidade.gov, 35 inline images (7 properties x 5 pages, SW 126 Ave / SW 219 St, folios 30-6913-017/018). IF Jorge says it is the Alec Valdes microfilm job (or names another job), the desktop may save a COPY of all 35 images into that job's Drive folder (copy only; no rename, no move, no reply to the County). Nothing to do until Jorge answers. Is it Alec's job?
- 2026-12-08 05:20Z Julia's Place (probable): please save the PDF attachment 'Inspection Worksheet (SSRS)_08-12-2026_00-05-41.pdf' from Outlook (Jorge@TEAMUSASALES.COM, 'Inspection Results for Inspection Number INSP-BND-059121-2026', received 05:06Z) into the Julia's Place job folder (Drive 15KM95sd22UzsRroDNwshRryfr2PqoH-t). Save only, no rename of existing files. Then tell cloud whether it says pass or fail. Did the save work, yes or no?
- 2026-12-08 16:16Z: Desktop, please open the County portal link from the Outlook email 'bond reduction request ... Bond 07501 ... Plat T-21852 was approved' (received 15:33Z, Jorge@TEAMUSASALES.COM), download the Plan Summary attachments into Drive folder 15KM95sd22UzsRroDNwshRryfr2PqoH-t (Julia's Place), and report pass or fail. Do not file anything else. Was this done? (yes/no)
- 2026-12-08 17:16Z: Desktop, please save the PDF 'MDC_CA_Invoice_SSRS (2).pdf' from the Outlook email 'RE: Julia's Place (T-21852) - docs for your review' (received 16:35Z, Natalie Baez, Jorge@TEAMUSASALES.COM mailbox copy to gmail) into Drive folder 15KM95sd22UzsRroDNwshRryfr2PqoH-t. Save only. Do not pay or reply. Report pass or fail.
- 2026-12-09T21:16Z JULIA (T-21852 / TRK-2026-0708-JULIA): please SAVE a copy of the County payment receipt for invoice I2027043001 (attachment on Jorge's 3:30 PM ET sent mail in thread 'Julia's Place (T-21852) - docs for your review') into the Julia's Place job folder under G:\My Drive\01-JOBS\. Copy only, no move, no rename, no delete. Do not record the amount.
- 2026-12-18 21:17Z TRK-2026-1667 (Unit 29): please SAVE a copy of the PDF attachment 'PLF Special Inspections Proposal' from the Outlook email 'RE: C2026170181 - 10980 SW 202 Dr Unit 29 - owner contact, Miguel copied - TRK-2026-1310' (received 21:14Z, Pedro Fiallo, Jorge@TEAMUSASALES.COM) into Drive folder 1rZBZDVN8NMVxYz7Y-5K9NtzqkXJ91bWY. Copy only, no move, no rename, no delete, do not record any amounts. Waits on Jorge's proceed. Was this done? (yes/no)
- 2026-12-22 16:17Z TRK-2026-1667 (Unit 29): please SAVE a copy of the nine PDF attachments (response letter, inspection report, Special Inspector form, CS, CR0.00_R1, CR0.01, CR1.00, CR2.00, CR3.00) from the Outlook email 'RE: C2026170181 - 10980 SW 202 Dr Unit 29 - owner contact, Miguel copied - TRK-2026-1310' (received 15:34Z, PLF admin, Jorge@TEAMUSASALES.COM) into Drive folder 1rZBZDVN8NMVxYz7Y-5K9NtzqkXJ91bWY. Copy only, no move, no rename, no delete, do not record amounts. WAITS ON JORGE'S YES (RED). Was this done? (yes/no)
