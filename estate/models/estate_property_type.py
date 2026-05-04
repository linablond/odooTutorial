from odoo import models, fields, api

class EstatePropertyType(models.Model):
    _name = 'estate.property.type'
    _description = 'Real Estate Property Type'
    _order = 'sequence, name'

    name = fields.Char(string='Name', required=True)
    sequence = fields.Integer(string='Sequence', default=10)

    property_ids = fields.One2many('estate.property', 'property_type_id', string='Properties')
    
    offer_count = fields.Integer(string='Offer Count', compute='_compute_offer_count')

    _sql_constraints = [
        ('unique_name', 'UNIQUE(name)', 'Property type names must be unique.'),
    ]

    @api.depends('property_ids.offer_ids')
    def _compute_offer_count(self):
        for record in self:
            offers = record.property_ids.mapped('offer_ids')
            record.offer_count = len(offers)