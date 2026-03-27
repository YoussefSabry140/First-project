from odoo import models, fields

class EmployeeSalary(models.Model):
    _name = 'employee.salary'
    _description = 'المرتبات'

    employee_id = fields.Many2one('custom.employee', string="الموظف", required=1)
    salary = fields.Float(string="المرتب الشهري", required=1)
    start_date = fields.Date(string="تاريخ البداية", required=1)
    end_date = fields.Date(string="تاريخ الانتهاء")
    state = fields.Selection([
        ('draft', 'مسودة'),
        ('confirmed', 'مؤكد'),
        ('done', 'منتهي')
    ], default='draft', string="الحالة")
    notes = fields.Text(string="ملاحظات")