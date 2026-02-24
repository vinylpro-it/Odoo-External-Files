# -*- coding: utf-8 -*-
{
    'name': 'External Files',
    'version': '1.0',
    'category': 'Tools',
    'summary': 'Manage external CSV files with dynamic menus and views',
    'description': """
        External Files Management
        ==========================
        This module provides:
        - Dynamic menus based on folder structure
        - CSV file management with list and form views
        - Import functionality for external data
        - Support for CNC inputs, outputs, data tables, and system reports
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'depends': ['base', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/cnc_inputs_views.xml',
        'views/cnc_outputs_views.xml',
        'views/data_tables_views.xml',
        'views/system_reports_views.xml',
        'views/menus.xml',
        'wizards/import_csv_wizard_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
