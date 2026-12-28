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

    def test_garantia_al_terminar(self):
        cliente = self.env["res.partner"].create({"name": "Cliente de prueba"})
        orden = self.env["servicio.orden"].create(
            {
                "partner_id": cliente.id,
                "tecnico_id": self.env.user.id,
                "line_ids": [
                    (0, 0, {"descripcion": "Compresor", "tipo": "repuesto", "cantidad": 1,
                            "precio_unitario": 500, "meses_garantia": 12}),
                    (0, 0, {"descripcion": "Instalación", "tipo": "mano_obra", "cantidad": 1,
                            "precio_unitario": 100}),
                ],
            }
        )
        orden.action_terminar()
        self.assertEqual(len(orden.garantia_ids), 1)
        self.assertEqual(orden.garantia_ids.meses, 12)
