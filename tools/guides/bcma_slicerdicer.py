"""Guide config: AMB BCMA SlicerDicer Reports Tip Sheet (source: AMB_BCMA_SD_Reports.docx, v.1 2025.05.22 EYL)."""
TITLE = 'AMB BCMA (Bar Code Medication Administration) SlicerDicer Reports Tip Sheet'
HEADER_TITLE = 'AMB BCMA (Bar Code Medication Administration) SlicerDicer Reports Tip Sheet'   # source header; "Quick Start Guide" suffix dropped
APP_AUD = 'Ambulatory'
LINKS = {
    'rId101': 'https://one.uwmedicine.org/ehrhub/EHR%20Hub%20Documents/Discover%20SlicerDicer%20Using%20Explorer%20Dashboards.pdf',
    'rId102': 'https://one.uwmedicine.org/sites/its/Analytics/Pages/SlicerDicer.aspx',
}
CONTENT = [
 ('h1', 'AMB BCMA (Bar Code Medication Administration) SlicerDicer Reports Tip Sheet'),

 ('h2', 'Accessing and Viewing AMB BCMA SlicerDicer Reports'),
 ('step', 'In ((blank)), navigate to the My Dashboards tab.'),
 ('step', 'Click on the down arrow by the defaulted dashboard.'),
 ('shot', '[[Screenshot: toolbar with the My Dashboards tab (1) and the dashboard down arrow (2) outlined]]'),
 ('step', 'Search “AMB BCMA” and press Enter.'),
 ('step', 'Here you will find five publicly available SlicerDicer reports:'),
 ('bullet', 'UWPC AMB BCMA Compliance'),
 ('bullet', 'HMC AMB BCMA Compliance'),
 ('bullet', 'UWMC AMB BCMA Compliance'),
 ('bullet', 'UWM NWH AMB BCMA Compliance'),
 ('bullet', 'UWM Husky Health AMB BCMA Compliance'),
 ('shot', '[[Screenshot: Search Results with the five AMB BCMA Compliance report tiles]]'),
 ('step', 'Click the Play icon to run the desired report. You can also favorite reports for future easy access by hovering and clicking the star icon.'),
 ('shot', '[[Screenshot: report tile with the Play icon and the star icon outlined]]'),
 ('step', 'The AMB BCMA report will populate. These reports display medication bar code scanning data including medications that were scanned vs medications that were not scanned and the reason why, per Hospital Location or department.'),
 ('shot', '[[Screenshot: AMB BCMA Compliance by Location and Department report]]'),
 ('step', 'The Hospital Location can be expanded to see the data for individual departments by clicking on the caret in the top left corner of the desired Hospital Location.'),
 ('shot', '[[Screenshot: Hospital Location column with the caret outlined]]'),
 ('step', 'Criteria such as date range or visual options can be modified as desired on the right side of the report under Dates and Visual Options. You can also see any areas that were excluded from the report under Population.'),
 ('shot', '[[Screenshot: Dates and Visual Options panels on the right side of the report]]'),
 ('tip', 'To learn more about using SlicerDicer, please refer to the {{link:rId101|Discover SlicerDicer Using Explorer Dashboards Tip Sheet}} or visit UW Medicine’s {{link:rId102|SlicerDicer website.}}'),
]
