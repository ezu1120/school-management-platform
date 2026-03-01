# This content should be added to Student/models.py

from django.db import models
from django.conf import settings
from Teacher.models import Subject
from Management.models import Exam


class Result(models.Model):
    """Model to store student exam results"""
    student = models.ForeignKey('Student', on_delete=models.CASCADE, related_name='results')
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    marks_obtained = models.DecimalField(max_digits=6, decimal_places=2)
    total_marks = models.DecimalField(max_digits=6, decimal_places=2)
    grade = models.CharField(max_length=5, blank=True)
    remarks = models.TextField(blank=True)
    entered_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['student', 'exam', 'subject']  # One result per student per exam per subject

    def __str__(self):
        return f"{self.student} - {self.exam.name} - {self.subject.name}: {self.marks_obtained}/{self.total_marks}"

    @property
    def percentage(self):
        """Calculate percentage"""
        if self.total_marks > 0:
            return (self.marks_obtained / self.total_marks) * 100
        return 0
