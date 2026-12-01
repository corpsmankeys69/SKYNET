"""Guide config: Keyboard Shortcuts for PC (source: AMB Clinician Keyboard Shortcuts - PC.pdf, footer v.1 12.30.20CAS-CT)."""
TITLE = 'Keyboard Shortcuts for PC'
HEADER_TITLE = 'Keyboard Shortcuts for PC'      # source header; template's "Quick Start Guide" suffix dropped
APP_AUD = 'Ambulatory | Clinician'
LINKS = {}
W = [2300, 6935]
H = ['Shortcut', 'Action']
def T(rows, header=None):
    return ('table', {'widths': W, 'title': None, 'header': header or H, 'rows': rows})
CONTENT = [
 ('h1', 'Keyboard Shortcuts for PC'),

 ('h2', 'Navigate General ((blank)) Workflows with the Keyboard'),
 ('p', 'Use the following keyboard shortcuts to speed up your work in ((blank)):'),
 T([
  ['F1', 'Open Help for the current activity.'],
  ['Ctrl+Space', 'Open Chart Search.'],
  ['Shift+F5', 'See the possible values for a field with a Selection button.'],
  ['Tab', 'Move to the next field or button on the page.'],
  ['Shift+Tab', 'Move to the previous field or button on the page.'],
  ['Ctrl+Up Arrow', 'Move up through activity tabs.'],
  ['Ctrl+Down Arrow', 'Move down through activity tabs.'],
  ['Ctrl+Tab', 'Move right through open workspaces.'],
  ['Ctrl+Shift+Tab', 'Move left through open workspaces.'],
  ['Ctrl+W', 'Close the selected workspace.'],
  ['Ctrl+D', 'Open the More menu.'],
  ['Ctrl+Alt+S', 'Secure your ((blank)) session.'],
  ['Ctrl+Alt+L', 'Log out of ((blank)).'],
  ['Alt+F4', 'Close ((blank)).'],
 ]),
 ('p', 'You can also use the following standard Windows shortcuts in ((blank)):'),
 T([
  ['Ctrl+A', 'Select all text.'],
  ['Ctrl+C', 'Copy selected text.'],
  ['Ctrl+X', 'Cut selected text.'],
  ['Ctrl+V', 'Paste selected text.'],
  ['Ctrl+Z', 'Undo last action, such as restore a deleted block of text or undo your selection in a SmartList. Use repeatedly to undo more than one action.'],
  ['Ctrl+Y', 'Redo the last action you undid.'],
 ]),

 ('h2', 'Navigate within text', 'pagebreak'),
 ('p', 'Use the following keyboard shortcuts to speed up your work when writing text:'),
 T([
  ['Down Arrow', 'Move your cursor to the next line of text.'],
  ['Up Arrow', 'Move your cursor to the previous line of text.'],
  ['End', 'Move your cursor to the end of the current line of text.'],
  ['Home', 'Move your cursor to the beginning of the current line of text.'],
  ['Ctrl+End', 'Move your cursor to the end of the text.'],
  ['Ctrl+Home', 'Move your cursor to the beginning of the text.'],
  ['Ctrl+Right Arrow', 'Move your cursor to the next word.'],
  ['Ctrl+Left Arrow', 'Move your cursor to the previous word.'],
  ['Shift+End', 'Highlight from the cursor position to the end of the line.'],
  ['Shift+Home', 'Highlight from the cursor position to the beginning of the line.'],
  ['Shift+Down Arrow', 'Highlight the line below the current line.'],
  ['Shift+Up Arrow', 'Highlight the line above the current line.'],
  ['Shift+Right Arrow', 'Highlight one character to the right of the cursor.'],
  ['Shift+Left Arrow', 'Highlight one character to the left of the cursor.'],
  ['Ctrl+Shift+Right Arrow', 'Highlight from the cursor position to the end of the word.'],
  ['Ctrl+Shift+Left Arrow', 'Highlight from the cursor position to the beginning of the word.'],
 ]),
 ('p', 'Use the following conventions to enter dates and times in ((blank)):'),
 T([
  ['t', 'Today. Use this to indicate today’s date. You can also use this as a relative date. For example, for today’s date, enter “t.” For tomorrow’s date, enter “t+1.”'],
  ['w', 'Week. Use this for relative dates. For example, for two weeks ago, enter “w-2.”'],
  ['m', 'Month. Use this for relative dates. For example, for five months from now, enter “m+5.”'],
  ['y', 'Year. Use this for relative dates. For example, for one year ago, enter “y-1.”'],
  ['n', 'Now. Use this to indicate the current time. You can also use this for relative times. For example, for 30 minutes from now, enter “n+30.”'],
 ], header=['Convention', 'Function']),

 ('h2', 'Navigate an encounter with the keyboard', 'pagebreak'),
 ('p', 'Use the following keyboard shortcuts to move through an encounter workspace:'),
 T([
  ['F7', 'Open the previous section.'],
  ['F8', 'Open the next section.'],
  ['F9', 'Open or close the current section.'],
  ['F5', 'Refresh the navigator.'],
  ['Shift+F7', 'Go to the previous section without opening it.'],
  ['Shift+F8', 'Go to the next section without opening it.'],
  ['Alt+Up Arrow', 'Move up through the table of contents. The selected section opens when you release the Alt key.'],
  ['Alt+Down Arrow', 'Move down through the table of contents. The selected section opens when you release the Alt key.'],
  ['Ctrl+Page Up', 'Move through Chart Review tabs to the left.'],
  ['Ctrl+Page Down', 'Move through Chart Review tabs to the right.'],
  ['Ctrl+O', 'Go to the Search for new orders field in the Visit Taskbar.'],
  ['Ctrl+Shift+A', 'Open the Allergies section.'],
  ['Ctrl+Shift+C', 'Open the Visit Information section.'],
  ['Ctrl+Shift+E', 'Sign the visit.'],
  ['Ctrl+Shift+F', 'Open the Follow-Up section.'],
  ['Ctrl+Shift+G', 'Open the Visit Diagnoses section.'],
  ['Ctrl+Shift+H', 'Open the History section.'],
  ['Ctrl+Shift+I', 'Open the Patient Instructions section.'],
  ['Ctrl+Shift+L', 'Open the LOS window.'],
  ['Ctrl+Shift+M', 'Open the Notes activity.'],
  ['Ctrl+Shift+O', 'Open the Meds & Orders section.'],
  ['Ctrl+Shift+P', 'Open the Problem List section.'],
  ['Ctrl+Shift+S', 'Open the SmartSets section.'],
  ['Ctrl+Shift+V', 'Open the Vital Signs section.'],
  ['Ctrl+Shift+Y', 'Open the Communications section.'],
  ['Ctrl+Shift+Z', 'Open the Charge Capture section.'],
 ]),

 ('h2', 'Navigate In Basket with the keyboard', 'pagebreak'),
 ('p', 'Use the following keyboard shortcuts to navigate your In Basket:'),
 T([
  ['Alt+Up Arrow', 'Move up through the folder list.'],
  ['Alt+Down Arrow', 'Move down through the folder list.'],
  ['Ctrl+T', 'Open the Out of Contact activity.'],
  ['Ctrl+R', 'Reply to the selected message.'],
  ['Ctrl+F', 'Forward the selected message.'],
  ['Enter', 'Refresh or load the selected message.'],
  ['Delete', 'Mark the message as Done.'],
 ]),

 ('h2', 'Select buttons and options with the keyboard', 'pagebreak'),
 ('p', 'Use the following keyboard shortcuts to select screen options using the keyboard instead of the mouse:'),
 T([
  ['Alt+underlined letter', 'Perform the action of the associated button. Often one letter within a particular button name appears underlined. If so, use that letter as the shortcut for the button. For example, in the Wrap-Up activity, the V in the Print AVS button is underlined. Press Alt+V to activate the button and print the After Visit Summary.'],
  ['Spacebar', 'Select the button or option that currently has the focus. A dark border appears around buttons or options that currently have the focus.'],
 ]),

 ('h2', 'Select more than one choice from a list', 'pagebreak'),
 ('p', 'Use the following techniques to select more than one option in a list. For example, in Chart Review, you might want to select four different encounters to review.'),
 T([
  ['Shift+click', 'Select a continuous range of entries from the list. While holding down Shift on the keyboard, use your mouse to select an upper and lower bound. All entries between your two selections are highlighted. For example, use this technique to select rows 1 through 12 in a list.'],
  ['Ctrl+click', 'Select two or more individual entries from the list. While holding down Ctrl on the keyboard, use your mouse to select each entry. For example, use this technique to select rows 1, 7, and 12 in a list. While still holding down the Ctrl key, click an entry again to clear it.'],
 ]),
]
