# External Files Module - Installation & Setup Guide

## Quick Start

### 1. Installation

The module has been created at:
```
C:\Users\prade\Music\Github\fenestriflow\external_file
```

To install in Odoo:

1. **Update Apps List**
   - Go to Odoo main menu
   - Click on "Apps"
   - Click "Update Apps List" button
   - Confirm the update

2. **Install Module**
   - Search for "External Files"
   - Click "Install"

### 2. Module Structure

The module creates the following menu structure:

```
External Files (Main Menu)
├── CNC INPUTS
│   ├── Casing Cutting
│   ├── Extension Cutting
│   ├── Frames Cutting
│   ├── Glass Report
│   ├── Mullion Cutting
│   ├── Screen Cutting
│   └── Stop Cutting
├── CNC OUTPUTS
│   ├── Casing Log
│   ├── Extention Log
│   ├── Glasstop Log
│   ├── Opt Label
│   ├── Screen Log
│   ├── Urban Cutting
│   └── Wrapping
├── DATA TABLES
│   ├── Customer Data
│   ├── Door Option
│   ├── Gentek Colour
│   ├── Glass Types
│   ├── Griil Types
│   ├── Kaycan Colour
│   ├── Misc Items
│   ├── Option Table
│   ├── Pane Energy Values
│   ├── Patio Door
│   ├── Stain Colour
│   ├── Window Items
│   ├── Window Price
│   └── Window Types
├── SYSTEM REPORTS
│   ├── Invoice Dates
│   ├── Payment
│   ├── Quotation To Order
│   ├── Windows Entry
│   ├── Work Order
│   └── Work Order 2
└── Import CSV (Wizard)
```

### 3. Importing Data

#### Method 1: Using the Import Wizard (Recommended)

1. Navigate to **External Files > Import CSV**
2. Select the **Target Model** from dropdown:
   - For files in CNC INPUTS folder, select corresponding model (e.g., "Casing Cutting")
   - For files in DATA_TABALES folder, select corresponding model (e.g., "Customer Data")
   - etc.
3. Click **Choose File** and select your CSV file
4. Check **Clear Existing Records** if you want to replace all existing data
5. Click **Import**

#### Method 2: Using Odoo's Built-in Import

1. Navigate to any submenu (e.g., **External Files > CNC INPUTS > Casing Cutting**)
2. Switch to list view
3. Click the **Favorites** dropdown (star icon)
4. Select **Import records**
5. Upload your CSV file
6. Map columns as needed
7. Click **Import**

### 4. Data Source Location

The CSV files are expected to be in:
```
C:\Users\prade\Music\senaka\NewMenus\
├── CNC INPUTS\
├── CNC OUTPUTS\
├── DATA_TABALES\
└── SYSTEM_REPROTS\
```

### 5. Field Mappings

#### CNC INPUTS Models
The following CSV columns are automatically mapped:
- `H_W` → H_W field
- `BIN` → BIN field
- `ORDER_LINE` → Order Line field
- `MATERIAL` → Material field
- `LABEL` → Label field
- `ORDER` → Order field
- `WINDOW` → Window field
- `WINDOWS_SIZE` → Windows Size field
- `ROSSETTE` → Rossette field
- `CASING LINE` → Casing Line field
- `COMPANY` → Company field
- `PO` → PO field
- `DATE` → Date field
- `TIME` → Time field
- `USER` → User field
- `ID` → ID field

#### Customer Data Model
All 48 fields from the CUSTOMER_DATA.CSV are mapped automatically.

### 6. Features

- ✅ Full CRUD operations (Create, Read, Update, Delete)
- ✅ List view with sorting and filtering
- ✅ Form view for detailed record editing
- ✅ CSV import with field mapping
- ✅ Batch operations
- ✅ Search and filter capabilities
- ✅ Export to Excel/CSV

### 7. Customization

To add more fields to a model:

1. Edit the model file in `models/` folder
2. Add new fields using Odoo field types:
   ```python
   new_field = fields.Char(string='New Field')
   ```
3. Update the corresponding view in `views/` folder
4. Restart Odoo and upgrade the module

### 8. Security

- All users with "User" access rights can view and edit records
- Access rights are defined in `security/ir.model.access.csv`
- Can be customized per user group

### 9. Troubleshooting

**Module not appearing in Apps list:**
- Make sure the folder is in the correct addons path
- Click "Update Apps List"
- Check Odoo logs for errors

**Import fails:**
- Verify CSV file encoding (should be UTF-8)
- Check column names match expected format
- Ensure CSV is properly formatted

**Data not showing:**
- Check if import was successful
- Verify you have access rights
- Clear browser cache

### 10. Support

For technical issues:
1. Check Odoo logs at: `C:\Users\prade\Music\Github\odoo\odoo.log`
2. Review error messages
3. Contact your system administrator

## Module Information

- **Version**: 1.0
- **Author**: Your Company
- **License**: LGPL-3
- **Depends**: base, web
- **Auto-install**: No
- **Application**: Yes

## Files Created

```
external_file/
├── __init__.py
├── __manifest__.py
├── README.md
├── models/
│   ├── __init__.py
│   ├── cnc_inputs.py (7 models)
│   ├── cnc_outputs.py (7 models)
│   ├── data_tables.py (14 models)
│   └── system_reports.py (6 models)
├── views/
│   ├── menus.xml
│   ├── cnc_inputs_views.xml
│   ├── cnc_outputs_views.xml
│   ├── data_tables_views.xml
│   └── system_reports_views.xml
├── security/
│   └── ir.model.access.csv
├── wizards/
│   ├── __init__.py
│   ├── import_csv_wizard.py
│   └── import_csv_wizard_views.xml
└── static/
    └── description/
        └── icon.txt

Total Models: 34
Total Views: 68 (34 tree + 34 form)
Total Menus: 38 (1 root + 4 folders + 34 submenus)
```
