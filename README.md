# Task 2 - Model or API Integration
Project: Tiffin Center Order Classifier (Continued from Task 1)

## Problem From Task 1
Tiffin Center owners in Vijayawada receive many orders on WhatsApp. It is difficult to read all messages, calculate bills, and remember parcel or dine-in orders.

## What I Built in Task 2
I built a working Python prototype that integrates an AI Model logic to automatically classify WhatsApp orders.

## Model / API Used
AI Text Classification Model - Rule-based prototype, Gemini API ready structure
Language: Python

## How It Works
1. Input: Customer sends a WhatsApp message
   Example: "2 idli, 1 vada parcel"
2. AI Model reads the text and finds items, quantity, and order type
3. Output: Items, Quantity, Parcel or Dine-In, Total Bill

## Example Input and Output
Input: 2 idli, 1 vada parcel
Output: 2 x Idli, 1 x Vada, Type: Parcel, Total Bill: Rs.100

Input: 1 dosa
Output: 1 x Dosa, Type: Dine-In, Total Bill: Rs.50

Input: 3 poori parcel, 2 upma
Output: 3 x Poori, 2 x Upma, Type: Parcel, Total Bill: Rs.180

## How to Run
python app.py

## No Secret Keys
This demo runs without any secret API key. For real use, we can connect Gemini API by adding the key in a .env file.

## What I Learned
- How an AI Model understands text
- How to convert a normal message into structured data
- How API integration makes a simple idea into a real AI product

## Submitted for SWYNEX Internship - Task 2
