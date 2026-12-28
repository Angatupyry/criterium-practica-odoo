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

    @api.depends("line_ids.subtotal")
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

    garantia_ids = fields.One2many("servicio.garantia", "orden_id", string="Garantías")

    def action_terminar(self):
        self.write({"state": "terminada"})
        hoy = fields.Date.context_today(self)
        for orden in self:
            for linea in orden.line_ids:
                if linea.tipo == "repuesto" and linea.meses_garantia > 0:
                    self.env["servicio.garantia"].create(
                        {
                            "orden_id": orden.id,
                            "linea_id": linea.id,
                            "repuesto": linea.descripcion,
                            "meses": linea.meses_garantia,
                            "fecha_inicio": hoy,
                        }
                    )
        self._avisar_tecnico()

    def _avisar_tecnico(self):
        for orden in self:
            nombre = orden.tecnico_id.name.split()[0]
            garantias = ", ".join(
                "%s (%s meses)" % (g.repuesto, g.meses) for g in orden.garantia_ids
            ) or "sin garantías"
            orden.message_post(
                body="Hola %s: la orden %s de %s quedó terminada. Total: %s. Garantías: %s."
                % (nombre, orden.name, orden.partner_id.name, orden.amount_total, garantias),
                partner_ids=[orden.tecnico_id.partner_id.id],
            )

    def action_cancelar(self):
        self.write({"state": "cancelada"})
