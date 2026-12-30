from odoo.tests.common import TransactionCase


class TestServiceOrder(TransactionCase):
    def test_total_con_descuento(self):
        cliente = self.env["res.partner"].create({"name": "Cliente de prueba"})
        orden = self.env["servicio.orden"].create(
            {
                "partner_id": cliente.id,
                "line_ids": [
                    (0, 0, {"descripcion": "Diagnóstico", "cantidad": 1, "precio_unitario": 100}),
                    (0, 0, {"descripcion": "Filtro", "tipo": "repuesto", "cantidad": 2,
                            "precio_unitario": 50, "descuento": 10}),
                ],
            }
        )
        self.assertAlmostEqual(orden.amount_total, 190.0)

    def test_total_se_actualiza_al_editar_linea(self):
        cliente = self.env["res.partner"].create({"name": "Cliente de prueba"})
        orden = self.env["servicio.orden"].create(
            {
                "partner_id": cliente.id,
                "line_ids": [(0, 0, {"descripcion": "Diagnóstico", "cantidad": 1, "precio_unitario": 100})],
            }
        )
        orden.line_ids.cantidad = 3
        self.assertAlmostEqual(orden.amount_total, 300.0)

    def test_cancelar_cliente_sin_email(self):
        cliente = self.env["res.partner"].create({"name": "Ferretería Sosa"})
        orden = self.env["servicio.orden"].create({"partner_id": cliente.id})
        orden.action_cancelar()
        self.assertEqual(orden.state, "cancelada")
