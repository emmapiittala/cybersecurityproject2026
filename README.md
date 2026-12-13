# cybersecurityproject2026
* [Screenshots](cybersecurityproject/screenshots)


<h1>What can you do with the app?</h1>
The app I’ve created is a cleaning assistant. Do you remember the last time you washed your windows? Or when you last cleaned the shower drain? Or do you ever argue with your family about who cleaned what last time? This app helps you keep track of who has done which household chores. 

<h1>How can you use the app?</h1>

-  Copy the project Https link by clicking the green 'Code' button or copy the link below:
```bash
https://github.com/emmapiittala/cybersecurityproject2026.git
```

- Open the terminal and clone the project using git clone and the link. This should install my Cleaning project on your computer.
```bash 
git clone https://github.com/emmapiittala/cybersecurityproject2026.git
```

- Navigate to the correct directory: cd cybersecurityproject2026/cybersecurityproject
```bash
cd cybersecurityproject2026/cybersecurityproject
```

- Make sure you have the right python and Django versions. I used python 3.15.2 and Django 6.1.3.
```bash
https://cybersecuritybase.mooc.fi/installation-guide
```

- Create the database:
```bash
python3 manage.py migrate
```

- Create superuser credentials:
```bash
python3 manage.py createsuperuser
```
Enter a username, leave the email address empty, create a password and enter the password again.

- Write in the terminal: python3 manage.py runserver <br>
Now you should see the link in the terminal http://127.0.0.1:8000/. **Do not use this link, use the links listed below!** 
```bash
python3 manage.py runserver
```

- Go to the address: 
```bash
http://127.0.0.1:8000/admin/
```
Log in using credentials you just created. You can create new users in the 'Add user' section.

- You can log in here:
```bash
http://127.0.0.1:8000/accounts/login/
```

- Here you can see all cleaning entries and add more cleaning entries:
```bash
http://127.0.0.1:8000/cleaning/
```


