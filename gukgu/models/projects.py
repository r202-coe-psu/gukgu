import datetime

import mongoengine as me

PROJECT_STATUS_CHOICES = [
    ("active", "ใช้งาน"),
    ("inactive", "ปิดการใช้งาน"),
]

PROJECT_STAGE_CHOICES = [
    ("open", "เปิดรับ"),
    ("in_progress", "กำลังทำ"),
    ("done", "เสร็จ"),
    ("wait", "รอตรวจสอบ"),
]

PROJECT_SOURCE_CHOICES = [
    ("department", "ภาควิชา"),
    ("external", "ภายนอก"),
    ("grant", "ทุนวิจัย"),
]

PROJECT_project_type_CHOICES = [
    ("AI/LLM", "Ai/LLM"),
    ("Cybersecurity", "Cybersecurity"),
    ("IOT", "IOT"),
    ("DevOps", "DevOps"),
]


class Project(me.Document):
    meta = {
        "collection": "projects",
        "indexes": ["name", "status", "stage", "source", "project_type"],
    }

    name = me.StringField(required=True, max_length=255)
    advisor = me.StringField(default="", max_length=255)
    description = me.StringField(default="")

    source = me.StringField(
        required=True,
        default="department",
        choices=[source[0] for source in PROJECT_SOURCE_CHOICES],
    )
    stage = me.StringField(
        required=True,
        default="open",
        choices=[stage[0] for stage in PROJECT_STAGE_CHOICES],
    )
    project_type = me.StringField(
        required=True,
        default="AI/LLM",
        choices=[stage[0] for stage in PROJECT_project_type_CHOICES],
    )
    progress = me.IntField(required=True, default=0, min_value=0, max_value=100)
    deadline = me.DateField()
    members = me.ListField(me.StringField(max_length=255))
    # User accounts that may manage this project's tasks; `members` above stays
    # as free-text display names
    member_users = me.ListField(me.ReferenceField("User", dbref=True))

    status = me.StringField(
        required=True,
        default="active",
        choices=[status[0] for status in PROJECT_STATUS_CHOICES],
    )

    created_date = me.DateTimeField(required=True, default=datetime.datetime.now)
    creator = me.ReferenceField("User", dbref=True)
    updated_date = me.DateTimeField(required=True, default=datetime.datetime.now)
    updater = me.ReferenceField("User", dbref=True)

    def has_member(self, user):
        """True if `user` is one of the project's member accounts."""
        # Compare ids so a reference to a since-removed user cannot break the check
        user_id = getattr(user, "id", None)
        if user_id is None:
            return False
        return any(
            getattr(member, "id", None) == user_id for member in self.member_users
        )

    def display_status(self):
        return dict(PROJECT_STATUS_CHOICES).get(self.status, self.status)

    def display_stage(self):
        return dict(PROJECT_STAGE_CHOICES).get(self.stage, self.stage)

    def display_source(self):
        return dict(PROJECT_SOURCE_CHOICES).get(self.source, self.source)

    def display_project_type(self):
        return dict(PROJECT_project_type_CHOICES).get(self.project_type, self.project_type)

    def days_until_deadline(self):
        """จำนวนวันที่เหลือก่อนถึง deadline (ติดลบ = เลยกำหนดแล้ว, None = ไม่ได้ตั้ง)"""
        if not self.deadline:
            return None
        return (self.deadline - datetime.date.today()).days

    def is_due_soon(self, days=7):
        """True ถ้ายังไม่เสร็จ และเหลือเวลาไม่เกิน `days` วัน (รวมถึงเลยกำหนดแล้ว)"""
        days_left = self.days_until_deadline()
        return self.stage != "done" and days_left is not None and days_left <= days