# -*- coding: utf-8 -*-

from odoo import models, fields, api


class CasingCutting(models.Model):
    _name = 'external.file.casing.cutting'
    _description = 'Casing Cutting'
    _order = 'date desc, time desc'

    h_w = fields.Char(string='H_W')
    bin = fields.Char(string='BIN')
    order_line = fields.Char(string='Order Line')
    material = fields.Char(string='Material')
    label = fields.Char(string='Label')
    order = fields.Char(string='Order')
    window = fields.Char(string='Window')
    windows_size = fields.Char(string='Windows Size')
    rossette = fields.Char(string='Rossette')
    casing_line = fields.Char(string='Casing Line')
    company = fields.Char(string='Company')
    po = fields.Char(string='PO')
    date = fields.Char(string='Date')
    time = fields.Char(string='Time')
    user = fields.Char(string='User')
    id_external = fields.Char(string='ID')


class ExtensionCutting(models.Model):
    _name = 'external.file.extension.cutting'
    _description = 'Extension Cutting'
    _order = 'date desc, time desc'

    h_w = fields.Char(string='H_W')
    bin = fields.Char(string='BIN')
    order_line = fields.Char(string='Order Line')
    material = fields.Char(string='Material')
    label = fields.Char(string='Label')
    order = fields.Char(string='Order')
    window = fields.Char(string='Window')
    windows_size = fields.Char(string='Windows Size')
    rossette = fields.Char(string='Rossette')
    casing_line = fields.Char(string='Casing Line')
    company = fields.Char(string='Company')
    po = fields.Char(string='PO')
    date = fields.Char(string='Date')
    time = fields.Char(string='Time')
    user = fields.Char(string='User')
    id_external = fields.Char(string='ID')


class FramesCutting(models.Model):
    _name = 'external.file.frames.cutting'
    _description = 'Frames Cutting'

    # Fields will be added based on actual CSV structure
    name = fields.Char(string='Name', required=True)
    data = fields.Text(string='Data')


class GlassReport(models.Model):
    _name = 'external.file.glass.report'
    _description = 'Glass Report'
    _order = 'date desc, time desc'

    h_w = fields.Char(string='H_W')
    bin = fields.Char(string='BIN')
    order_line = fields.Char(string='Order Line')
    material = fields.Char(string='Material')
    label = fields.Char(string='Label')
    order = fields.Char(string='Order')
    window = fields.Char(string='Window')
    windows_size = fields.Char(string='Windows Size')
    rossette = fields.Char(string='Rossette')
    casing_line = fields.Char(string='Casing Line')
    company = fields.Char(string='Company')
    po = fields.Char(string='PO')
    date = fields.Char(string='Date')
    time = fields.Char(string='Time')
    user = fields.Char(string='User')
    id_external = fields.Char(string='ID')


class MullionCutting(models.Model):
    _name = 'external.file.mullion.cutting'
    _description = 'Mullion Cutting'
    _order = 'date desc, time desc'

    h_w = fields.Char(string='H_W')
    bin = fields.Char(string='BIN')
    order_line = fields.Char(string='Order Line')
    material = fields.Char(string='Material')
    label = fields.Char(string='Label')
    order = fields.Char(string='Order')
    window = fields.Char(string='Window')
    windows_size = fields.Char(string='Windows Size')
    rossette = fields.Char(string='Rossette')
    casing_line = fields.Char(string='Casing Line')
    company = fields.Char(string='Company')
    po = fields.Char(string='PO')
    date = fields.Char(string='Date')
    time = fields.Char(string='Time')
    user = fields.Char(string='User')
    id_external = fields.Char(string='ID')


class ScreenCutting(models.Model):
    _name = 'external.file.screen.cutting'
    _description = 'Screen Cutting'
    _order = 'date desc, time desc'

    h_w = fields.Char(string='H_W')
    bin = fields.Char(string='BIN')
    order_line = fields.Char(string='Order Line')
    material = fields.Char(string='Material')
    label = fields.Char(string='Label')
    order = fields.Char(string='Order')
    window = fields.Char(string='Window')
    windows_size = fields.Char(string='Windows Size')
    rossette = fields.Char(string='Rossette')
    casing_line = fields.Char(string='Casing Line')
    company = fields.Char(string='Company')
    po = fields.Char(string='PO')
    date = fields.Char(string='Date')
    time = fields.Char(string='Time')
    user = fields.Char(string='User')
    id_external = fields.Char(string='ID')


class StopCutting(models.Model):
    _name = 'external.file.stop.cutting'
    _description = 'Stop Cutting'
    _order = 'date desc, time desc'

    h_w = fields.Char(string='H_W')
    bin = fields.Char(string='BIN')
    order_line = fields.Char(string='Order Line')
    material = fields.Char(string='Material')
    label = fields.Char(string='Label')
    order = fields.Char(string='Order')
    window = fields.Char(string='Window')
    windows_size = fields.Char(string='Windows Size')
    rossette = fields.Char(string='Rossette')
    casing_line = fields.Char(string='Casing Line')
    company = fields.Char(string='Company')
    po = fields.Char(string='PO')
    date = fields.Char(string='Date')
    time = fields.Char(string='Time')
    user = fields.Char(string='User')
    id_external = fields.Char(string='ID')
