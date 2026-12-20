House Price Predictor

This is a small project where I learn how machine learning predicts house prices.

The program looks at the size of a house in square metres and guesses its price. It learns from four example houses, then checks itself on two houses it hasn't seen before.

What you need
Python 3
numpy
scikit-learn
How to run it
Install the libraries with pip install -r requirements.txt.
Run the program with python3 house_prices.py.
Type a house size in square metres when it asks, and it prints a predicted price.
What I learned

Models only work well near the data they learned from. A straight line can give silly answers for very large sizes, and a perfect score doesn't always mean a good model.