# -*- coding: utf-8 -*-

from odoo import models, fields, api


class CustomerData(models.Model):
    _name = 'external.file.customer.data'
    _description = 'Customer Data'

    acct = fields.Char(string='Acct #')
    name = fields.Char(string='Name')
    inactive = fields.Char(string='InActive')
    address = fields.Char(string='Address')
    city = fields.Char(string='City')
    prov_state = fields.Char(string='Prov/State')
    postal_zip = fields.Char(string='Postal/Zip')
    fst = fields.Char(string='FST #')
    pst = fields.Char(string='PST #')
    phone = fields.Char(string='Phone #')
    fax = fields.Char(string='Fax #')
    ship_via = fields.Char(string='Ship Via')
    sort_name = fields.Char(string='Sort Name')
    contact = fields.Char(string='Contact')
    terms_code = fields.Char(string='Terms Code')
    gst_yn = fields.Char(string='GST (Y/N)')
    usa_account_yn = fields.Char(string='USA Account (Y/N)')
    discount_su_yn = fields.Char(string='Discount SU (Y/N)')
    discount_percent = fields.Float(string='Discount %')
    oceanview_door_discount = fields.Float(string='Oceanview Door Discount %')
    vista_door_discount = fields.Float(string='Vista Door Discount %')
    credit_limit = fields.Float(string='Credit Limit')
    rebate_percent = fields.Float(string='Rebate %')
    date_opened_ymd = fields.Char(string='Date Opened YMD')
    free_mp_lock_yn = fields.Char(string='Free MP Lock Y/N')
    mp_lock_price = fields.Float(string='MP Lock Price')
    fh_price = fields.Float(string='FH Price')
    xtra_white_days = fields.Integer(string='Xtra White Days')
    xtra_color_days = fields.Integer(string='Xtra Color Days')
    remark_1 = fields.Text(string='Remark 1')
    remark_2 = fields.Text(string='Remark 2')
    remark_3 = fields.Text(string='Remark 3')
    remark_4 = fields.Text(string='Remark 4')
    remark_5 = fields.Text(string='Remark 5')
    mobile = fields.Char(string='Mobile #')
    email = fields.Char(string='E Mail Addr')
    second_email = fields.Char(string='2nd E Mail')
    pst_rate = fields.Float(string='PST Rate')
    gst_rate = fields.Float(string='GST Rate')
    hst_rate = fields.Float(string='HST Rate')
    total_only_ack_yn = fields.Char(string='Total Only on Order Acknowledgement Y/N')
    total_only_quotes_yn = fields.Char(string='Total Only on Quotes Y/N')
    white_packing_charge = fields.Float(string='White Packing Charge')
    colour_packing_charge = fields.Float(string='Colour Packing Charge')
    glass_only_packing = fields.Float(string='Glass Only Packing Charge')
    outside_color_8_upcharge = fields.Float(string='Outside Color #8 Upcharge %(GENTEK)')
    surcharge_percent = fields.Float(string='Surcharge %')
    outside_color_12_upcharge = fields.Float(string='Outside Color #12 Upcharge %(KAYCAN)')
    glass_discount = fields.Float(string='Glass Discount')
    option_discount = fields.Float(string='Option Discount')


class DoorOption(models.Model):
    _name = 'external.file.door.option'
    _description = 'Door Option'

    door_no = fields.Char(string='Door No.')
    option_number = fields.Char(string='Option #')
    description = fields.Char(string='Description')
    price = fields.Float(string='Price')


class GentekColour(models.Model):
    _name = 'external.file.gentek.colour'
    _description = 'Gentek Colour'

    gentek_no = fields.Char(string='Gentek No')
    description = fields.Char(string='Description')


class GlassTypes(models.Model):
    _name = 'external.file.glass.types'
    _description = 'Glass Types'

    glass_no = fields.Char(string='No.')
    description = fields.Char(string='Description')
    optiway_code = fields.Char(string='Optiway Code')
    discount = fields.Text(string='Discount')
    available_for_outside = fields.Text(string='Available for Outside')
    available_for_middle = fields.Text(string='Available for Middle')
    available_for_inside = fields.Text(string='Available for Inside')
    price_3_mil_sf = fields.Float(string='3 Mil SF Price')
    price_4_mil_sf = fields.Float(string='4 Mil SF Price')
    price_5_mil_sf = fields.Float(string='5 Mil SF Price')
    price_6_mil_sf = fields.Float(string='6 Mil SF Price')
    mil = fields.Char(string='Mil')
    purchased = fields.Text(string='Purchased')
    part_name = fields.Char(string='Part Name')


