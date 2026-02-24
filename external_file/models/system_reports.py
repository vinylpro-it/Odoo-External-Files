# -*- coding: utf-8 -*-

from odoo import models, fields, api


class InvoiceDates(models.Model):
    _name = 'external.file.invoice.dates'
    _description = 'Invoice Dates'

    order_number = fields.Char(string='Order Number')
    company = fields.Char(string='Company')
    invoice_date = fields.Char(string='Invoice Date')
    invoice_number = fields.Char(string='Invoice Number')
    live_or_test = fields.Char(string='Live Or Test')
    original_order_number = fields.Char(string='Original Order #')


class Payment(models.Model):
    _name = 'external.file.payment'
    _description = 'Payment'

    order_number = fields.Char(string='Order #')
    acct = fields.Char(string='Acct')
    dealer_name = fields.Char(string='Dealer Name')
    customer_po = fields.Char(string='Customer PO')
    surcharge = fields.Float(string='Surcharge')
    sub_total = fields.Float(string='Sub Total')
    taxes = fields.Float(string='Taxes')
    deposit = fields.Float(string='Deposit')
    amount_due = fields.Float(string='Amount Due')


class QuotationToOrder(models.Model):
    _name = 'external.file.quotation.to.order'
    _description = 'Quotation To Order'

    quotation_number = fields.Char(string='Quotation Number')
    to_order_number = fields.Char(string='To Order Number')
    windows_qty = fields.Integer(string='Windows Qty')
    line_qty = fields.Integer(string='Line Qty')
    opening_qty = fields.Integer(string='Opening Qty')
    user_name = fields.Char(string='User Name')
    order_date = fields.Char(string='Order Date')
    system = fields.Char(string='System')
    output_date = fields.Char(string='Output Date')
    dealer_name = fields.Char(string='Dealer Name')


class WindowsEntry(models.Model):
    _name = 'external.file.windows.entry'
    _description = 'Windows Entry'

    order_number = fields.Char(string='Order Number')
    quotation_number = fields.Char(string='Quotation Number')
    windows_qty = fields.Integer(string='Windows Qty')
    line_qty = fields.Integer(string='Line Qty')
    opening_qty = fields.Integer(string='Opening Qty')
    user_name = fields.Char(string='User Name')
    order_date = fields.Char(string='Order Date')
    system = fields.Char(string='System')
    output_date = fields.Char(string='Output Date')
    dealer_name = fields.Char(string='Dealer Name')


class WorkOrder2(models.Model):
    _name = 'external.file.work.order2'
    _description = 'Work Order 2'

    order_number = fields.Char(string='Order #')
    po = fields.Char(string='PO')
    tag = fields.Char(string='Tag')
    dealer = fields.Char(string='Dealer')
    order_date = fields.Char(string='Order Date')
    due_date = fields.Char(string='Due Date')
    window_description = fields.Char(string='Window Description')
    description = fields.Char(string='Description')
    qty = fields.Integer(string='Qty')
    line_1 = fields.Char(string='Line #1')
    note = fields.Char(string='Note')


class WorkOrder(models.Model):
    _name = 'external.file.work.order'
    _description = 'Work Order'

    order_number = fields.Char(string='Order #')
    po = fields.Char(string='PO')
    tag = fields.Char(string='Tag')
    dealer = fields.Char(string='Dealer')
    order_date = fields.Char(string='Order Date')
    due_date = fields.Char(string='Due Date')
    window_description = fields.Char(string='Window Description')
    description = fields.Char(string='Description')
    options = fields.Char(string='Options')
    qty = fields.Integer(string='Qty')
    line_1 = fields.Char(string='Line #1')
    note = fields.Char(string='Note')


class NewOrders(models.Model):
    _name = 'external.file.new.orders'
    _description = 'New Orders'

    date = fields.Char(string='Date')
    order_number = fields.Char(string='Order #')
    dealer = fields.Char(string='Dealer')
    po_number = fields.Char(string='PO #')
    user = fields.Char(string='User')
