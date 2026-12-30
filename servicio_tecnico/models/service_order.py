from odoo import api, fields, models


class ServiceOrder(models.Model):
    _name = "servicio.orden"
    _description = "Orden de servicio técnico"
    _inherit = ["mail.thread"]
    _order = "fecha desc, id desc"

    name = fields.Char(
        string="Número", required=True, copy=False, readonly=True, default="Nuevo"
    )
    partner_id = fields.Many2one("res.partner", string="Cliente", required=True, tracking=True)
    fecha = fields.Date(string="Fecha", default=fields.Date.context_today, required=True)
    tecnico_id = fields.Many2one("res.users", string="Técnico asignado", tracking=True)
    descripcion = fields.Text(string="Problema reportado")
    state = fields.Selection(
        [
            ("borrador", "Borrador"),
            ("en_curso", "En curso"),
            ("terminada", "Terminada"),
            ("cancelada", "Cancelada"),
        ],
        string="Estado",
        default="borrador",
        tracking=True,
    )
    line_ids = fields.One2many("servicio.orden.linea", "orden_id", string="Trabajos y repuestos")
    currency_id = fields.Many2one(
        "res.currency", default=lambda self: self.env.company.currency_id
    )
    amount_total = fields.Monetary(
        string="Total", compute="_compute_amount_total", store=True, currency_field="currency_id"
    )

    @api.depends("line_ids")
    def _compute_amount_total(self):
        for orden in self:
            orden.amount_total = sum(orden.line_ids.mapped("subtotal"))

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", "Nuevo") == "Nuevo":
                vals["name"] = self.env["ir.sequence"].next_by_code("servicio.orden") or "Nuevo"
        return super().create(vals_list)

    def action_iniciar(self):
        self.write({"state": "en_curso"})

    def action_terminar(self):
        self.write({"state": "terminada"})

    def action_cancelar(self):
        self.write({"state": "cancelada"})
        for orden in self:
            orden.message_post(
                body="Orden cancelada. Se avisó al cliente a %s." % orden.partner_id.email.lower()
            )
