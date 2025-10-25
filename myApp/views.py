from django.shortcuts import render,redirect
from .models import User,Expense,Income
from django.core.files.storage import FileSystemStorage

def renderPage(req):
	return render(req,"index.html")

def renderLogin(req):
	return render(req,'login.html')

def registration(req):
	return render(req,"registration.html")


def home(request):
    return redirect('registration') 

def saveData(req):
	if req.method == 'POST' and req.FILES['myfile']:
		obj=User()
		myfile = req.FILES['myfile']
		fs = FileSystemStorage()
		filename = fs.save(myfile.name, myfile)
		obj.uname=req.POST.get('uname')
		obj.upass=req.POST.get('upass')
		obj.mobile=req.POST.get('mobile')
		obj.address=req.POST.get('address')
		obj.image=filename
		obj.save()
		return redirect('/login')


def checkLogin(req):
	uname=req.POST.get('uname')
	upass=req.POST.get('upass')
	record=User.objects.filter(uname=uname,upass=upass)
	if(record):
		data=record.values()
		req.session['uid']=data[0]['id']
		req.session['uname']=data[0]['uname']
		req.session['image']=data[0]['image']
		return redirect('/dashboard')
	else:
		return render(req,"login.html")

def dashboard(req):
	if 'uid' in req.session:
		uid=req.session['uid']
		expRecord=Expense.objects.filter(user_id=uid)
		incRecord=Income.objects.filter(user_id=uid)
		totalExp=0
		totalIncome=0
		netBalance=0

		#Expense 
		food=0
		fuel=0
		shop=0
		travel=0
		other=0

		#income
		rent=0
		salary=0
		trading=0
		otherinc=0


		for exp in expRecord:
			totalExp+=exp.amount
			if 'food' in exp.category:
				food+=exp.amount
			if 'fuel' in exp.category:
				fuel+=exp.amount
			if 'shop' in exp.category:
				shop+=exp.amount
			if 'travel' in exp.category:
				travel+=exp.amount
			if 'other' in exp.category:
				other+=exp.amount

		for inc in incRecord:
			totalIncome+=inc.amount
			if 'rent' in inc.category:
				rent+=inc.amount
			if 'salary' in inc.category:
				salary+=inc.amount
			if 'trading' in inc.category:
				trading+=inc.amount
			if 'other' in inc.category:
				otherinc+=inc.amount
			

		netBalance=totalIncome-totalExp
		if(netBalance>0):
			return render(req,"dashboard.html",{'netBalance':netBalance,'totalIncome':totalIncome,'totalExp':totalExp,'food':food,'fuel':fuel,'shop':shop,'travel':travel,'other':other,'rent':rent,'salary':salary,'trading':trading,'otherinc':otherinc})
		else:
			return render(req,"dashboard.html",{'netBalance':'Low Balance','totalIncome':totalIncome,'totalExp':totalExp,'food':food,'fuel':fuel,'shop':shop,'travel':travel,'other':other,'rent':rent,'salary':salary,'trading':trading,'otherinc':otherinc})
	else:
		return render(req,"login.html")

def addExpensePage(req):
	return render(req,"addexpense.html")

def addIncomePage(req):
	return render(req,"addincome.html")

def saveExpense(req):
	obj=Expense()
	uid=req.session['uid']
	obj.date=req.POST.get('date')
	obj.remark=req.POST.get('remark')
	obj.category=req.POST.get('category')
	obj.amount=req.POST.get('amount')
	obj.user_id=uid
	obj.save()
	return redirect('/addExpensePage')

def saveIncome(req):
	obj=Income()
	uid=req.session['uid']
	obj.date=req.POST.get('date')
	obj.remark=req.POST.get('remark')
	obj.category=req.POST.get('category')
	obj.amount=req.POST.get('amount')
	obj.user_id=uid
	obj.save()
	return redirect('/addIncomePage')

def logout(req):
	del req.session['uid']
	del req.session['uname']
	return redirect('/login')

def viewAllExp(req):
	uid=req.session['uid']
	data=Expense.objects.filter(user_id=uid)
	record=data.values()
	return render(req,"viewallexp.html",{'record':record})
    


def viewAllIncome(req):
	uid=req.session['uid']
	data=Income.objects.filter(user_id=uid)
	record=data.values()
	return render(req,"viewallincome.html",{'record':record})



