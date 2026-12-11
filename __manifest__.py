# -*- coding: utf-8 -*-
{
	'name': 'Restricted Vendor',
	'version': '20.0.1.0.0',
	'author': 'Taarzan',
	'depends': ['base','purchase'],
	'category': 'Sales',
	'installable': True,
	'sequence': 4,
	'license': 'LGPL-3',
	'summary': 'Restricts number of products for vendor',
	'description': 'Restricts the user from buying more than allowed number of products which can be setup in vendor profile',
	'data': [
		'views/res_partner_views.xml',
		'views/purchase_order_views.xml',
	]
}