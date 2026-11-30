"""Guide config: Health Maintenance Follow up dates (source: AMB Clinican Practitioner Health Maintenance follow up.docx, v.1 09.23.2021)."""
TITLE = 'Health Maintenance Follow up dates'
HEADER_TITLE = 'Health Maintenance Follow up dates'      # source header; template's "Quick Start Guide" suffix dropped
APP_AUD = 'Ambulatory | All'
LINKS = {}
CONTENT = [
 ('h1', 'Health Maintenance Follow up dates'),

 ('h2', 'Health Maintenance Follow up'),
 ('p', 'Often a new result directly affects when a Health Maintenance topic’s next follow-up should occur.'),
 ('p', 'For example, suppose a patient has a colonoscopy with an **abnormal result** and their specialist recommends the patient have another colonoscopy in five years instead of the usual ten.'),
 ('p', 'To ensure that clinicians proactively review the topic’s next due date in cases like this, the topic is now flagged as requiring additional review when a new result, order, or external procedure completion for the topic occurs.'),
 ('p', 'There are several locations where you can access this information and update as applicable. When a topic follow-up needs review, the topic appears with a tentative status, like **"Tentatively due on <date>."** Clinicians review the topic to confirm or change the topic’s follow-up date based on the information that completed the topic, like a new result.'),
 ('step', 'Results In Basket messages show which Health Maintenance topics were completed by result. Clinicians can mark these as **DONE** to confirm the follow up dates for the topic with a tentative status, or open the Address Topic window to change the follow up dates as needed.'),
 ('shot', '[[Screenshot: Results In Basket message with the Tentatively due on banner (1) and the Address Topic button]]'),
 ('step', 'Topics with a tentative status also appear in the **Health Maintenance Activity** and the patient’s **Storyboard**.'),
 ('shot', '[[Screenshot: Health Maintenance activity with the Tentatively due on status (2) outlined]]'),
 ('bullet', 'If you verify the default follow-up for the topic shown is **appropriate**, click **Reviewed** in the message toolbar to clear the topic’s tentative status.'),
 ('bullet', 'If you **need to change** the follow-up for the topic, click **Address Topic** to open the **Address Topic** window and change the **topic’s due date**.'),
 ('tip', 'A banner appears in the results message to help explain this new workflow to clinicians. Clicking the banner will dismiss it and prevent it from showing up in the future.'),
]
