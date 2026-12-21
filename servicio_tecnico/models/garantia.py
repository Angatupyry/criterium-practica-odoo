from dateutil.relativedelta import relativedelta

from odoo import api, fields, models


class Garantia(models.Model):
    _name = "servicio.garantia"
    _description = "Garantía de repuesto"
    _order = "fecha_vencimiento asc"

    orden_id = fields.Many2one(
        "servicio.orden", string="Orden de servicio", required=True, ondelete="restrict"
    )
    linea_id = fields.Many2one(
        "servicio.orden.linea", string="Línea", required=True, ondelete="restrict"
    )
    partner_id = fields.Many2one(
        related="orden_id.partner_id", string="Cliente", store=True
    )
    descripcion = fields.Char(
        related="linea_id.descripcion", string="Repuesto", store=True
    )
    fecha_inicio = fields.Date(string="Fecha inicio", required=True)
    fecha_vencimiento = fields.Date(string="Fecha vencimiento", compute="_compute_vencimiento", store=True)
    meses_garantia = fields.Integer(related="linea_id.meses_garantia", store=True)

    @api.depends("fecha_inicio", "meses_garantia")
    def _compute_vencimiento(self):
        for g in self:
            if g.fecha_inicio and g.meses_garantia:
                g.fecha_vencimiento = g.fecha_inicio + relativedelta(months=g.meses_garantia)
            else:
                g.fecha_vencimiento = False
