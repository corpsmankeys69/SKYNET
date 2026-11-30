"""Guide config: AMB BCMA (Bar Code Medication Administration) Tip Sheet (source: AMB_BCMA_Tip_Sheet.docx, v.3 2024.1231 EYL)."""
TITLE = 'AMB BCMA (Bar Code Medication Administration) Tip Sheet'
HEADER_TITLE = 'AMB BCMA (Bar Code Medication Administration) Tip Sheet'   # source header; template's "Quick Start Guide" suffix dropped
APP_AUD = 'Ambulatory | Clinicians'
LINKS = {}
CONTENT = [
 ('h1', 'AMB BCMA (Bar Code Medication Administration) Tip Sheet'),

 ('h2', 'Using BCMA for Clinic-Administered Medications'),
 ('step', 'Log in to the appropriate ((blank)) department.'),
 ('step', 'Double-click the patient from the multi-provider schedule to access the current visit.'),
 ('step', 'Navigate to the MAR and ensure the patient has active medication orders.'),
 ('step', 'Complete the appropriate patient & medication safety verifications and scan the barcode on the medication.'),
 ('tip', 'Prefilled syringes will sometimes contain a linear and square barcode. While both are acceptable, the **square** barcode will auto-populate more details into the MAR.'),
 ('shot', '[[Image: prefilled syringe with a linear and a square barcode]]'),
 ('step', 'Administer the medication to the patient if the scan is accepted.'),
 ('step', 'Notice that certain medication details pre-populate with scanning. Once medication administration is finished, ensure all remaining appropriate documentation is complete and click Accept.'),
 ('tip', 'If point of care scanning is not feasible, the recommended workflow is to scan the medication and complete documentation immediately before it is administered to the patient.'),
 ('shot', '[[Screenshot: MAR with Order Information, Administration Details and Immunization Info after scanning]]'),
 ('note', 'Besides the NDC, other medication details (Lot number, expiration date, etc.) that populate will depend on the manufacturer. Please ensure all details are documented before navigating away from the MAR.'),

 ('h2', 'Editing an Administration', 'pagebreak'),
 ('step', 'If you need to modify an administration, click on the green bar under the desired medication.'),
 ('shot', '[[Screenshot: Completed Medications with the green administration bar outlined]]'),
 ('step', 'Select an Override reason and click “Override”.'),
 ('shot', '[[Screenshot: “This order has been completed” window with the Override reason field]]'),
 ('step', 'Select the “Edit Administration” check box in the bottom left corner. Click Accept once your modifications are complete.'),
 ('shot', '[[Screenshot: Administration Details with the Edit Administration check box outlined]]'),

 ('h3', 'Adding a New Due Action'),
 ('p', 'If you’ve modified an administration with the actions of **Unchart** or **Not Given,** you can add a new Due action to allow for easier future identification that the medication may still be due for administration.'),
 ('step', 'Select the New Administration button.'),
 ('shot', '[[Screenshot: medication row with the New Administration button outlined]]'),
 ('step', 'Select “Due” as your action and input an updated due Date and Time as appropriate.'),
 ('shot', '[[Screenshot: Administration Details with Due selected in the Action list]]'),
 ('step', 'Click Accept once complete.'),

 ('h2', 'Scanning Multidose Medications or Packaging That Does Not Match the Ordered Dose', 'pagebreak'),
 ('p', 'If after scanning the medication, it does not match the ordered dose and you receive a **Greater than ordered** alert, click on “Partial Package” for the dose to revert to the ordered dose rather than the package dose to accurately reflect the dose being administered.'),
 ('shot0', '[[Screenshot: Administration Details with the Greater than ordered alert and the Partial Package button outlined]]'),
]