class GriilTypes(models.Model):
    _name = 'external.file.griil.types'
    _description = 'Griil Types'

    griil_no = fields.Char(string='No')
    description = fields.Char(string='Description')
    georgian = fields.Char(string='Georgian')
    type = fields.Char(string='Type')
    color = fields.Char(string='Color')
    material = fields.Char(string='Material')
    sq_f = fields.Text(string='Sq/F')
    price = fields.Float(string='Price')
    star_price = fields.Float(string='Star Price')
    painted = fields.Char(string='Painted')
    min = fields.Integer(string='Min')


class KaycanColour(models.Model):
    _name = 'external.file.kaycan.colour'
    _description = 'Kaycan Colour'

    kaycan_no = fields.Char(string='Kaycan No')
    description = fields.Char(string='Description')


class MiscItems(models.Model):
    _name = 'external.file.misc.items'
    _description = 'Misc Items'

    misc_number = fields.Char(string='Misc #')
    description = fields.Char(string='Description')
    price = fields.Float(string='Price')
    u_m = fields.Char(string='U/M')
    discountable = fields.Char(string='Discountable')
    code = fields.Char(string='Code')


class OptionTable(models.Model):
    _name = 'external.file.option.table'
    _description = 'Option Table'

    no = fields.Char(string='No')
    input_size = fields.Char(string='Input Size')
    short_code = fields.Char(string='Short Code')
    type = fields.Char(string='Type')
    sm_casing = fields.Char(string='Sm Casing')
    lg_casing = fields.Char(string='Lg Casing')
    painted_inside = fields.Char(string='Painted Inside')
    painted_outside = fields.Char(string='Painted Outside')
    rosette = fields.Char(string='Rosette')
    xtra_number = fields.Char(string='Xtra #')
    description = fields.Char(string='Description')
    mat_code = fields.Char(string='Mat Code')
    pricing_width = fields.Char(string='Pricing Width')
    width_qty = fields.Integer(string='Width Qty')
    pricing_ht = fields.Char(string='Pricing Ht')
    ht_qty = fields.Integer(string='Ht Qty')
    stained = fields.Char(string='Stained')
    white_price = fields.Float(string='White Price')
    colour_price = fields.Float(string='Colour Price')
    stain_price = fields.Float(string='Stain Price')
    lin_fix_sq = fields.Char(string='Lin/Fix/Sq')
    cutting_width = fields.Char(string='Cutting Width')
    cutting_ht = fields.Char(string='Cutting Ht')
    bm_size_width = fields.Char(string='BM Size Width')
    bm_size_ht = fields.Char(string='BM Size Ht')
    urban = fields.Char(string='Urban')
    urban_material = fields.Char(string='Urban Material')
    urban_model = fields.Char(string='Urban Model')
    urban_part = fields.Char(string='Urban Part')
    urban_code = fields.Char(string='Urban Code')
    second_urban_folder = fields.Char(string='2nd Urban Folder')
    bins = fields.Char(string='Bins')
    outs_painted_price = fields.Float(string='Outs Painted Price')
    inside_painted_price = fields.Float(string='Inside Painted Price')
    outs_stain_price = fields.Float(string='Outs Stain Price')
    inside_stain_price = fields.Float(string='Inside Stain Price')
    report = fields.Char(string='Report')
    casing_type = fields.Char(string='Casing Type')


class PaneEnergyValues(models.Model):
    _name = 'external.file.pane.energy.values'
    _description = 'Pane Energy Values'

    window_type = fields.Char(string='Window Type')
    d_t = fields.Char(string='D/T')
    outs_pane_number = fields.Char(string='Outs Pane #')
    middle_pane_number = fields.Char(string='Middle Pane #')
    inside_pane_number = fields.Char(string='Inside Pane #')
    zone = fields.Char(string='Zone')
    u_value = fields.Float(string='U Value')
    solar_heat_gain = fields.Float(string='Solar Heat Gain')
    visual_transmittance = fields.Float(string='Visual Transmittance')
    energy_rating = fields.Float(string='Energy Rating')
    energy_star_certified_yn = fields.Char(string='Energy Star Certified Y/N')
    nrcan_reference_number = fields.Char(string='NRCAN Reference Number')
    layers_of_glazing = fields.Char(string='Layers of Glazing')
    model_glazing_description = fields.Char(string='Model Glazing Description')


