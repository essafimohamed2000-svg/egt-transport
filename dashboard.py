from odoo import models,api
class Dash(models.Model):
 _name='egt.dashboard'
 @api.model
 def get(self):
  t=self.env['egt.trip'].search([])
  return {'trips':len(t)}
