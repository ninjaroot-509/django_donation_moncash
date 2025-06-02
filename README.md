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
