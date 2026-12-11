# -*- coding: utf-8 -*-
from odoo import models,fields


class ResPartner(models.Model):
	_inherit = 'res.partner'
	
	restricted = fields.Boolean(string='Restricted', default=False, copy=False)
	restricted_count = fields.Integer(string='Max Number', copy=False)