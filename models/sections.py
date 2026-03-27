from odoo import models, fields, api
from odoo.tools.populate import compute


class Department(models.Model):
    _name = 'department'
    _description = 'الأقسام'
    _order = 'name'

    # معلومات القسم الأساسية
    name = fields.Char(string="اسم القسم", required=1)
    manager_id = fields.Many2one('manager.department', string="مدير القسم ")
    employee_ids = fields.One2many('custom.employee', 'section_id', string="الموظفين")
    count_employee = fields.Integer(compute="_compute_count_employee", string="عدد الموظفين")

    @api.depends('employee_ids')
    def _compute_count_employee(self):
        for rec in self:
            rec.count_employee = len(rec.employee_ids)