class PatioDoor(models.Model):
    _name = 'external.file.patio.door'
    _description = 'Patio Door'

    no = fields.Char(string='No.')
    description = fields.Char(string='Description')
    price = fields.Float(string='Price')
    stock_door = fields.Char(string='Stock Door')
    manufacturer = fields.Char(string='Manufacturer')


class StainColour(models.Model):
    _name = 'external.file.stain.colour'
    _description = 'Stain Colour'

    stain_no = fields.Char(string='Stain No')
    description = fields.Char(string='Description')


class WindowItems(models.Model):
    _name = 'external.file.window.items'
    _description = 'Window Items'

    item_number = fields.Char(string='Item Number')
    item_description = fields.Char(string='Item Description')
    item_type = fields.Char(string='Item Type')
    group_number = fields.Char(string='Group Number')
    outside_color = fields.Char(string='Outside Color')
    urban_output = fields.Char(string='Urban Output')
    inside_color = fields.Char(string='Inside Color')
    painted_price_outside = fields.Float(string='Painted Price Outside')
    painted_price_inside = fields.Float(string='Painted Price Inside')
    stain_price_outside = fields.Float(string='Stain Price Outside')
    stain_price_inside = fields.Float(string='Stain Price Inside')
    urban_material = fields.Char(string='Urban Material')
    urban_model = fields.Char(string='Urban Model')
    urban_part = fields.Char(string='Urban Part')
    urban_code_digit = fields.Char(string='Urban Code Digit')
    urban_bins = fields.Integer(string='Urban # of Bins')
    urban_csv_file_name = fields.Char(string='Urban CSV File Name')
    urban_width_label = fields.Char(string='Urban Width Label')
    urban_ht_label = fields.Char(string='Urban Ht Label')
    urban_item_size_for_barcode = fields.Char(string='Urban Item Size for Barcode')


class WindowPrice(models.Model):
    _name = 'external.file.window.price'
    _description = 'Window Price'

    code = fields.Char(string='Code')
    up_to_sf_1 = fields.Float(string='Up To SF 1')
    white_1 = fields.Float(string='White 1')
    custom_1 = fields.Float(string='Custom 1')
    up_to_sf_2 = fields.Float(string='Up To SF 2')
    white_2 = fields.Float(string='White 2')
    custom_2 = fields.Float(string='Custom 2')
    up_to_sf_3 = fields.Float(string='Up To SF 3')
    white_3 = fields.Float(string='White 3')
    custom_3 = fields.Float(string='Custom 3')
    up_to_sf_4 = fields.Float(string='Up To SF 4')
    white_4 = fields.Float(string='White 4')
    custom_4 = fields.Float(string='Custom 4')
    up_to_sf_5 = fields.Float(string='Up To SF 5')
    white_5 = fields.Float(string='White 5')
    custom_5 = fields.Float(string='Custom 5')
    up_to_sf_6 = fields.Float(string='Up To SF 6')
    white_6 = fields.Float(string='White 6')
    custom_6 = fields.Float(string='Custom 6')
    up_to_sf_7 = fields.Float(string='Up To SF 7')
    white_7 = fields.Float(string='White 7')
    custom_7 = fields.Float(string='Custom 7')
    up_to_sf_8 = fields.Float(string='Up To SF 8')


class WindowTypes(models.Model):
    _name = 'external.file.window.types'
    _description = 'Window Types'

    type = fields.Char(string='Type')
    description = fields.Char(string='Description')
    max_wid = fields.Char(string='Max Wid')
    min_wid = fields.Char(string='Min Wid')
    max_ht = fields.Char(string='Max Ht')
    min_ht = fields.Char(string='Min Ht')
    fh = fields.Char(string='FH')
    style = fields.Char(string='Style')
    price_code = fields.Char(string='Price Code')
