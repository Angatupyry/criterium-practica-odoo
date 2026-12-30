from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.exceptions import ValidationError


class ServiceWarranty(models.Model):
    _name = "servicio.garantia"
    _description = "Garantía de repuesto"
    _order = "fecha_vencimiento, id"

    orden_id = fields.Many2one("servicio.orden", string="Orden", required=True, ondelete="restrict")
    linea_id = fields.Many2one("servicio.orden.linea", string="Línea", ondelete="restrict")
    partner_id = fields.Many2one(
        "res.partner", string="Cliente", related="orden_id.partner_id", store=True
    )
    descripcion = fields.Char(string="Repuesto", required=True)
    meses = fields.Integer(string="Meses de garantía", required=True)
    fecha_inicio = fields.Date(string="Desde", required=True)
    fecha_vencimiento = fields.Date(
        string="Vence", compute="_compute_fecha_vencimiento", store=True
    )

    @api.depends("fecha_inicio", "meses")
    def _compute_fecha_vencimiento(self):
        for garantia in self:
            if garantia.fecha_inicio:
                garantia.fecha_vencimiento = garantia.fecha_inicio + relativedelta(
                    months=garantia.meses
                )
            else:
                garantia.fecha_vencimiento = False

    @api.constrains("meses")
    def _check_meses(self):
        for garantia in self:
            if garantia.meses <= 0:
                raise ValidationError("Los meses de garantía deben ser mayores a cero.")
