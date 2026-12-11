# -*- coding: utf-8 -*-
from odoo import models,fields,api
from odoo.exceptions import ValidationError


class PurchaseOrder(models.Model):
	_inherit = 'purchase.order'
	
	restricted = fields.Boolean(string='Restricted', related='partner_id.restricted')
	restricted_count = fields.Integer(string='Max Number', related='partner_id.restricted_count')
	
	@api.onchange('order_line')
	def _onchange_order_line(self):
		if self.restricted and len(self.order_line)> self.restricted_count:
			raise ValidationError(f'Only {self.restricted_count} products can be added')