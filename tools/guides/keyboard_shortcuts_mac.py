"""Guide config: Keyboard Shortcuts for MAC (source: AMB Clinician Keyboard Shortcuts - MAC.pdf, footer v.1 12.30.20CAS-CT)."""
TITLE = 'Keyboard Shortcuts for MAC'
HEADER_TITLE = 'Keyboard Shortcuts for MAC'      # source header; template's "Quick Start Guide" suffix dropped
APP_AUD = 'Ambulatory | Clinician'
LINKS = {}
W = [2300, 6935]
CONTENT = [
 ('h1', 'Keyboard Shortcuts for MAC'),

 ('h2', 'Navigate General ((blank)) Workflows with the Mac Keyboard'),
 ('p', 'When accessing ((blank)) from a **Macintosh** you will use a combination of keys for keyboard shortcuts. Hold down the **Fn** key while pressing one of the **F1-F12 keys**.'),
 ('table', {'widths': W, 'title': None, 'header': ['Shortcut', 'Action'], 'rows': [
   ['Fn + F1', 'Open Help for the current activity'],
   ['Fn + F2', 'Next SmartList/wildcard in a note'],
   ['Fn + F3', 'Enlarge documentation window'],
   ['Fn + F5', 'Refresh a Navigator/report'],
   ['Fn + F7', 'Navigate to previous section'],
   ['Fn + F8', 'Navigate to next section'],
   ['Fn + F9', 'Close section'],
 ]}),
 ('tip', 'Location of the **Fn** key depends upon the keyboard type. For example, the **Fn** key on the **MacBook Air** is located on the lower left of the keyboard; the **Fn** key on full-sized keyboards might be located between the alpha keypad and the numeric keypad. If you would prefer a single press for the F1 and F2 keys, go to **System Preferences>Keyboard>**select “**use F1, F2, etc. keys as standard function keys.**”'),
 ('shot0', '[[Image: dual-purpose top row buttons found on most Mac keyboards]]'),
 ('shot0', '[[Image: Touch Bar on a MacBook Pro]]'),
 ('shot0', '[[Image: key map with “This key on a PC” and “is this key on a Mac” (Control, Alt, Home, End, Page Up, Page Down)]]'),
 ('p', 'Hold down the **Command** key while pressing a letter key to use an ((blank))Care standard shortcut as follows:'),
 ('table', {'widths': W, 'title': None, 'header': ['Shortcut', 'Action'], 'rows': [
   ['Command + d', 'Open More Activities'],
   ['Command + w', 'Close a workspace'],
   ['Command + tab', 'Toggle between workspaces'],
   ['Command + q', 'Close an activity'],
 ]}),

 ('h2', 'Enter dates and times using shortcuts', 'pagebreak'),
 ('p', 'Use the following conventions to enter dates and times in ((blank)):'),
 ('table', {'widths': W, 'title': None, 'header': ['Convention', 'Function'], 'rows': [
   ['t', 'Today. Use this to indicate today’s date. You can also use this as a relative date. For example, for today’s date, enter “t.” For tomorrow’s date, enter “t+1.”'],
   ['w', 'Week. Use this for relative dates. For example, for two weeks ago, enter “w-2.”'],
   ['m', 'Month. Use this for relative dates. For example, for five months from now, enter “m+5.”'],
   ['y', 'Year. Use this for relative dates. For example, for one year ago, enter “y-1.”'],
   ['n', 'Now. Use this to indicate the current time. You can also use this for relative times. For example, for 30 minutes from now, enter “n+30.”'],
 ]}),
]
