# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date: 17/10/2026
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM

views.py

```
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
```

urls.py

```
from django.contrib import admin
from django.urls import path
from ChurnRateApp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.churn_rate,name="churn_rate"),
]
```

index.html

```
<html>
<head>
    <title>Churn Rate Calculator</title>
    <style>
        body{
            background-color: lightblue;
        }
        h1{
            margin:30px;
            text-align: center;
        }
        label{
            display:block;
            text-align: center;
            font-size: 25px;
        }
        input{
            display:block;
            margin:auto;
            width: 300px;
            height: 50px;
            font-size: 25px;
            color:black;
            background-color: pink;
            text-align: right;
            border: 3px solid;
            border-radius: 10px;
        }
        button{
            display:block;
            margin:auto;
            margin-bottom:10px;
            height:30px;
            width:100px;
            color: black;
            background-color: pink;
            font-size:20px;
            border: 3px solid;
            border-radius: 5px;
        }
    </style>
</head>
<body>
    <form method="POST">
        {% csrf_token %}
        <h1>Churn Rate Calculator</h1>
        
        <label>Customer at Start:</label>
        <input type="number" name="cstart" value="{{cstart}}">
        <br>
        
        <label>Customer Lost:</label>
        <input type="number" name="clost" value="{{clost}}">
        <br>
        
        <button type="submit">Calculate</button>
        <br>

        <label>Churn Rate:</label>
        <input type="number" name="churn" value="{{churn}}">
    </form>
</body>
</html>
```

## OUTPUT
<img src="ChurnRateCalc.png">
<img src="TerminalOutput.png">

## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.
