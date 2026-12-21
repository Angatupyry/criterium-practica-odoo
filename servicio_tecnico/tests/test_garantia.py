from dateutil.relativedelta import relativedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests.common import TransactionCase


class TestGarantia(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.cliente = cls.env["res.partner"].create({"name": "Frigorífico Norte"})
        cls.user_tecnico = cls.env["res.users"].create(
            {
                "name": "Técnico",
                "login": "tecnico_test",
                "groups_id": [(6, 0, [cls.env.ref("servicio_tecnico.group_servicio_tecnico").id])],
            }
        )
        cls.user_admin = cls.env["res.users"].create(
            {
                "name": "Admin servicio",
                "login": "admin_servicio_test",
                "groups_id": [(6, 0, [cls.env.ref("servicio_tecnico.group_servicio_admin").id])],
            }
        )

    def _orden(self, lineas):
        vals = [
            (0, 0, {"descripcion": d, "tipo": t, "cantidad": 1, "precio_unitario": 10, "meses_garantia": m})
            for d, t, m in lineas
        ]
        return self.env["servicio.orden"].create({"partner_id": self.cliente.id, "line_ids": vals})

    def _terminada(self, lineas):
        orden = self._orden(lineas)
        orden.action_iniciar()
        orden.action_terminar()
        return orden

    # Criterio 1
    def test_repuesto_genera_garantia_con_fechas(self):
        orden = self._terminada([("Compresor", "repuesto", 6)])
        hoy = fields.Date.context_today(orden)
        self.assertEqual(len(orden.garantia_ids), 1)
        self.assertEqual(orden.garantia_ids.fecha_inicio, hoy)
        self.assertEqual(orden.garantia_ids.fecha_vencimiento, hoy + relativedelta(months=6))
        self.assertEqual(orden.garantia_ids.partner_id, self.cliente)
        self.assertEqual(orden.garantia_ids.descripcion, "Compresor")

    # Criterio 2
    def test_mano_obra_no_genera_garantia(self):
        orden = self._terminada([("Instalación", "mano_obra", 3)])
        self.assertFalse(orden.garantia_ids)

    # Criterio 3
    def test_sin_meses_no_genera_garantia(self):
        orden = self._terminada([("Filtro", "repuesto", 0)])
        self.assertFalse(orden.garantia_ids)

    # Criterio 4
    def test_orden_cancelada_no_genera_garantia(self):
        orden = self._orden([("Compresor", "repuesto", 6)])
        orden.action_cancelar()
        self.assertFalse(orden.garantia_ids)
        orden.action_terminar()  # guarda: una cancelada no se termina
        self.assertEqual(orden.state, "cancelada")
        self.assertFalse(orden.garantia_ids)

    # Criterio 5
    def test_dos_repuestos_dos_garantias(self):
        orden = self._terminada(
            [("Compresor", "repuesto", 12), ("Filtro", "repuesto", 3), ("Instalación", "mano_obra", 0)]
        )
        self.assertEqual(len(orden.garantia_ids), 2)
        orden._generar_garantias()  # idempotente
        self.assertEqual(len(orden.garantia_ids), 2)

    # Criterio 6
    def test_tecnico_no_puede_borrar_garantia(self):
        orden = self._terminada([("Compresor", "repuesto", 6)])
        with self.assertRaises(AccessError):
            orden.garantia_ids.with_user(self.user_tecnico).unlink()

    # Criterio 7
    def test_admin_puede_borrar_garantia(self):
        orden = self._terminada([("Compresor", "repuesto", 6)])
        orden.garantia_ids.with_user(self.user_admin).unlink()
        self.assertFalse(orden.garantia_ids)

    # Criterio 8
    def test_no_se_borra_orden_con_garantias(self):
        orden = self._terminada([("Compresor", "repuesto", 6)])
        with self.assertRaises(UserError):
            orden.with_user(self.user_admin).unlink()

    def test_tecnico_no_puede_borrar_orden(self):
        orden = self._orden([("Compresor", "repuesto", 6)])
        with self.assertRaises(AccessError):
            orden.with_user(self.user_tecnico).unlink()

    def test_no_se_borra_linea_con_garantia(self):
        orden = self._terminada([("Compresor", "repuesto", 6)])
        with self.assertRaises(UserError):
            orden.line_ids.unlink()

    # Criterio 9
    def test_filtro_vencen_este_mes(self):
        orden = self._terminada([("Compresor", "repuesto", 6)])
        hoy = fields.Date.context_today(orden)
        inicio_mes = hoy.replace(day=1)
        fin_mes = inicio_mes + relativedelta(months=1)
        este_mes = orden.garantia_ids
        este_mes.fecha_vencimiento = hoy
        otra = este_mes.copy({"linea_id": self._orden([("X", "repuesto", 1)]).line_ids.id,
                              "orden_id": orden.id})
        otra.fecha_vencimiento = fin_mes
        encontrados = self.env["servicio.garantia"].search(
            [("fecha_vencimiento", ">=", inicio_mes), ("fecha_vencimiento", "<", fin_mes)]
        )
        self.assertIn(este_mes, encontrados)
        self.assertNotIn(otra, encontrados)
        # el filtro de la vista existe y usa el mismo criterio
        vista = self.env["servicio.garantia"].get_view(view_type="search")["arch"]
        self.assertIn("vencen_mes", vista)

    # Criterio 10
    def test_formulario_orden_muestra_garantias(self):
        vista = self.env["servicio.orden"].get_view(view_type="form")["arch"]
        self.assertIn('name="garantia_ids"', vista)

    def test_meses_negativos_rechazados(self):
        with self.assertRaises(Exception):
            self._orden([("Filtro", "repuesto", -1)])
