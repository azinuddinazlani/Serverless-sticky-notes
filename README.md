# 📝 Serverless Sticky Notes App (Full Stack on AWS)

A fully serverless full‑stack application built using:

* **Amazon API Gateway** (REST API)
* **AWS Lambda (Python)**
* **Amazon DynamoDB**
* **Amazon S3** (Frontend hosting)
* **Amazon CloudFront** (CDN + HTTPS)
* **IAM + OAC** (Secure access)

This app allows users to create, view, and delete **random‑colored sticky notes** online.
It is production‑ready and perfect for an AWS Cloud portfolio.

---

## 🚀 Live Demo

Insert your CloudFront URL here:

```
https://<your-cloudfront-domain>/
```

---

## 📌 Features

* Create colorful sticky notes
* Display all notes in a grid layout
* Delete notes
* Random color generation
* Backend serverless CRUD API
* Frontend served globally via CloudFront
* DynamoDB persistence
* Fully Free‑Tier compatible

---

## 🏗️ Architecture Diagram

```
User (Browser)
     ↓
CloudFront (HTTPS)
     ↓
S3 Bucket (Frontend)
     ↓
Frontend JavaScript → API Gateway (REST API)
     ↓
AWS Lambda (Python)
     ↓
DynamoDB (StickyNotes Table)
```

---

## 📂 Project Structure

```
sticky-notes-frontend/
│   index.html
│   README.md
│
sticky-notes-backend/
    lambda_function.py
```

---

# 🗄️ DynamoDB Setup

1. Open **DynamoDB → Tables → Create Table**
2. Table Name: `StickyNotes`
3. Partition Key:

   * Name: `note_id`
   * Type: `String`
4. Create table (default settings)

![Screenshot Description](assets/1.PNG)
![Screenshot Description](assets/2.PNG)
![Screenshot Description](assets/3.PNG)


---

# 🐍 Lambda Backend (Python)

Create a Lambda function named `sticky-notes-api`
![Screenshot Description](assets/4.PNG)
![Screenshot Description](assets/5.PNG)
![Screenshot Description](assets/9.PNG)
![Screenshot Description](assets/10.PNG)
![Screenshot Description](assets/11.PNG)


### IAM Permissions Needed

Attach policy to Lambda role:

* `AmazonDynamoDBFullAccess` (simple for learning)
![Screenshot Description](assets/6.PNG)
![Screenshot Description](assets/7.PNG)
![Screenshot Description](assets/8.PNG)
---

# 🌐 API Gateway Setup

Create a REST API:

![Screenshot Description](assets/12.PNG)
![Screenshot Description](assets/13.PNG)
![Screenshot Description](assets/14.PNG)

### Resources:

```
/notes       → GET, POST
/notes/{id}  → DELETE
```
![Screenshot Description](assets/15.PNG)
![Screenshot Description](assets/16.PNG)
![Screenshot Description](assets/17.PNG)
![Screenshot Description](assets/18.PNG)
![Screenshot Description](assets/19.PNG)

### Enable Proxy Integration

For each method:

* Integration Request → **Enable Lambda Proxy Integration**

### Enable CORS

Enable for:

* `/notes`
* `/notes/{id}`

![Screenshot Description](assets/20.PNG)

### Deploy API

Stage name: `prod`

Your final URLs:

```
GET     /prod/notes
POST    /prod/notes
DELETE  /prod/notes/{id}
```
![Screenshot Description](assets/21.PNG)
![Screenshot Description](assets/22.PNG)
---

# 🎨 Frontend (index.html)

Place the file in your S3 bucket as `index.html`.


# 🌍 Deploy Frontend (S3 + CloudFront)

1. Create an S3 bucket (block all public access ON)
2. Upload `index.html`
3. Create CloudFront distribution
4. Origin: your S3 bucket
5. Enable **OAC** (Origin Access Control)
6. Set **Default Root Object** → `index.html`
7. Create and wait for deployment

Your live site is now available globally.

![Screenshot Description](assets/23.PNG)
![Screenshot Description](assets/24.PNG)
![Screenshot Description](assets/25.PNG)
![Screenshot Description](assets/26.PNG)
![Screenshot Description](assets/27.PNG)
![Screenshot Description](assets/28.PNG)

---

# 🧪 Testing the App

### Test API:

```
GET    /prod/notes
POST   /prod/notes
DELETE /prod/notes/{id}
```

### Test Frontend:

* Open CloudFront URL
* Add notes
* Refresh page
* Delete notes

All changes should persist in DynamoDB.

![Screenshot Description](assets/deploy.gif)


# 🚀 Future Improvements

* Add **edit/update** notes (PUT)
* Add **user authentication** (AWS Cognito)
* Add **CI/CD** with CodePipeline
* Add **tags, categories, or search**
* Add **animations or drag-and-drop** UI

---


