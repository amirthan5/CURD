from django.shortcuts import render
def churn_rate(request):
    if request.method == "POST":
        cstart = int(request.POST.get("cstart") or 0)
        clost = int(request.POST.get("clost") or 0)

        if cstart:
            churn = (clost / cstart) * 100
            print("Customers at Start =", cstart)
            print("Customers Lost =", clost)
            print("Customer Churn Rate =", churn)
            
            return render(request, "index.html", {
                "cstart": cstart,
                "clost": clost,
                "churn": churn
            }) 
    return render(request, "index.html")