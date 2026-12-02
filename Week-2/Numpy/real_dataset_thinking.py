import numpy as np 
sales = np.array([
    [100, 200, 150],        # rows = months 
    [120, 180, 170],        # columns = products
    [90,  220, 160],
    [140, 210, 190]
])

print(sales.sum(axis=0))    #Total sales of each product?
print(sales.sum(axis=1))   #Total sales in each month?
print(sales.mean(axis=0))
print(sales.max(axis=1))
print(sales.argmax(axis=0))
print(sales.argmin(axis=1))

print(sales.sum(axis=0).argmax()) #product having the highest total sales