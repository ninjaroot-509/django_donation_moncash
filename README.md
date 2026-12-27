---

# Django Donation with MonCash

A simple integration of **MonCash** for handling donations in a Django project.

---

## 🛠 Installation

1. **Install MonCashify** package:

```bash
pip install moncashify
```

2. **Apply migrations**:

```bash
python manage.py migrate
```

---

## 🔧 MonCash Setup (Sandbox)

1. **Register / Log in** to the MonCash Sandbox platform:
   👉 [MonCash Sandbox Login](https://sandbox.moncashbutton.digicelgroup.com/Moncash-business/Login)

2. After login, go to:
   👉 [General Info](https://sandbox.moncashbutton.digicelgroup.com/Moncash-business/Admin/Info)

3. Create a business account here:
   👉 [Create New Business](https://sandbox.moncashbutton.digicelgroup.com/Moncash-business/Admin/Business/New)

4. Return to **General Info**, and click on **View** for the business you just created to get your credentials (Client ID, Secret).

---

## 🚀 Run the Django Server

```bash
python manage.py runserver
```

---

## ✅ You're ready!

🎉 Happy coding with MonCash + Django!

---

## Regression checks

The donation view expects a positive integer amount. Invalid submissions return HTTP 400 before any provider call. Tests patch the payment client and do not use actual credentials.

In a clean Python 3.12 environment:

```sh
python -m pip install 'Django>=5.2,<5.3' moncashify
python -m unittest discover -s checks -v
```
