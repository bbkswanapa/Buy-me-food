from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic.list import ListView
from product.models import Product
from txn.models import TXN, Status
from txn.service import khalti_payment
# Create your views here.


class ProductList(ListView):
    model = Product
    template_name = "product/index.html"
    context_object_name = "product"


# this func is always post request from product listing page
def buy_product(request,id):
    print(request.method)
    data = request.POST
    print(data)
    print(type(data.get('qty')))
    product = Product.objects.get(id=id)
    txn = TXN.objects.create(
        product_id = id,
        full_name = data.get('name','Guest User'),
        phone = data.get('phone','9800'),
        qty = int(data.get('qty',1)),
        name =product.name,
        amount = product.price * int(data.get('qty',1))
    )
    result = khalti_payment(product, txn)
    if 'error' not in result:
        txn.pidx = result['pidx']
        txn.status = Status.KHALTI_PROCESS
        txn.save()

    url = result.get('payment_url')
    if url is None:
        return HttpResponse("BadResult")

    return render(request,'product/buy.html', {'data':data, 'url':url})




# Create your views here.


def callback_view(request):
    data = request.GET
    print(data['pidx'])
    txn = TXN.objects.get(pidx=data['pidx'])
    if data['status']=="Completed":
        txn.status =Status.COMPLETED
        txn.txn_id = data['tidx']
    elif data['status']=="Pending":
        txn.status == Status.PENDING
    else:
        txn.status = Status.USER_CANCELED
    txn.save()
    return render(request,'product/report.html', {'txn':txn})
