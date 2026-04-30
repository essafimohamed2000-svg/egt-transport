from odoo import models,fields,api
class Trip(models.Model):
 _name='egt.trip'
 name=fields.Char()
 distance=fields.Float()
 fuel_price=fields.Float()
 consumption=fields.Float(default=30)
 fuel_cost=fields.Float(compute="_f")
 selling_price=fields.Float()
 profit=fields.Float(compute="_p")

 @api.depends('distance','fuel_price','consumption')
 def _f(self):
  for r in self:
   r.fuel_cost=(r.distance*r.consumption/100)*r.fuel_price

 @api.depends('selling_price','fuel_cost')
 def _p(self):
  for r in self:
   r.profit=r.selling_price-r.fuel_cost

 def action_invoice(self):
  inv=self.env['account.move'].create({
   'move_type':'out_invoice',
   'partner_id':1,
   'invoice_line_ids':[(0,0,{
    'name':r.name,
    'price_unit':r.selling_price,
    'quantity':1})]})
  return inv
