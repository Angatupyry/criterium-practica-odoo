from dateutil.relativedelta import relativedelta

from odoo import api, fields, models


class Garantia(models.Model):
    _name = "servicio.garantia"
    _description = "Garantía de repuesto"
    _order = "fecha_vencimiento asc"

    orden_id = fields.Many2one("servicio.orden", string="Orden", required=True, ondelete="restrict")
    linea_id = fields.Many2one("servicio.orden.linea", string="Línea", ondelete="restrict")
    partner_id = fields.Many2one(related="orden_id.partner_id", string="Cliente", store=True)
    repuesto = fields.Char(string="Repuesto", required=True)
    meses = fields.Integer(string="Meses de garantía", required=True)
    fecha_inicio = fields.Date(string="Inicio", required=True)
    fecha_vencimiento = fields.Date(
        string="Vencimiento", compute="_compute_fecha_vencimiento", store=True, precompute=True
    )

    @api.depends("fecha_inicio", "meses")
    def _compute_fecha_vencimiento(self):
        for garantia in self:
            if garantia.fecha_inicio and garantia.meses:
                garantia.fecha_vencimiento = garantia.fecha_inicio + relativedelta(month=garantia.meses)
            else:
                garantia.fecha_vencimiento = False

    @api.depends("repuesto", "partner_id")
    def _compute_display_name(self):
        for garantia in self:
            garantia.display_name = f"{garantia.repuesto} · {garantia.partner_id.nombre}"
