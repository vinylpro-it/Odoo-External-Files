# -*- coding: utf-8 -*-

from odoo import models, fields, api
import csv
import base64
import io
from odoo.exceptions import UserError


class ImportCSVWizard(models.TransientModel):
    _name = 'external.file.import.csv.wizard'
    _description = 'Import CSV Wizard'

    file = fields.Binary(string='CSV File', required=True)
    filename = fields.Char(string='Filename')
    model_selection = fields.Selection([
        # CNC INPUTS
        ('external.file.casing.cutting', 'Casing Cutting'),
        ('external.file.extension.cutting', 'Extension Cutting'),
        ('external.file.frames.cutting', 'Frames Cutting'),
        ('external.file.glass.report', 'Glass Report'),
        ('external.file.mullion.cutting', 'Mullion Cutting'),
        ('external.file.screen.cutting', 'Screen Cutting'),
        ('external.file.stop.cutting', 'Stop Cutting'),
        # CNC OUTPUTS
        ('external.file.casing.log', 'Casing Log'),
        ('external.file.extention.log', 'Extention Log'),
        ('external.file.glasstop.log', 'Glasstop Log'),
        ('external.file.opt.label', 'Opt Label'),
        ('external.file.screen.log', 'Screen Log'),
        ('external.file.urban.cutting', 'Urban Cutting'),
        ('external.file.wrapping', 'Wrapping'),
        # DATA TABLES
        ('external.file.customer.data', 'Customer Data'),
        ('external.file.door.option', 'Door Option'),
        ('external.file.gentek.colour', 'Gentek Colour'),
        ('external.file.glass.types', 'Glass Types'),
        ('external.file.griil.types', 'Griil Types'),
        ('external.file.kaycan.colour', 'Kaycan Colour'),
        ('external.file.misc.items', 'Misc Items'),
        ('external.file.option.table', 'Option Table'),
        ('external.file.pane.energy.values', 'Pane Energy Values'),
        ('external.file.patio.door', 'Patio Door'),
        ('external.file.stain.colour', 'Stain Colour'),
        ('external.file.window.items', 'Window Items'),
        ('external.file.window.price', 'Window Price'),
        ('external.file.window.types', 'Window Types'),
        # SYSTEM REPORTS
        ('external.file.invoice.dates', 'Invoice Dates'),
        ('external.file.payment', 'Payment'),
        ('external.file.quotation.to.order', 'Quotation To Order'),
        ('external.file.windows.entry', 'Windows Entry'),
        ('external.file.work.order2', 'Work Order 2'),
        ('external.file.work.order', 'Work Order'),
        ('external.file.new.orders', 'New Orders'),
    ], string='Target Model', required=True)
    
    clear_existing = fields.Boolean(string='Clear Existing Records', default=False,
                                    help='If checked, all existing records will be deleted before import')

    def action_import(self):
        self.ensure_one()
        
        if not self.file:
            raise UserError('Please select a CSV file to import.')
        
        # Decode the file
        csv_data = base64.b64decode(self.file)
        data_file = io.StringIO(csv_data.decode('utf-8'))
        csv_reader = None
        
        # Get the target model
        model = self.env[self.model_selection]
        
        # Clear existing records if requested
        if self.clear_existing:
            existing_records = model.search([])
            existing_records.unlink()
        
        # Import records
        records_created = 0
        errors = []

        window_price_fields = [
            'code', 'up_to_sf_1', 'white_1', 'custom_1',
            'up_to_sf_2', 'white_2', 'custom_2',
            'up_to_sf_3', 'white_3', 'custom_3',
            'up_to_sf_4', 'white_4', 'custom_4',
            'up_to_sf_5', 'white_5', 'custom_5',
            'up_to_sf_6', 'white_6', 'custom_6',
            'up_to_sf_7', 'white_7', 'custom_7',
            'up_to_sf_8'
        ]
        window_price_float_fields = [
            'up_to_sf_1', 'white_1', 'custom_1',
            'up_to_sf_2', 'white_2', 'custom_2',
            'up_to_sf_3', 'white_3', 'custom_3',
            'up_to_sf_4', 'white_4', 'custom_4',
            'up_to_sf_5', 'white_5', 'custom_5',
            'up_to_sf_6', 'white_6', 'custom_6',
            'up_to_sf_7', 'white_7', 'custom_7',
            'up_to_sf_8'
        ]

        if self.model_selection == 'external.file.window.price':
            data_file.seek(0)
            csv_reader = csv.reader(data_file)
            next(csv_reader, None)
            for row_num, row in enumerate(csv_reader, start=2):
                try:
                    vals = {}
                    for idx, field_name in enumerate(window_price_fields):
                        value = row[idx].strip() if idx < len(row) and row[idx] else False
                        if field_name in window_price_float_fields:
                            try:
                                vals[field_name] = float(value) if value else 0.0
                            except ValueError:
                                vals[field_name] = 0.0
                        else:
                            vals[field_name] = value

                    if vals:
                        model.create(vals)
                        records_created += 1
                except Exception as e:
                    errors.append(f"Row {row_num}: {str(e)}")

            message = f"Import completed!\n\n"
            message += f"Records created: {records_created}\n"
            if errors:
                message += f"\nErrors ({len(errors)}):\n" + "\n".join(errors[:10])
                if len(errors) > 10:
                    message += f"\n... and {len(errors) - 10} more errors"

            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': 'Import Complete',
                    'message': message,
                    'type': 'success' if not errors else 'warning',
                    'sticky': True,
                }
            }

        csv_reader = csv.DictReader(data_file)
        
        # Field mapping for common CNC INPUTS models
        cnc_inputs_field_map = {
            'H_W': 'h_w',
            'BIN': 'bin',
            'ORDER_LINE': 'order_line',
            'MATERIAL': 'material',
            'LABEL': 'label',
            'ORDER': 'order',
            'WINDOW': 'window',
            'WINDOWS_SIZE': 'windows_size',
            'ROSSETTE': 'rossette',
            'CASING LINE': 'casing_line',
            'COMPANY': 'company',
            'PO': 'po',
            'DATE': 'date',
            'TIME': 'time',
            'USER': 'user',
            'ID': 'id_external',
        }
        
        # Customer data field mapping
        customer_field_map = {
            'Acct #': 'acct',
            'Name': 'name',
            'InActive': 'inactive',
            'Address': 'address',
            'City': 'city',
            'Prov/State': 'prov_state',
            'Postal/Zip': 'postal_zip',
            'FST #': 'fst',
            'PST #': 'pst',
            'Phone #': 'phone',
            'Fax #': 'fax',
            'Ship Via': 'ship_via',
            'Sort Name': 'sort_name',
            'Contact': 'contact',
            'Terms Code': 'terms_code',
            'GST (Y/N)': 'gst_yn',
            'USA Account (Y/N)': 'usa_account_yn',
            'Discount SU (Y/N)': 'discount_su_yn',
            'Discount %': 'discount_percent',
            'Oceanview Door Discount %': 'oceanview_door_discount',
            'Vista Door Discount %': 'vista_door_discount',
            'Credit Limit': 'credit_limit',
            'Rebate %': 'rebate_percent',
            'Date Opened YMD': 'date_opened_ymd',
            'Free MP Lock Y/N': 'free_mp_lock_yn',
            'MP Lock Price': 'mp_lock_price',
            'FH Price': 'fh_price',
            'Xtra White Days': 'xtra_white_days',
            'Xtra Color Days': 'xtra_color_days',
            'Remark 1': 'remark_1',
            'Remark 2': 'remark_2',
            'Remark 3': 'remark_3',
            'Remark 4': 'remark_4',
            'Remark 5': 'remark_5',
            'Mobile #': 'mobile',
            'E Mail Addr': 'email',
            '2nd E Mail': 'second_email',
            'PST Rate': 'pst_rate',
            'GST Rate': 'gst_rate',
            'HST Rate': 'hst_rate',
            'Total Only on Order Acknowledgement Y/N': 'total_only_ack_yn',
            'Total Only on Quotes Y/N': 'total_only_quotes_yn',
            'White Packing Charge': 'white_packing_charge',
            'Colour Packing Charge': 'colour_packing_charge',
            'Glass Only Packing Charge': 'glass_only_packing',
            'Outside Color #8 Upcharge %(GENTEK)': 'outside_color_8_upcharge',
            'Surcharge %': 'surcharge_percent',
            'Outside Color #12 Upcharge %(KAYCAN)': 'outside_color_12_upcharge',
            'Glass Discount': 'glass_discount',
            'Option Discount': 'option_discount',
        }

        # System reports field mappings
        invoice_dates_field_map = {
            'ORDER NUMBER': 'order_number',
            'COMPANY': 'company',
            'INVOICE DATE': 'invoice_date',
            'INVOICE NUMBER': 'invoice_number',
            'LIVE OR TEST': 'live_or_test',
            'ORIGINAL ORDER#': 'original_order_number',
        }

        payment_field_map = {
            'Order#': 'order_number',
            'Acct': 'acct',
            'Dealer name': 'dealer_name',
            'Customer po': 'customer_po',
            'Surcharge': 'surcharge',
            'Sub total': 'sub_total',
            'Taxes': 'taxes',
            'Deposit': 'deposit',
            'Amount Due': 'amount_due',
        }

        quotation_to_order_field_map = {
            'QUOTATION_NUMBER': 'quotation_number',
            'TO_ORDER_NUMBER': 'to_order_number',
            'WINDOWS_QTY': 'windows_qty',
            'LINE_QTY': 'line_qty',
            'OPENING_QTY': 'opening_qty',
            'USER_NAME': 'user_name',
            'ORDER_DATE': 'order_date',
            'SYSTEM': 'system',
            'OUTPUT_DATE': 'output_date',
            'DEALER NAME': 'dealer_name',
        }

        windows_entry_field_map = {
            'ORDER_NUMBER': 'order_number',
            'QUOTATION_NUMBER': 'quotation_number',
            'WINDOWS_QTY': 'windows_qty',
            'LINE_QTY': 'line_qty',
            'OPENING_QTY': 'opening_qty',
            'USER_NAME': 'user_name',
            'ORDER_DATE': 'order_date',
            'SYSTEM': 'system',
            'OUTPUT_DATE': 'output_date',
            'DEALER NAME': 'dealer_name',
        }

        work_order2_field_map = {
            'ORDER #': 'order_number',
            'PO': 'po',
            'TAG': 'tag',
            'DEALER': 'dealer',
            'ORDER DATE': 'order_date',
            'DUE DATE': 'due_date',
            'WINDOW DESCRIPTION': 'window_description',
            'DESCRIPTION': 'description',
            'QTY': 'qty',
            'LINE #1': 'line_1',
            'NOTE': 'note',
        }

        work_order_field_map = {
            'ORDER #': 'order_number',
            'PO': 'po',
            'TAG': 'tag',
            'DEALER': 'dealer',
            'ORDER DATE': 'order_date',
            'DUE DATE': 'due_date',
            'WINDOW DESCRIPTION': 'window_description',
            'DESCRIPTION': 'description',
            'OPTIONS': 'options',
            'QTY': 'qty',
            'LINE #1': 'line_1',
            'NOTE': 'note',
        }

        new_orders_field_map = {
            'DATE': 'date',
            'ORDER#': 'order_number',
            'DEALER': 'dealer',
            'PO#': 'po_number',
            'USER': 'user',
        }

        # Data tables field mappings
        door_option_field_map = {
            'Door No.': 'door_no',
            'Option #': 'option_number',
            'Description': 'description',
            'Price': 'price',
        }

        gentek_colour_field_map = {
            'Gentek No': 'gentek_no',
            'Description': 'description',
        }

        glass_types_field_map = {
            'NO.': 'glass_no',
            'DESCRIPTION': 'description',
            'OPTIWAY CODE': 'optiway_code',
            'DISCOUNT': 'discount',
            'Available for Outside': 'available_for_outside',
            'Available for MIDDLE': 'available_for_middle',
            'Available for INSIDE': 'available_for_inside',
            '3 MIL SF PRICE': 'price_3_mil_sf',
            '4 MIL SF PRICE': 'price_4_mil_sf',
            '5 MIL SF PRICE': 'price_5_mil_sf',
            '6 MIL SF PRICE': 'price_6_mil_sf',
            'MIL': 'mil',
            'PURCHASED': 'purchased',
            'PART NAME': 'part_name',
        }

        griil_types_field_map = {
            'NO': 'griil_no',
            'DESCRIPTION': 'description',
            'GEORGIAN': 'georgian',
            'TYPE': 'type',
            'COLOR': 'color',
            'MATERIAL': 'material',
            'SQ/F': 'sq_f',
            'PRICE': 'price',
            'STAR PRICE': 'star_price',
            'PAINTED': 'painted',
            'MIN': 'min',
        }

        kaycan_colour_field_map = {
            'Kaycan No': 'kaycan_no',
            'Description': 'description',
        }

        misc_items_field_map = {
            'MISC #': 'misc_number',
            'DESCRIPTION': 'description',
            'PRICE': 'price',
            'U/M': 'u_m',
            'DISCOUNTABLE': 'discountable',
            'CODE': 'code',
        }

        option_table_field_map = {
            'NO': 'no',
            'INPUT SIZE': 'input_size',
            'SHORT CODE': 'short_code',
            'TYPE': 'type',
            'SM CASING': 'sm_casing',
            'LG CASING': 'lg_casing',
            'PAINTED INSIDE': 'painted_inside',
            'PAINTED OUTSIDE': 'painted_outside',
            'ROSETTE': 'rosette',
            'XTRA #': 'xtra_number',
            'DESCRIPTION': 'description',
            'MAT CODE': 'mat_code',
            'PRICING WIDTH': 'pricing_width',
            'WIDTH QTY': 'width_qty',
            'PRICING HT': 'pricing_ht',
            'HT QTY': 'ht_qty',
            'STAINED': 'stained',
            'WHITE PRICE': 'white_price',
            'COLOUR PRICE': 'colour_price',
            'STAIN PRICE': 'stain_price',
            'LIN/FIX/SQ': 'lin_fix_sq',
            'CUTTING WIDTH': 'cutting_width',
            'CUTTING HT': 'cutting_ht',
            'BM SIZE WUDTH': 'bm_size_width',
            'BM SIZE HT': 'bm_size_ht',
            'URBAN': 'urban',
            'URBAN MATERIAL': 'urban_material',
            'URBAN MODEL': 'urban_model',
            'URBAN PART': 'urban_part',
            'URBAN CODE': 'urban_code',
            '2ND URBAN FOLDER': 'second_urban_folder',
            'BINS': 'bins',
            'Outs Painted Price': 'outs_painted_price',
            'Inside Painted Price': 'inside_painted_price',
            'Outs Stain Price': 'outs_stain_price',
            'Inside Stain Price': 'inside_stain_price',
            'Report': 'report',
            'Casing Type': 'casing_type',
        }

        pane_energy_values_field_map = {
            'Window Type': 'window_type',
            'D/T': 'd_t',
            'Outs pane #': 'outs_pane_number',
            'Middle pane #': 'middle_pane_number',
            'Inside pane #': 'inside_pane_number',
            'Zone': 'zone',
            'U Value': 'u_value',
            'Solar Heat Gain': 'solar_heat_gain',
            'Visual Transmittance': 'visual_transmittance',
            'Energy Rating': 'energy_rating',
            'Energy Star Certified Y/N': 'energy_star_certified_yn',
            'NRCAN Reference Number': 'nrcan_reference_number',
            'Layers of Glazing': 'layers_of_glazing',
            'Model Glazing description': 'model_glazing_description',
        }

        patio_door_field_map = {
            'No.': 'no',
            'Description': 'description',
            'Price': 'price',
            'Stock Door': 'stock_door',
            'Manufacturer': 'manufacturer',
        }

        stain_colour_field_map = {
            'Stain No': 'stain_no',
            'Description': 'description',
        }

        window_items_field_map = {
            'Item Number': 'item_number',
            'Item Description': 'item_description',
            'Item Type': 'item_type',
            'Group Number': 'group_number',
            'Outside Color': 'outside_color',
            'Urban Output': 'urban_output',
            'Inside Color': 'inside_color',
            'Painted Price Outside': 'painted_price_outside',
            'Painted Price Inside': 'painted_price_inside',
            'Stain Price Outside': 'stain_price_outside',
            'Stain Price Inside': 'stain_price_inside',
            'URBAN Material': 'urban_material',
            'URBAN Model': 'urban_model',
            'URBAN Part': 'urban_part',
            'URBAN Code Digit': 'urban_code_digit',
            'URBAN # of Bins': 'urban_bins',
            'URBAN CSV File Name': 'urban_csv_file_name',
            'URBAN Width Label': 'urban_width_label',
            'URBAN Ht Label': 'urban_ht_label',
            'URBAN Item Size for Barcode': 'urban_item_size_for_barcode',
        }

        window_types_field_map = {
            'Type': 'type',
            'Description': 'description',
            'Max Wid': 'max_wid',
            'Min Wid': 'min_wid',
            'Max Ht': 'max_ht',
            'Min Ht': 'min_ht',
            'FH': 'fh',
            'Style': 'style',
            'Price Code': 'price_code',
        }

        # CNC outputs field mappings
        cnc_output_log_field_map = {
            'SIZE': 'size',
            'H AND W': 'h_and_w',
            'BIN ': 'bin',
            'LINE NUMBER': 'line_number',
            'PROFILE TYPE': 'profile_type',
            'LABEL': 'label',
            'ORDER NUMBER': 'order_number',
            'WINDOW_TYPE': 'window_type',
            'WINDOW SIZE': 'window_size',
            'WINDOW LINE': 'window_line',
            'OT': 'ot',
            'COLOUR IN': 'colour_in',
            'COLOUR OUT': 'colour_out',
            'RUBBER COLOUR': 'rubber_colour',
            'COMPANY NAME': 'company_name',
            'CUSTOMER PO': 'customer_po',
            'CASING_ID': 'casing_id',
            'DATE': 'date',
            'TIME': 'time',
        }

        opt_label_field_map = {
            'PRINT SEQUENCE': 'print_sequence',
            'ORDER NUMBER': 'order_number',
            'OT': 'ot',
            'SPACER': 'spacer',
            'WINDOW TYPE': 'window_type',
            'BARCODE': 'barcode',
            'COMPNAY NAME': 'company_name',
            'PICE ID': 'piece_id',
            'WIDTH': 'width',
            'HEIGHT': 'height',
            'GLASS TYPE': 'glass_type',
            'NRC': 'nrc',
            'CHAMBERS': 'chambers',
            'MODEL': 'model',
            'U FACTOR': 'u_factor',
            'SHGC': 'shgc',
            'VT': 'vt',
            'ER': 'er',
            'GRILL TYPE': 'grill_type',
            'ENERGY STAR': 'energy_star',
            'MODEL2': 'model2',
            'DATE': 'date',
            'TIME': 'time',
        }
        
        # Select appropriate field mapping
        if self.model_selection == 'external.file.customer.data':
            field_map = customer_field_map
        elif self.model_selection in ['external.file.casing.cutting',
                                      'external.file.extension.cutting',
                                      'external.file.glass.report',
                                      'external.file.mullion.cutting',
                                      'external.file.screen.cutting',
                                      'external.file.stop.cutting']:
            field_map = cnc_inputs_field_map
        elif self.model_selection == 'external.file.door.option':
            field_map = door_option_field_map
        elif self.model_selection == 'external.file.gentek.colour':
            field_map = gentek_colour_field_map
        elif self.model_selection == 'external.file.glass.types':
            field_map = glass_types_field_map
        elif self.model_selection == 'external.file.griil.types':
            field_map = griil_types_field_map
        elif self.model_selection == 'external.file.kaycan.colour':
            field_map = kaycan_colour_field_map
        elif self.model_selection == 'external.file.misc.items':
            field_map = misc_items_field_map
        elif self.model_selection == 'external.file.option.table':
            field_map = option_table_field_map
        elif self.model_selection == 'external.file.pane.energy.values':
            field_map = pane_energy_values_field_map
        elif self.model_selection == 'external.file.patio.door':
            field_map = patio_door_field_map
        elif self.model_selection == 'external.file.stain.colour':
            field_map = stain_colour_field_map
        elif self.model_selection == 'external.file.window.items':
            field_map = window_items_field_map
        elif self.model_selection == 'external.file.window.types':
            field_map = window_types_field_map
        elif self.model_selection in ['external.file.casing.log',
                                       'external.file.extention.log',
                                       'external.file.glasstop.log',
                                       'external.file.screen.log']:
            field_map = cnc_output_log_field_map
        elif self.model_selection == 'external.file.opt.label':
            field_map = opt_label_field_map
        elif self.model_selection == 'external.file.invoice.dates':
            field_map = invoice_dates_field_map
        elif self.model_selection == 'external.file.payment':
            field_map = payment_field_map
        elif self.model_selection == 'external.file.quotation.to.order':
            field_map = quotation_to_order_field_map
        elif self.model_selection == 'external.file.windows.entry':
            field_map = windows_entry_field_map
        elif self.model_selection == 'external.file.work.order2':
            field_map = work_order2_field_map
        elif self.model_selection == 'external.file.work.order':
            field_map = work_order_field_map
        elif self.model_selection == 'external.file.new.orders':
            field_map = new_orders_field_map
        else:
            field_map = None
        
        for row_num, row in enumerate(csv_reader, start=2):
            try:
                if field_map:
                    # Map CSV columns to model fields
                    vals = {}
                    for csv_field, model_field in field_map.items():
                        if csv_field in row:
                            value = row[csv_field].strip() if row[csv_field] else False
                            # Convert numeric fields
                            if model_field in ['discount_percent', 'oceanview_door_discount',
                                             'vista_door_discount', 'credit_limit', 'rebate_percent',
                                             'mp_lock_price', 'fh_price', 'pst_rate', 'gst_rate',
                                             'hst_rate', 'white_packing_charge', 'colour_packing_charge',
                                             'glass_only_packing', 'outside_color_8_upcharge',
                                             'surcharge_percent', 'outside_color_12_upcharge',
                                             'glass_discount', 'option_discount', 'surcharge',
                                             'sub_total', 'taxes', 'deposit', 'amount_due',
                                             'price', 'discount', 'price_3_mil_sf', 'price_4_mil_sf',
                                             'price_5_mil_sf', 'price_6_mil_sf', 'star_price',
                                             'white_price', 'colour_price', 'stain_price',
                                             'outs_painted_price', 'inside_painted_price',
                                             'outs_stain_price', 'inside_stain_price',
                                             'u_value', 'solar_heat_gain', 'visual_transmittance',
                                             'energy_rating', 'painted_price_outside',
                                             'painted_price_inside', 'stain_price_outside',
                                             'stain_price_inside', 'width', 'height', 'sq_f']:
                                try:
                                    vals[model_field] = float(value) if value else 0.0
                                except ValueError:
                                    vals[model_field] = 0.0
                            elif model_field in ['xtra_white_days', 'xtra_color_days',
                                                 'windows_qty', 'line_qty', 'opening_qty', 'qty',
                                                 'width_qty', 'ht_qty', 'urban_bins', 'min',
                                                 'print_sequence']:
                                try:
                                    vals[model_field] = int(value) if value else 0
                                except ValueError:
                                    vals[model_field] = 0
                            else:
                                vals[model_field] = value
                else:
                    # For models with simple name/data structure
                    vals = {
                        'name': str(row_num),
                        'data': str(row)
                    }
                
                if vals:
                    model.create(vals)
                    records_created += 1
                    
            except Exception as e:
                errors.append(f"Row {row_num}: {str(e)}")
        
        # Show result message
        message = f"Import completed!\n\n"
        message += f"Records created: {records_created}\n"
        if errors:
            message += f"\nErrors ({len(errors)}):\n" + "\n".join(errors[:10])
            if len(errors) > 10:
                message += f"\n... and {len(errors) - 10} more errors"
        
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Import Complete',
                'message': message,
                'type': 'success' if not errors else 'warning',
                'sticky': True,
            }
        }
