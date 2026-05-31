from decimal import Decimal

from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib import messages

from .models import (
    FeeStructure,
    Invoice,
    Payment,
    Receipt
)

from .forms import (
    FeeStructureForm,
    InvoiceForm,
    PaymentForm
)

from .decorators import (
    fee_management_required
)


# =====================================================
# FEE STRUCTURES
# =====================================================

@fee_management_required
def fee_structure_list(request):

    fee_structures = FeeStructure.objects.all()

    search = request.GET.get("search")

    if search:

        fee_structures = fee_structures.filter(
            name__icontains=search
        )

    context = {
        "fee_structures": fee_structures
    }

    return render(
        request,
        "fees/fee_structure_list.html",
        context
    )


@fee_management_required
def fee_structure_create(request):

    if request.method == "POST":

        form = FeeStructureForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Fee Structure created successfully."
            )

            return redirect(
                "fee_structure_list"
            )

    else:

        form = FeeStructureForm()

    return render(
        request,
        "fees/fee_structure_form.html",
        {
            "form": form
        }
    )


@fee_management_required
def fee_structure_update(request, pk):

    fee_structure = get_object_or_404(
        FeeStructure,
        pk=pk
    )

    if request.method == "POST":

        form = FeeStructureForm(
            request.POST,
            instance=fee_structure
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Fee Structure updated."
            )

            return redirect(
                "fee_structure_list"
            )

    else:

        form = FeeStructureForm(
            instance=fee_structure
        )

    return render(
        request,
        "fees/fee_structure_form.html",
        {
            "form": form,
            "object": fee_structure
        }
    )


@fee_management_required
def fee_structure_delete(request, pk):

    fee_structure = get_object_or_404(
        FeeStructure,
        pk=pk
    )

    if request.method == "POST":

        fee_structure.is_active = False

        fee_structure.save()

        messages.success(
            request,
            "Fee Structure deactivated."
        )

        return redirect(
            "fee_structure_list"
        )

    return render(
        request,
        "fees/fee_structure_delete.html",
        {
            "object": fee_structure
        }
    )


# =====================================================
# INVOICES
# =====================================================

@fee_management_required
def invoice_list(request):

    invoices = Invoice.objects.select_related(
        "student",
        "student__user",
        "fee_structure"
    )

    total_amount = sum(
        invoice.amount
        for invoice in invoices
    )

    total_paid = sum(
        invoice.amount_paid
        for invoice in invoices
    )

    total_due = sum(
        invoice.balance
        for invoice in invoices
    )

    context = {

        "invoices": invoices,

        "total_amount":
        total_amount,

        "total_paid":
        total_paid,

        "total_due":
        total_due,
    }

    return render(
        request,
        "fees/invoice_list.html",
        context
    )


@fee_management_required
def invoice_create(request):

    if request.method == "POST":

        form = InvoiceForm(
            request.POST
        )

        if form.is_valid():

            invoice = form.save(
                commit=False
            )

            invoice.invoice_number = (
                f"INV-{Invoice.objects.count()+1:05d}"
            )

            invoice.save()

            messages.success(
                request,
                "Invoice generated."
            )

            return redirect(
                "invoice_detail",
                invoice.pk
            )

    else:

        form = InvoiceForm()

    return render(
        request,
        "fees/invoice_create.html",
        {
            "form": form
        }
    )


@fee_management_required
def invoice_detail(request, pk):

    invoice = get_object_or_404(
        Invoice.objects.select_related(
            "student",
            "student__user",
            "fee_structure"
        ),
        pk=pk
    )

    return render(
        request,
        "fees/invoice_detail.html",
        {
            "invoice": invoice
        }
    )


# =====================================================
# PAYMENTS
# =====================================================

@fee_management_required
def payment_list(request):

    payments = Payment.objects.select_related(
        "invoice",
        "invoice__student",
        "invoice__student__user"
    )

    total_collection = sum(
        payment.amount
        for payment in payments
    )

    context = {

        "payments": payments,

        "total_collection":
        total_collection,
    }

    return render(
        request,
        "fees/payment_list.html",
        context
    )


@fee_management_required
def payment_create(request):

    if request.method == "POST":

        form = PaymentForm(
            request.POST
        )

        if form.is_valid():

            payment = form.save()

            invoice = payment.invoice

            invoice.amount_paid += payment.amount

            if invoice.amount_paid >= invoice.amount:

                invoice.status = Invoice.PAID

            elif invoice.amount_paid > 0:

                invoice.status = Invoice.PARTIAL

            invoice.save()

            receipt = Receipt.objects.create(

                receipt_number=
                f"REC-{Receipt.objects.count()+1:05d}",

                payment=payment

            )

            messages.success(
                request,
                "Payment recorded successfully."
            )

            return redirect(
                "receipt_detail",
                receipt.pk
            )

    else:

        form = PaymentForm()

    return render(
        request,
        "fees/payment_form.html",
        {
            "form": form
        }
    )


@fee_management_required
def payment_detail(request, pk):

    payment = get_object_or_404(
        Payment.objects.select_related(
            "invoice",
            "invoice__student",
            "invoice__student__user"
        ),
        pk=pk
    )

    return render(
        request,
        "fees/payment_detail.html",
        {
            "payment": payment
        }
    )


# =====================================================
# RECEIPTS
# =====================================================

@fee_management_required
def receipt_detail(request, pk):

    receipt = get_object_or_404(
        Receipt.objects.select_related(
            "payment",
            "payment__invoice",
            "payment__invoice__student",
            "payment__invoice__student__user"
        ),
        pk=pk
    )

    return render(
        request,
        "fees/receipt.html",
        {
            "receipt": receipt
        }
    )