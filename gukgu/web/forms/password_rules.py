import re

from wtforms import validators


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