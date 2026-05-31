from django.db import models

from students.models import Student
from .managers import (
    InvoiceManager
)

class FeeStructure(models.Model):

    HOSTEL = "HOSTEL"
    MESS = "MESS"
    SECURITY = "SECURITY"
    MAINTENANCE = "MAINTENANCE"
    OTHER = "OTHER"

    FEE_TYPES = (

        (HOSTEL, "Hostel Fee"),

        (MESS, "Mess Fee"),

        (SECURITY, "Security Deposit"),

        (MAINTENANCE, "Maintenance"),

        (OTHER, "Other"),

    )

    name = models.CharField(
        max_length=100
    )

    fee_type = models.CharField(
        max_length=20,
        choices=FEE_TYPES
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    description = models.TextField(
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = [
            "name"
        ]

    def __str__(self):

        return self.name


class Invoice(models.Model):

    PENDING = "PENDING"
    PAID = "PAID"
    PARTIAL = "PARTIAL"
    OVERDUE = "OVERDUE"

    STATUS_CHOICES = (

        (PENDING, "Pending"),

        (PAID, "Paid"),

        (PARTIAL, "Partial"),

        (OVERDUE, "Overdue"),

    )

    invoice_number = models.CharField(
        max_length=50,
        unique=True
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="invoices"
    )

    fee_structure = models.ForeignKey(
        FeeStructure,
        on_delete=models.PROTECT
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    amount_paid = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    due_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=PENDING
    )

    remarks = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    @property
    def balance(self):

        return self.amount - self.amount_paid

    @property
    def is_fully_paid(self):

        return self.balance <= 0
    objects = InvoiceManager()
    def __str__(self):

        return self.invoice_number


class Payment(models.Model):

    CASH = "CASH"
    UPI = "UPI"
    CARD = "CARD"
    BANK = "BANK"
    RAZORPAY = "RAZORPAY"
    STRIPE = "STRIPE"

    PAYMENT_METHODS = (

        (CASH, "Cash"),

        (UPI, "UPI"),

        (CARD, "Card"),

        (BANK, "Bank Transfer"),

        (RAZORPAY, "Razorpay"),

        (STRIPE, "Stripe"),

    )

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name="payments"
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHODS
    )

    transaction_id = models.CharField(
        max_length=100,
        blank=True
    )

    remarks = models.TextField(
        blank=True
    )

    paid_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return (
            f"{self.invoice.invoice_number}"
        )


class Receipt(models.Model):

    receipt_number = models.CharField(
        max_length=50,
        unique=True
    )

    payment = models.OneToOneField(
        Payment,
        on_delete=models.CASCADE,
        related_name="receipt"
    )

    generated_at = models.DateTimeField(
        auto_now_add=True
    )

    pdf_file = models.FileField(
        upload_to="receipts/",
        blank=True,
        null=True
    )

    def __str__(self):

        return self.receipt_number