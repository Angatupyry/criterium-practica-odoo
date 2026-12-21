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
    vence_este_mes = fields.Boolean(
        string="Vence este mes", compute="_compute_vence_este_mes", search="_search_vence_este_mes"
    )

    @api.depends("fecha_inicio", "meses_garantia")
    def _compute_vencimiento(self):
        for g in self:
            if g.fecha_inicio and g.meses_garantia:
                g.fecha_vencimiento = g.fecha_inicio + relativedelta(months=g.meses_garantia)
            else:
                g.fecha_vencimiento = False

    @api.depends("fecha_vencimiento")
    def _compute_vence_este_mes(self):
        hoy = fields.Date.today()
        inicio_mes = hoy.replace(day=1)
        fin_mes = (inicio_mes + relativedelta(months=1)) - relativedelta(days=1)
        for g in self:
            g.vence_este_mes = bool(
                g.fecha_vencimiento and inicio_mes <= g.fecha_vencimiento <= fin_mes
            )

    def _search_vence_este_mes(self, operator, value):
        hoy = fields.Date.today()
        inicio_mes = hoy.replace(day=1)
        fin_mes = (inicio_mes + relativedelta(months=1)) - relativedelta(days=1)
        if (operator == "=" and value) or (operator == "!=" and not value):
            return [("fecha_vencimiento", ">=", inicio_mes), ("fecha_vencimiento", "<=", fin_mes)]
        return [("fecha_vencimiento", "<", inicio_mes), "|", ("fecha_vencimiento", ">", fin_mes), ("fecha_vencimiento", "=", False)]
