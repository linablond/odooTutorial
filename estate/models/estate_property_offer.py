from odoo import models, fields, api
from datetime import timedelta

class EstatePropertyOffer(models.Model):
    _name = 'estate.property.offer'
    _description = 'Real Estate Property Offer'
    _order = 'price desc'

    price = fields.Float(string='Price', required=True)
    status = fields.Selection(
        [('accepted', 'Accepted'), ('refused', 'Refused')],
        string='Status', copy=False
    )
    partner_id = fields.Many2one('res.partner', string='Partner', required=True)
    property_id = fields.Many2one('estate.property', string='Property', required=True)
    validity = fields.Integer(string='Validity (days)', default=7)
    date_deadline = fields.Date(string='Deadline', compute='_compute_date_deadline', inverse='_inverse_date_deadline')
    property_type_id = fields.Many2one(related='property_id.property_type_id', store=True, string='Property Type')

    @api.depends('create_date', 'validity')
    def _compute_date_deadline(self):
        for offer in self:
            base_date = offer.create_date or fields.Datetime.now()
            validity = offer.validity or 0

            offer.date_deadline = (base_date + timedelta(days=validity)).date()

    def _inverse_date_deadline(self):
        for offer in self:
            if offer.create_date and offer.date_deadline:
                offer.validity = (offer.date_deadline - offer.create_date.date()).days
         
    def accept_offer(self):
        for offer in self:
            offer.status = 'accepted'
            offer.property_id.selling_price = offer.price
            offer.property_id.state = 'offer_accepted'
            offer.property_id.buyer_id = offer.partner_id
        self.invalidate_recordset()  # Invalidate cache to ensure best_price is recomputed

    def refuse_offer(self):
        for offer in self:
            offer.status = 'refused'
        self.invalidate_recordset()  # Invalidate cache to ensure best_price is recomputed

    sql_constraints = [
        ('check_price_positive', 'CHECK(price > 0)', 'Offer price must be positive')
    ]