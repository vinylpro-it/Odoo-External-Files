# External Files Module

## Overview

This Odoo module provides a comprehensive interface for managing external CSV files from the folder structure at `C:\Users\prade\Music\senaka\NewMenus`.

## Features

- **Dynamic Menu Structure**: The module creates a hierarchical menu system based on folder structure:
  - **CNC INPUTS**: Manages cutting and processing data
  - **CNC OUTPUTS**: Handles output logs and reports
  - **DATA TABLES**: Stores master data and configuration tables
  - **SYSTEM REPORTS**: Contains various system-generated reports

- **Automatic Model Generation**: Each CSV file type has its own dedicated model with appropriate fields

- **List and Form Views**: Every model has both tree (list) and form views for easy data management

- **CSV Import Wizard**: Import CSV data directly from the UI with field mapping support

- **Full CRUD Operations**: Create, Read, Update, and Delete operations on all models

## Installation

1. Copy the `external_file` folder to your Odoo addons directory
2. Update the apps list in Odoo
3. Search for "External Files" in the apps menu
4. Click Install

## Usage

### Accessing the Module

After installation, you'll find the "External Files" menu in the main menu bar with four main submenus:

1. **CNC INPUTS**
   - Casing Cutting
   - Extension Cutting
   - Frames Cutting
   - Glass Report
   - Mullion Cutting
   - Screen Cutting
   - Stop Cutting

2. **CNC OUTPUTS**
   - Casing Log
   - Extention Log
   - Glasstop Log
   - Opt Label
   - Screen Log
   - Urban Cutting
   - Wrapping

3. **DATA TABLES**
   - Customer Data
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

4. **SYSTEM REPORTS**
   - Invoice Dates
   - Payment
   - Quotation To Order
   - Windows Entry
   - Work Order
   - Work Order 2

### Importing CSV Files

1. Click on "External Files" > "Import CSV"
2. Select the target model from the dropdown
3. Upload your CSV file
4. Optionally check "Clear Existing Records" to replace all data
5. Click "Import"

### Viewing Data

Navigate to any submenu to view the imported data in list view. Click on any record to view its details in form view.

## Models and Fields

### CNC INPUTS Models
All CNC INPUTS models (Casing Cutting, Extension Cutting, etc.) share the same field structure:
- H_W
- BIN
- Order Line
- Material
- Label
- Order
- Window
- Windows Size
- Rossette
- Casing Line
- Company
- PO
- Date
- Time
- User
- ID

### Customer Data Model
The Customer Data model includes comprehensive fields for customer information:
- Account details
- Contact information
- Address
- Financial settings
- Tax information
- Discounts and charges
- Remarks and notes

### Other Models
Other models use a simple name/data structure that can be extended as needed.

## Technical Details

- **Module Name**: external_file
- **Version**: 1.0
- **Category**: Tools
- **Depends**: base, web
- **Auto-install**: No
- **Application**: Yes

## File Structure

```
external_file/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── cnc_inputs.py
│   ├── cnc_outputs.py
│   ├── data_tables.py
│   └── system_reports.py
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
└── README.md
```

## Support

For issues or questions, please contact your system administrator.

## License

LGPL-3
