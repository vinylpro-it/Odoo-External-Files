# -*- coding: utf-8 -*-

from odoo import models, fields, api


class CasingLog(models.Model):
    _name = 'external.file.casing.log'
    _description = 'Casing Log'

    size = fields.Char(string='Size')
    h_and_w = fields.Char(string='H And W')
    bin = fields.Char(string='Bin')
    line_number = fields.Char(string='Line Number')
    profile_type = fields.Char(string='Profile Type')
    label = fields.Char(string='Label')
    order_number = fields.Char(string='Order Number')
    window_type = fields.Char(string='Window Type')
    window_size = fields.Char(string='Window Size')
    window_line = fields.Char(string='Window Line')
    ot = fields.Char(string='OT')
    colour_in = fields.Char(string='Colour In')
    colour_out = fields.Char(string='Colour Out')
    rubber_colour = fields.Char(string='Rubber Colour')
    company_name = fields.Char(string='Company Name')
    customer_po = fields.Char(string='Customer PO')
    casing_id = fields.Char(string='Casing ID')
    date = fields.Char(string='Date')
    time = fields.Char(string='Time')


class ExtentionLog(models.Model):
    _name = 'external.file.extention.log'
    _description = 'Extention Log'

    size = fields.Char(string='Size')
    h_and_w = fields.Char(string='H And W')
    bin = fields.Char(string='Bin')
    line_number = fields.Char(string='Line Number')
    profile_type = fields.Char(string='Profile Type')
    label = fields.Char(string='Label')
    order_number = fields.Char(string='Order Number')
    window_type = fields.Char(string='Window Type')
    window_size = fields.Char(string='Window Size')
    window_line = fields.Char(string='Window Line')
    ot = fields.Char(string='OT')
    colour_in = fields.Char(string='Colour In')
    colour_out = fields.Char(string='Colour Out')
    rubber_colour = fields.Char(string='Rubber Colour')
    company_name = fields.Char(string='Company Name')
    customer_po = fields.Char(string='Customer PO')
    casing_id = fields.Char(string='Casing ID')
    date = fields.Char(string='Date')
    time = fields.Char(string='Time')


class GlasstopLog(models.Model):
    _name = 'external.file.glasstop.log'
    _description = 'Glasstop Log'

    size = fields.Char(string='Size')
    h_and_w = fields.Char(string='H And W')
    bin = fields.Char(string='Bin')
    line_number = fields.Char(string='Line Number')
    profile_type = fields.Char(string='Profile Type')
    label = fields.Char(string='Label')
    order_number = fields.Char(string='Order Number')
    window_type = fields.Char(string='Window Type')
    window_size = fields.Char(string='Window Size')
    window_line = fields.Char(string='Window Line')
    ot = fields.Char(string='OT')
    colour_in = fields.Char(string='Colour In')
    colour_out = fields.Char(string='Colour Out')
    rubber_colour = fields.Char(string='Rubber Colour')
    company_name = fields.Char(string='Company Name')
    customer_po = fields.Char(string='Customer PO')
    casing_id = fields.Char(string='Casing ID')
    date = fields.Char(string='Date')
    time = fields.Char(string='Time')


class OptLabel(models.Model):
    _name = 'external.file.opt.label'
    _description = 'Opt Label'

    print_sequence = fields.Integer(string='Print Sequence')
    order_number = fields.Char(string='Order Number')
    ot = fields.Char(string='OT')
    spacer = fields.Char(string='Spacer')
    window_type = fields.Char(string='Window Type')
    barcode = fields.Char(string='Barcode')
    company_name = fields.Char(string='Company Name')
    piece_id = fields.Char(string='Piece ID')
    width = fields.Float(string='Width')
    height = fields.Float(string='Height')
    glass_type = fields.Char(string='Glass Type')
    nrc = fields.Char(string='NRC')
    chambers = fields.Char(string='Chambers')
    model = fields.Char(string='Model')
    u_factor = fields.Char(string='U Factor')
    shgc = fields.Char(string='SHGC')
    vt = fields.Char(string='VT')
    er = fields.Char(string='ER')
    grill_type = fields.Char(string='Grill Type')
    energy_star = fields.Char(string='Energy Star')
    model2 = fields.Char(string='Model2')
    date = fields.Char(string='Date')
    time = fields.Char(string='Time')


class ScreenLog(models.Model):
    _name = 'external.file.screen.log'
    _description = 'Screen Log'

    size = fields.Char(string='Size')
    h_and_w = fields.Char(string='H And W')
    bin = fields.Char(string='Bin')
    line_number = fields.Char(string='Line Number')
    profile_type = fields.Char(string='Profile Type')
    label = fields.Char(string='Label')
    order_number = fields.Char(string='Order Number')
    window_type = fields.Char(string='Window Type')
    window_size = fields.Char(string='Window Size')
    window_line = fields.Char(string='Window Line')
    ot = fields.Char(string='OT')
    colour_in = fields.Char(string='Colour In')
    colour_out = fields.Char(string='Colour Out')
    rubber_colour = fields.Char(string='Rubber Colour')
    company_name = fields.Char(string='Company Name')
    customer_po = fields.Char(string='Customer PO')
    casing_id = fields.Char(string='Casing ID')
    date = fields.Char(string='Date')
    time = fields.Char(string='Time')


class UrbanCutting(models.Model):
    _name = 'external.file.urban.cutting'
    _description = 'Urban Cutting'

    name = fields.Char(string='Name', required=True)
    data = fields.Text(string='Data')


class Wrapping(models.Model):
    _name = 'external.file.wrapping'
    _description = 'Wrapping'

    name = fields.Char(string='Name', required=True)
    data = fields.Text(string='Data')
