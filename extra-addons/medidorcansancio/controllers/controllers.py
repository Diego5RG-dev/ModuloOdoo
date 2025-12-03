# -*- coding: utf-8 -*-
# from odoo import http


# class Medidorcansancio(http.Controller):
#     @http.route('/medidorcansancio/medidorcansancio', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/medidorcansancio/medidorcansancio/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('medidorcansancio.listing', {
#             'root': '/medidorcansancio/medidorcansancio',
#             'objects': http.request.env['medidorcansancio.medidorcansancio'].search([]),
#         })

#     @http.route('/medidorcansancio/medidorcansancio/objects/<model("medidorcansancio.medidorcansancio"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('medidorcansancio.object', {
#             'object': obj
#         })

