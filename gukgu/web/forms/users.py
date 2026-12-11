import re

from flask_wtf import FlaskForm
from wtforms import (
    EmailField,
    PasswordField,
    SelectMultipleField,
    StringField,
    validators,
)

from gukgu.models.users import USER_ROLES

def validate_password_strength(form, field):
    password = field.data or ""
    if not re.search(r"[A-Z]", password):
        raise validators.ValidationError(
            "รหัสผ่านต้องมีตัวอักษรพิมพ์ใหญ่ A - Z อย่างน้อย 1 ตัว"
        )
    if not re.search(r"[0-9]", password):
        raise validators.ValidationError("รหัสผ่านต้องมีตัวเลขอย่างน้อย 1 ตัว")
    if not re.search(r"[^A-Za-z0-9]", password):
        raise validators.ValidationError(
            "รหัสผ่านต้องมีอักขระพิเศษ เช่น @ & * ! อย่างน้อย 1 ตัว"
        )

class BaseUserForm(FlaskForm):
    username = StringField(
        "ชื่อบัญชี (Username)",
        [validators.InputRequired(), validators.Length(min=3, max=64)],
    )
    first_name = StringField("ชื่อจริง", [validators.Length(max=128)])
    last_name = StringField("นามสกุล", [validators.Length(max=128)])
    email = EmailField(
        "อีเมล", [validators.Optional(), validators.Email(), validators.Length(max=128)]
    )


class CreateUserForm(BaseUserForm):
    password = PasswordField(
        "รหัสผ่าน",
        [
            validators.DataRequired(),
            validators.Length(min=8, message="รหัสผ่านต้องมีอย่างน้อย 8 ตัวอักษร"),
            validate_password_strength,
        ],
        description="รหัสผ่านต้องมีความยาวอย่างน้อย 8 ตัวอักษร",
    )
    roles = SelectMultipleField(
        "บทบาทผู้ใช้งาน",
        choices=USER_ROLES,
        validators=[validators.DataRequired()],
    )


class EditUserForm(BaseUserForm):
    roles = SelectMultipleField(
        "บทบาทผู้ใช้งาน",
        choices=USER_ROLES,
        validators=[validators.DataRequired()],
    )
    reset_password = PasswordField(
        "รีเซ็ตรหัสผ่าน",
        [
            validators.Optional(),
            validators.Length(min=8, message="รหัสผ่านต้องมีอย่างน้อย 8 ตัวอักษร"),
            validate_password_strength,
        ],
        description="ระบุรหัสผ่านใหม่หากต้องการรีเซ็ตรหัสผ่าน",
    )


class SearchUserForm(FlaskForm):
    class Meta:
        csrf = False

    search = StringField(
        "ค้นหาผู้ใช้งาน",
        [validators.Optional(), validators.Length(max=64)],
    )
