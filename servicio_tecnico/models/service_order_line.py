from odoo import api, fields, models


class ServiceOrderLine(models.Model):
    _name = "servicio.orden.linea"
    _description = "Línea de orden de servicio"

    orden_id = fields.Many2one("servicio.orden", required=True, ondelete="cascade")
    tipo = fields.Selection(
        [("mano_obra", "Mano de obra"), ("repuesto", "Repuesto")],
        string="Tipo",
        default="mano_obra",
        required=True,
    )
    descripcion = fields.Char(string="Descripción", required=True)
    cantidad = fields.Float(string="Cantidad", default=1.0)
    precio_unitario = fields.Monetary(string="Precio unitario", currency_field="currency_id")
    descuento = fields.Float(string="Descuento (%)")
    meses_garantia = fields.Integer(string="Garantía (meses)")
    currency_id = fields.Many2one(related="orden_id.currency_id")
    subtotal = fields.Monetary(
        string="Subtotal", compute="_compute_subtotal", store=True, currency_field="currency_id"
    )

    @api.depends("cantidad", "precio_unitario", "descuento")
    def _compute_subtotal(self):
        for linea in self:
            linea.subtotal = round(linea.cantidad * linea.precio_unitario * (1 - linea.descuento / 100), 2)
