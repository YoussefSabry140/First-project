from odoo import models, fields, api

class ManagerDepartment(models.Model):
    _name = 'manager.department'
    _description = 'قسم المديرين'

    name = fields.Char(string="الاسم", required=1)
    code = fields.Char(string="كود القسم")


    section=fields.Char(related="sections_ids.name")
    sections_ids=fields.One2many('department','manager_id', string="موظفين القسم")
    location = fields.Char(string="الموقع")
    email = fields.Char(string="البريد الإلكتروني")
    phone = fields.Char(string="رقم الهاتف")

    employee_ids = fields.One2many('custom.employee', 'department_id', string="الموظفين")

    state = fields.Selection([
        ('active', 'نشط'),
        ('inactive', 'غير نشط')
    ], default='active', string="الحالة")

    notes = fields.Text(string="ملاحظات")


