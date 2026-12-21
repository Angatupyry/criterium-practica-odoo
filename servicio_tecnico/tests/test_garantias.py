from datetime import date

from dateutil.relativedelta import relativedelta

from odoo.exceptions import AccessError, UserError
from odoo.tests.common import TransactionCase


def _orden(env, partner, lineas):
    return env["servicio.orden"].create({"partner_id": partner.id, "line_ids": lineas})


def _linea_repuesto(descripcion, meses=0):
    return (0, 0, {"tipo": "repuesto", "descripcion": descripcion, "cantidad": 1,
                   "precio_unitario": 100, "meses_garantia": meses})


def _linea_mano_obra(descripcion, meses=0):
    return (0, 0, {"tipo": "mano_obra", "descripcion": descripcion, "cantidad": 1,
                   "precio_unitario": 100, "meses_garantia": meses})


class TestGarantias(TransactionCase):

    def setUp(self):
        super().setUp()
        self.cliente = self.env["res.partner"].create({"name": "Cliente Test"})
        self.admin = self.env.ref("base.user_admin")

        # Usuario interno sin grupos de administración (simula técnico)
        self.tecnico = self.env["res.users"].create({
            "name": "Tecnico Test",
            "login": "tecnico_test_garantias@test.com",
            "groups_id": [(6, 0, [self.env.ref("base.group_user").id])],
        })

    # CA-1: orden terminada con repuesto 6m → garantía con fechas correctas
    def test_ca1_garantia_creada_al_terminar(self):
        orden = _orden(self.env, self.cliente, [_linea_repuesto("Compresor", meses=6)])
        orden.action_iniciar()
        orden.action_terminar()

        self.assertEqual(len(orden.garantia_ids), 1)
        g = orden.garantia_ids
        hoy = date.today()
        self.assertEqual(g.fecha_inicio, hoy)
        self.assertEqual(g.fecha_vencimiento, hoy + relativedelta(months=6))

    # CA-2: línea mano_obra con meses → no genera garantía
    def test_ca2_mano_obra_no_genera_garantia(self):
        orden = _orden(self.env, self.cliente, [_linea_mano_obra("Instalación", meses=3)])
        orden.action_iniciar()
        orden.action_terminar()
        self.assertEqual(len(orden.garantia_ids), 0)

    # CA-3: repuesto con meses=0 → no genera garantía
    def test_ca3_meses_cero_no_genera_garantia(self):
        orden = _orden(self.env, self.cliente, [_linea_repuesto("Filtro", meses=0)])
        orden.action_iniciar()
        orden.action_terminar()
        self.assertEqual(len(orden.garantia_ids), 0)

    # CA-4: orden cancelada → no genera garantías
    def test_ca4_cancelar_no_genera_garantia(self):
        orden = _orden(self.env, self.cliente, [_linea_repuesto("Compresor", meses=12)])
        orden.action_iniciar()
        orden.action_cancelar()
        self.assertEqual(len(orden.garantia_ids), 0)

    # CA-5: dos repuestos con garantía → exactamente 2 registros
    def test_ca5_dos_lineas_dos_garantias(self):
        orden = _orden(self.env, self.cliente, [
            _linea_repuesto("Compresor", meses=12),
            _linea_repuesto("Filtro", meses=3),
        ])
        orden.action_iniciar()
        orden.action_terminar()
        self.assertEqual(len(orden.garantia_ids), 2)

    # CA-6: técnico no puede borrar garantía
    def test_ca6_tecnico_no_puede_borrar_garantia(self):
        orden = _orden(self.env, self.cliente, [_linea_repuesto("Compresor", meses=6)])
        orden.action_iniciar()
        orden.action_terminar()
        garantia = orden.garantia_ids
        with self.assertRaises(AccessError):
            garantia.with_user(self.tecnico).unlink()

    # CA-7: admin puede borrar garantía
    def test_ca7_admin_puede_borrar_garantia(self):
        orden = _orden(self.env, self.cliente, [_linea_repuesto("Compresor", meses=6)])
        orden.action_iniciar()
        orden.action_terminar()
        garantia = orden.garantia_ids
        # Must not raise
        garantia.with_user(self.admin).unlink()
        self.assertEqual(len(orden.garantia_ids), 0)

    # CA-8: no se puede borrar orden con garantías
    def test_ca8_no_borrar_orden_con_garantias(self):
        orden = _orden(self.env, self.cliente, [_linea_repuesto("Compresor", meses=6)])
        orden.action_iniciar()
        orden.action_terminar()
        with self.assertRaises(UserError):
            orden.unlink()

    # CA-9: filtro vencen este mes
    def test_ca9_filtro_vence_este_mes(self):
        hoy = date.today()
        inicio_mes = hoy.replace(day=1)
        fin_mes = (inicio_mes + relativedelta(months=1)) - relativedelta(days=1)
        mes_siguiente = inicio_mes + relativedelta(months=2)

        # Creamos garantías con meses=1 y meses=2 respectivamente.
        # Como ambas órdenes se terminan hoy, fecha_vencimiento queda como:
        #   g_dentro: hoy + 1 mes  (que puede o no caer en este mes dependiendo del día)
        # Para garantizar el test, forzamos las fechas vía write() en el modelo,
        # que actualiza el campo stored sin re-disparar _compute porque lo escribimos directamente.
        orden1 = _orden(self.env, self.cliente, [_linea_repuesto("Dentro", meses=1)])
        orden1.action_iniciar()
        orden1.action_terminar()
        g_dentro = orden1.garantia_ids
        # flush para que el ORM escriba los valores pendientes antes de nuestra sobreescritura
        self.env.flush_all()
        self.env.cr.execute(
            "UPDATE servicio_garantia SET fecha_vencimiento = %s WHERE id = %s",
            (fin_mes, g_dentro.id),
        )

        orden2 = _orden(self.env, self.cliente, [_linea_repuesto("Fuera", meses=2)])
        orden2.action_iniciar()
        orden2.action_terminar()
        g_fuera = orden2.garantia_ids
        self.env.flush_all()
        self.env.cr.execute(
            "UPDATE servicio_garantia SET fecha_vencimiento = %s WHERE id = %s",
            (mes_siguiente, g_fuera.id),
        )

        # _search_vence_este_mes consulta fecha_vencimiento directamente en la DB
        este_mes = self.env["servicio.garantia"].search([("vence_este_mes", "=", True)])
        self.assertIn(g_dentro.id, este_mes.ids)
        self.assertNotIn(g_fuera.id, este_mes.ids)

    # CA-10: garantia_ids accesible desde la orden
    def test_ca10_garantia_ids_accesible_desde_orden(self):
        orden = _orden(self.env, self.cliente, [_linea_repuesto("Compresor", meses=6)])
        orden.action_iniciar()
        orden.action_terminar()
        self.assertEqual(len(orden.garantia_ids), 1)
        self.assertEqual(orden.garantia_ids.orden_id, orden)
