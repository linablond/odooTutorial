from odoo import http
from odoo.http import request
import json


class EstatePropertyController(http.Controller):

    @http.route('/estate/properties', auth='none',website=True, type="json", methods=["GET"])
    def list_properties(self, **kwargs):
        properties = request.env['estate.property'].sudo().search([])

        data = []

        for p in properties:
            data.append({
                "id": p.id,
                "name": p.name,
                "expected_price": p.expected_price,
                "selling_price": p.selling_price,
                "state": p.state
            })

        return request.make_response(
            json.dumps(data),
            headers=[('Content-Type', 'application/json')]
        )