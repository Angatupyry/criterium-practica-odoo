from datetime import date

from dateutil.relativedelta import relativedelta
from lxml import etree
from psycopg2 import IntegrityError

from odoo import fields
from odoo.exceptions import AccessError
from odoo.tests.common import TransactionCase
from odoo.tools import mute_logger
from odoo.tools.safe_eval import safe_eval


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

    def _crear_orden(self, lineas):
        cliente = self.env["res.partner"].create({"name": "Cliente de prueba"})
        return self.env["servicio.orden"].create(
            {"partner_id": cliente.id, "line_ids": [(0, 0, linea) for linea in lineas]}
        )

    def _crear_usuario(self, login, grupos):
        return self.env["res.users"].create(
            {
                "name": login,
                "login": login,
                "groups_id": [(6, 0, [self.env.ref(g).id for g in grupos])],
            }
        )

    # Criterio 1: la garantía vence N meses después del día en que se terminó la orden
    def test_garantia_vence_meses_despues_de_terminar(self):
        orden = self._crear_orden(
            [{"descripcion": "Compresor", "tipo": "repuesto", "cantidad": 1,
              "precio_unitario": 500, "meses_garantia": 12}]
        )
        orden.action_terminar()
        hoy = fields.Date.context_today(orden)
        self.assertEqual(orden.garantia_ids.fecha_inicio, hoy)
        self.assertEqual(orden.garantia_ids.fecha_vencimiento, hoy + relativedelta(months=12))

    # Criterio 2: mano de obra no genera garantía, aunque tenga meses
    def test_mano_obra_con_meses_no_genera_garantia(self):
        orden = self._crear_orden(
            [{"descripcion": "Instalación", "tipo": "mano_obra", "cantidad": 1,
              "precio_unitario": 100, "meses_garantia": 6}]
        )
        orden.action_terminar()
        self.assertFalse(orden.garantia_ids)

    # Criterio 3: repuesto sin meses (0) no genera garantía
    def test_repuesto_sin_meses_no_genera_garantia(self):
        orden = self._crear_orden(
            [{"descripcion": "Filtro", "tipo": "repuesto", "cantidad": 1,
              "precio_unitario": 50, "meses_garantia": 0}]
        )
        orden.action_terminar()
        self.assertFalse(orden.garantia_ids)

    # Criterio 4: orden cancelada no genera garantías
    def test_orden_cancelada_no_genera_garantia(self):
        orden = self._crear_orden(
            [{"descripcion": "Compresor", "tipo": "repuesto", "cantidad": 1,
              "precio_unitario": 500, "meses_garantia": 12}]
        )
        orden.action_cancelar()
        self.assertFalse(orden.garantia_ids)

    # Criterio 5: dos repuestos con meses generan dos garantías, una por línea
    def test_dos_repuestos_generan_dos_garantias(self):
        orden = self._crear_orden(
            [
                {"descripcion": "Compresor", "tipo": "repuesto", "cantidad": 1,
                 "precio_unitario": 500, "meses_garantia": 12},
                {"descripcion": "Termostato", "tipo": "repuesto", "cantidad": 1,
                 "precio_unitario": 80, "meses_garantia": 6},
            ]
        )
        orden.action_terminar()
        self.assertEqual(len(orden.garantia_ids), 2)
        self.assertEqual(orden.garantia_ids.mapped("linea_id"), orden.line_ids)

    def _orden_con_garantia(self):
        orden = self._crear_orden(
            [{"descripcion": "Compresor", "tipo": "repuesto", "cantidad": 1,
              "precio_unitario": 500, "meses_garantia": 12}]
        )
        orden.action_terminar()
        return orden

    # Criterio 6: el técnico no puede borrar garantías; el administrador sí
    def test_tecnico_no_puede_borrar_garantia(self):
        garantia = self._orden_con_garantia().garantia_ids
        tecnico = self._crear_usuario("tecnico_test", ["base.group_user"])
        with self.assertRaises(AccessError):
            garantia.with_user(tecnico).unlink()
        self.assertTrue(garantia.exists())

    def test_administrador_puede_borrar_garantia(self):
        garantia = self._orden_con_garantia().garantia_ids
        admin = self._crear_usuario("admin_test", ["base.group_system"])
        garantia.with_user(admin).unlink()
        self.assertFalse(garantia.exists())

    # Criterio 7: no se puede borrar una orden que tiene garantías
    def test_no_se_puede_borrar_orden_con_garantias(self):
        orden = self._orden_con_garantia()
        with self.assertRaises(IntegrityError), mute_logger("odoo.sql_db"):
            orden.unlink()

    # Criterio 8: el filtro "Vencen este mes" muestra solo las del mes en curso
    def test_filtro_vencen_este_mes(self):
        hoy = fields.Date.context_today(self.env["servicio.garantia"])
        primero = hoy.replace(day=1)
        orden = self._crear_orden([{"descripcion": "Compresor"}])

        def garantia(nombre, inicio, meses):
            return self.env["servicio.garantia"].create(
                {"orden_id": orden.id, "repuesto": nombre, "meses": meses, "fecha_inicio": inicio}
            )

        este_mes = garantia("Este mes", primero - relativedelta(months=3), 3)
        mes_pasado = garantia("Mes pasado", primero - relativedelta(months=2), 1)
        mes_proximo = garantia("Mes próximo", primero, 1)

        vista = self.env.ref("servicio_tecnico.view_servicio_garantia_search")
        filtro = etree.fromstring(vista.arch).xpath("//filter[@name='vencen_este_mes']")[0]
        dominio = safe_eval(
            filtro.get("domain"),
            {"context_today": lambda: date.today(), "relativedelta": relativedelta},
        )
        resultado = self.env["servicio.garantia"].search(dominio)
        self.assertIn(este_mes, resultado)
        self.assertNotIn(mes_pasado, resultado)
        self.assertNotIn(mes_proximo, resultado)
