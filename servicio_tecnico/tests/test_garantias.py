from dateutil.relativedelta import relativedelta

from odoo import fields
from odoo.tests.common import TransactionCase


class TestGarantias(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.cliente = cls.env["res.partner"].create({"name": "Panadería Sol"})
        cls.tecnico = cls.env["res.users"].create({
            "name": "Técnico de prueba",
            "login": "tecnico_test",
            "groups_id": [(6, 0, [cls.env.ref("base.group_user").id])],
        })

    def _orden(self, lineas):
        return self.env["servicio.orden"].create({
            "partner_id": self.cliente.id,
            "line_ids": [(0, 0, l) for l in lineas],
        })

    def test_1_vence_segun_meses(self):
        orden = self._orden([{"descripcion": "Compresor", "tipo": "repuesto", "meses_garantia": 12}])
        orden.action_terminar()
        hoy = fields.Date.context_today(orden)
        self.assertEqual(len(orden.garantia_ids), 1)
        self.assertEqual(orden.garantia_ids.fecha_inicio, hoy)
        self.assertEqual(orden.garantia_ids.fecha_vencimiento, hoy + relativedelta(months=12))

    def test_2_mano_de_obra_sin_garantia(self):
        orden = self._orden([{"descripcion": "Instalación", "tipo": "mano_obra", "meses_garantia": 3}])
        orden.action_terminar()
        self.assertFalse(orden.garantia_ids)

    def test_3_repuesto_sin_meses(self):
        orden = self._orden([{"descripcion": "Filtro", "tipo": "repuesto", "meses_garantia": 0}])
        orden.action_terminar()
        self.assertFalse(orden.garantia_ids)
