import uuid

from django.conf import settings
from django.db import models


class Course(models.Model):

    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        PUBLISHED = "published", "Published"

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="courses"
    )

    # Step 1 - Basic Info
    title = models.CharField(max_length=255)

    description = models.TextField(
        blank=True
    )

    thumbnail = models.ImageField(
        upload_to="course_thumbnails/",
        null=True,
        blank=True
    )

    # Step 2 - Settings
    is_public = models.BooleanField(default=False)

    enrollment_limit = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    # Step 3 - Objectives
    learning_objectives = models.JSONField(
        default=list,
        blank=True
    )

    # Wizard tracking
    wizard_step = models.PositiveSmallIntegerField(
        default=1
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title

