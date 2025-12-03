# -*- coding: utf-8 -*- 
from odoo import models, fields, api 


class medidorcansancio(models.Model): 
     _name = 'medidorcansancio.medidorcansancio' 
     _description = 'Medidor de sueño para informar a los alumnos' 

     alumnos = fields.Char(string="Nombre del Alumno") 
      
     nivel_cansancio = fields.Selection([ 
         ('1', '1 - Despierto y Fresco'), 
         ('2', '2'), 
         ('3', '3'), 
         ('4', '4 - Algo cansado'), 
         ('5', '5'), 
         ('6', '6'), 
         ('7', '7 - Muy cansado'), 
         ('8', '8'), 
         ('9', '9'), 
         ('10', '10 - Colapso Inminente'), 
     ], string= "Nivel de Cansancio", required=True)  
      
     bebida_recomendado = fields.Char( 
         string='Bebida Recomendada',  
         compute='_calcular_bebida',  
         store=True 
     ) 

     @api.depends('nivel_cansancio')  
     def _calcular_bebida(self): 
         for record in self: 
             sueno = int(record.nivel_cansancio) if record.nivel_cansancio else 0 
              
             if 1 <= sueno <= 3: 
                 record.bebida_recomendado = 'Café con leche' 
             elif 4 <= sueno <= 6: 
                 record.bebida_recomendado = 'Café solo largo' 
             elif 7 <= sueno <= 9: 
                 record.bebida_recomendado = 'Café solo larguísimo' 
             elif sueno == 10: 
                 record.bebida_recomendado = 'Inyección de adrenalina' 
             else: 
                 record.bebida_recomendado = 'No válido / Indefinido'