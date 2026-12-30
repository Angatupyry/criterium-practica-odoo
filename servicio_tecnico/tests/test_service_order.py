from dateutil.relativedelta import relativedelta

from odoo.exceptions import AccessError, ValidationError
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

    def test_terminar_orden_crea_garantia_de_repuestos(self):
        cliente = self.env["res.partner"].create({"name": "Cliente de prueba"})
        orden = self.env["servicio.orden"].create(
            {
                "partner_id": cliente.id,
                "line_ids": [
                    (0, 0, {"descripcion": "Diagnóstico", "precio_unitario": 100}),
                    (0, 0, {"descripcion": "Filtro", "tipo": "repuesto", "meses_garantia": 3}),
                    (0, 0, {"descripcion": "Tornillo", "tipo": "repuesto"}),
                ],
            }
        )
        orden.action_iniciar()
        self.assertFalse(self.env["servicio.garantia"].search([("orden_id", "=", orden.id)]))
        orden.action_terminar()
        garantia = self.env["servicio.garantia"].search([("orden_id", "=", orden.id)])
        self.assertEqual(len(garantia), 1)
        self.assertEqual(garantia.descripcion, "Filtro")
        self.assertEqual(
            garantia.fecha_vencimiento, garantia.fecha_inicio + relativedelta(months=3)
        )

    def _orden_con_repuestos(self, repuestos):
        cliente = self.env["res.partner"].create({"name": "Cliente de prueba"})
        return self.env["servicio.orden"].create(
            {
                "partner_id": cliente.id,
                "line_ids": [
                    (0, 0, {"descripcion": nombre, "tipo": "repuesto", "meses_garantia": meses})
                    for nombre, meses in repuestos
                ],
            }
        )

    def test_vencimiento_con_fecha_fija(self):
        orden = self._orden_con_repuestos([("Compresor", 12)])
        garantia = self.env["servicio.garantia"].create(
            {"orden_id": orden.id, "descripcion": "Compresor", "meses": 12,
             "fecha_inicio": "2026-01-15"}
        )
        self.assertEqual(str(garantia.fecha_vencimiento), "2027-01-15")

    def test_repuestos_con_vencimientos_distintos(self):
        orden = self._orden_con_repuestos([("Filtro", 3), ("Placa electrónica", 6)])
        orden.action_terminar()
        filtro, placa = orden.garantia_ids.sorted("meses")
        self.assertEqual(filtro.fecha_vencimiento, filtro.fecha_inicio + relativedelta(months=3))
        self.assertEqual(placa.fecha_vencimiento, placa.fecha_inicio + relativedelta(months=6))
        self.assertNotEqual(filtro.fecha_vencimiento, placa.fecha_vencimiento)

    def test_terminar_dos_veces_no_duplica_garantias(self):
        orden = self._orden_con_repuestos([("Filtro", 3)])
        orden.action_terminar()
        orden.action_terminar()
        self.assertEqual(len(orden.garantia_ids), 1)

    def test_meses_debe_ser_positivo(self):
        orden = self._orden_con_repuestos([("Filtro", 3)])
        with self.assertRaises(ValidationError):
            self.env["servicio.garantia"].create(
                {"orden_id": orden.id, "descripcion": "Filtro", "meses": 0,
                 "fecha_inicio": "2026-01-15"}
            )

    def test_tecnico_ve_pero_no_borra_garantias(self):
        orden = self._orden_con_repuestos([("Filtro", 3)])
        orden.action_terminar()
        tecnico = self.env["res.users"].create(
            {"name": "Técnico", "login": "tecnico_test",
             "groups_id": [(6, 0, [self.env.ref("base.group_user").id])]}
        )
        garantia = orden.garantia_ids.with_user(tecnico)
        self.assertEqual(garantia.descripcion, "Filtro")
        with self.assertRaises(AccessError):
            garantia.unlink()
        self.assertTrue(orden.garantia_ids.exists())

    def test_cancelar_orden_de_cliente_sin_email(self):
        cliente = self.env["res.partner"].create({"name": "Cliente sin email"})
        orden = self.env["servicio.orden"].create({"partner_id": cliente.id})
        orden.action_cancelar()
        self.assertEqual(orden.state, "cancelada")
        self.assertIn("Orden cancelada", orden.message_ids[0].body)
