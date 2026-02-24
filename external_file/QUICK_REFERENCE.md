# External Files Module - Quick Reference

## Installation
```bash
1. Module location: C:\Users\prade\Music\Github\fenestriflow\external_file
2. Odoo: Apps > Update Apps List > Search "External Files" > Install
```

## Menu Structure
```
External Files
├── CNC INPUTS (7 submenus)
├── CNC OUTPUTS (7 submenus)
├── DATA TABLES (14 submenus)
├── SYSTEM REPORTS (6 submenus)
└── Import CSV (Wizard)
```

## Import CSV Files
```
External Files > Import CSV
1. Select Target Model
2. Choose CSV File
3. [Optional] Check "Clear Existing Records"
4. Click Import
```

## Models Created: 34

### CNC INPUTS (7)
- Casing Cutting
- Extension Cutting
- Frames Cutting
- Glass Report
- Mullion Cutting
- Screen Cutting
- Stop Cutting

### CNC OUTPUTS (7)
- Casing Log
- Extention Log
- Glasstop Log
- Opt Label
- Screen Log
- Urban Cutting
- Wrapping

### DATA TABLES (14)
- Customer Data ⭐ (48 fields)
- Door Option
- Gentek Colour
- Glass Types
- Griil Types
- Kaycan Colour
- Misc Items
- Option Table
- Pane Energy Values
- Patio Door
- Stain Colour
- Window Items
- Window Price
- Window Types

### SYSTEM REPORTS (6)
- Invoice Dates
- Payment
- Quotation To Order
- Windows Entry
- Work Order
- Work Order 2

## Key Features
✅ 34 Models with 68 Views (Tree + Form)
✅ CSV Import Wizard with Field Mapping
✅ Full CRUD Operations
✅ Search & Filter
✅ Export to Excel/CSV
✅ User Access Control

## File Structure
```
external_file/
├── __init__.py
├── __manifest__.py
├── README.md
├── INSTALLATION_GUIDE.md
├── DATA_STRUCTURE.md
├── models/ (4 files + __init__)
├── views/ (5 files)
├── security/ (1 file)
├── wizards/ (3 files)
└── static/description/
```

## Technical Info
- **Module Name**: external_file
- **Version**: 1.0
- **Depends**: base, web
- **License**: LGPL-3
- **Application**: Yes

## Source Data Location
```
C:\Users\prade\Music\senaka\NewMenus\
├── CNC INPUTS\
├── CNC OUTPUTS\
├── DATA_TABALES\
└── SYSTEM_REPROTS\
```

## Quick Tips
1. Use Import CSV wizard for best results
2. Customer Data has full field mapping (48 fields)
3. CNC INPUTS models have 16 fields each
4. Other models use generic name/data structure
5. Clear Existing Records option for data refresh
6. All users with "User" role can access

## Next Steps
1. Install the module in Odoo
2. Import CSV files using the wizard
3. Customize views as needed
4. Add specific fields to generic models

## Support
- Check logs: C:\Users\prade\Music\Github\odoo\odoo.log
- Review: README.md, INSTALLATION_GUIDE.md, DATA_STRUCTURE.md
