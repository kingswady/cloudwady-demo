from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    customer_since = fields.Date(string="Customer since")
