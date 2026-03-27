from odoo import models ,fields

class CustomEmployee(models.Model):
    _name = 'custom.employee'
    _description = 'الموظف'

    name = fields.Char(string="اسم الموظف", required=True)
    employee_code = fields.Char(string="كود الموظف")
    birthday = fields.Date(string="تاريخ الميلاد")
    gender = fields.Selection([
        ('male', 'ذكر'),
        ('female', 'أنثى')
    ], string="الجنس", default='male')
    active = fields.Boolean(string="نشط", default=True)
    notes = fields.Text(string="ملاحظات")
    salary = fields.Float(string="المرتب")
    state = fields.Selection([
        ('draft', 'لن يبدء العمل'),
        ('confirmed', 'يعمل الآن'),
        ('done', 'انتهى من العمل')
    ], default='draft', string="الحالة")

    section_id=fields.Many2one('department',string= "القسم",readonly=1)

    department_id = fields.Many2one('manager.department', string="القسم")
    salary_ids = fields.One2many('employee.salary', 'employee_id', string="المرتبات")

