from odoo import api, fields, models


class ServiceWarranty(models.Model):
    _name = "servicio.garantia"
    _description = "Garantía de repuesto"
    _order = "fecha_vencimiento, id"

    orden_id = fields.Many2one(
        "servicio.orden", string="Orden de servicio", required=True, ondelete="restrict", index=True
    )
    linea_id = fields.Many2one(
        "servicio.orden.linea", string="Línea", required=True, ondelete="restrict"
    )
    partner_id = fields.Many2one(
        "res.partner", string="Cliente", related="orden_id.partner_id", store=True, index=True
    )
    descripcion = fields.Char(string="Repuesto", required=True)
    fecha_inicio = fields.Date(string="Fecha de inicio", required=True)
    fecha_vencimiento = fields.Date(string="Fecha de vencimiento", required=True)

    _sql_constraints = [
        ("linea_unica", "unique(linea_id)", "Cada línea de repuesto solo puede tener una garantía."),
    ]

    @api.depends("orden_id.name", "descripcion")
    def _compute_display_name(self):
        for garantia in self:
            garantia.display_name = f"{garantia.orden_id.name or ''} · {garantia.descripcion or ''}"
