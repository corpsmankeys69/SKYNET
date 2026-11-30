"""Guide config: How to Write a Note - Speech Therapy (source: AMB Ancillary How to Create a Note-Speech Therapy.docx, v.2 03.12.21)."""
TITLE = 'How to Write a Note – Speech Therapy'
HEADER_TITLE = 'How to Write a Note – Speech Therapy'      # source header; template's "Quick Start Guide" suffix dropped
APP_AUD = 'Ambulatory | Rehab Speech Therapist'
LINKS = {}
CONTENT = [
 ('h1', 'How to Write a Note – Speech Therapy'),

 ('h2', 'Writing Notes Using SmartTools'),
 ('p', '((blank)) has charting tools called SmartTools that assist with efficiency and accuracy. Write a **Note** using **SmartTools** available in ((blank)) using the **SmartTool** toolbar. When completing a **Note,** you can use:'),
 ('bullet0', '**SmartLinks**: Pulls (or “links”) information from the patient record directly into the **Note**. SmartLinks appear highlighted in blue within a **Note**.'),
 ('bullet0', '**SmartTexts**: Templates designed to help write a **Note**.'),
 ('bullet0', '**SmartPhrase**: (aka “dot phrase”) pulls a word, phrase, sentence, or more into a Note. Type a dot followed by the **SmartPhrase** name to pull it in, or search for it by clicking on the butler [[icon]] on the **SmartTool** toolbar.'),
 ('bullet0', '**Wildcard** (\\*\\*\\*): A required free-text entry field. **Wildcards** must be filled in or deleted before you are able to sign your **Note**.'),
 ('bullet0', '**{SmartList}:** Predefined list of choices. **SmartLists** appear within brackets and can be {multiple response} (shown with a blue background) or {single response} (shown with a yellow background).'),
 ('p', 'Any field with the **SmartTool** toolbar (with the green plus and the **Insert SmartText** field) indicates you can use these functions. The way you write **Notes** is the same across contexts:'),
 ('bullet0', '**UWM SLP EVAL**'),
 ('bullet0', '**UWM SLP TREATMENT**'),
 ('bullet0', '**UWM SLP DISCHARGE**'),

 ('h2', 'Documenting in ((blank))', 'pagebreak'),
 ('p', 'When creating a note in ((blank)), for efficiency, using SmartTexts created for your clinic or department would be the most convenient and efficient. SmartTexts are standard templates or blocks of text used to write notes for routine visits or problems you treat often.'),

 ('h3', 'Writing a Note Using SmartTexts'),
 ('p', 'Document your note using a **Speech Therapy SmartText**. Completing a note is required to close an encounter.'),
 ('step', 'Click the **Notes Activity** from the sidebar on the right.'),
 ('shot', '[[Screenshot: Notes activity in the sidebar, with Create Note and Procedure Note]]'),
 ('step', 'In the **Insert SmartText** field, [[image: Insert SmartText field and lookup button]] search for **Speech Language Therapy** templates by typing ‘**UWM SLP**’ and click **Enter** or click the blue, red and green boxes in the SmartText field.'),
 ('shot', '[[Screenshot: My Note with UWM SLP typed in the Insert SmartText field]]'),
 ('step', 'Preview the contents of a SmartText on the right-hand side of the SmartText Lookup window before adding it to your documentation.'),
 ('step', 'Double-click to select a relevant SmartText template (for example, UWM SLP EVAL).'),
 ('shot', '[[Screenshot: SmartText Lookup window with the Preview pane and the Accept button]]'),
 ('tip', 'Click the star to the left of a note template you may use often to save it as a favorite.'),
 ('step', 'Complete the note by placing your cursor at the beginning of the SmartText template and press F2 to complete any SmartLists and wildcards (\\*\\*\\*) within the SmartText. A wildcard is a placeholder. You can type over it with your own text or delete the placeholder.'),
 ('shot', '[[Screenshot: SmartText note with SmartLinks, a SmartList and wildcards outlined]]'),
 ('tip', 'The light blue highlighted texts are SmartLinks and are pulling patient specific information into the note from within the patient’s chart.'),
 ('step', 'Clicking F2 opens the SmartList. SmartLists are predefined lists of choices. To make a selection from the yellow or blue background SmartList, left click on your mouse. To pull your selection into the note, right click on your mouse or click enter.'),
 ('shot', '[[Screenshot: Assessment section with a blue background SmartList open]]'),
 ('step', 'Click F2 to open the next SmartList. SmartLists have a blue or yellow background. The yellow background indicates it is a single select list and you can only choose one option from the list. From the blue background you can make multiple selections with your left cursor then right click to pull all the selections into the note.'),
 ('shot', '[[Screenshot: Assessment section with a yellow background SmartList open]]'),
 ('tip', 'A SmartLink is another SmartTool used when documenting in ((blank)). SmartLinks are aqua highlighted patient data that have been pulled into the note from within the patient’s chart.'),
 ('step', 'After completing all the SmartLists and wildcards, click the Accept button at the bottom to save your documentation.'),

 ('h3', 'Editing Your Note'),
 ('p', 'After you have saved your note by clicking the Accept button at the bottom, you may need to make changes to your documentation.'),
 ('step', 'To edit your note, click the **Edit** button at the top left of your accepted note.'),
 ('shot', '[[Screenshot: accepted note with the Edit button outlined]]'),
 ('step', 'Edit the note as needed.'),
 ('step', 'To make changes to SmartLists, right click on the SmartList to be edited then left click on Reselect This SmartList’s Selections to open the original SmartList values.'),
 ('shot', '[[Screenshot: right-click menu with Reselect This SmartList’s Selections outlined]]'),
 ('step', 'Click Accept to save your edits within the note.'),
 ('table', {'widths': [2400, 6835], 'title': None, 'bold_first_col': True,
            'header': ['', 'SmartText/SmartPhrase'],
            'rows': [['What is it?', 'A text template with options to customize the text for each patient.'],
                     ['Where is it commonly used in notes?', 'Very brief notes'],
                     ['How can I customize it?', ['Save your own version as a new SmartPhrase by clicking the green plus sign. SmartPhrases function like SmartTexts, but:',
                                                   ('bullet', 'Can be created by anyone.'),
                                                   ('bullet', 'Are pulled in by typing, “.<phrasename>”')]]]}),
]
