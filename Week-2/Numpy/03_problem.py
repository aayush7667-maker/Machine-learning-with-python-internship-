import numpy as np

scores = np.array([
    [65, 80, 72],       #Rows    → students
    [90, 75, 88],       #Columns → Math, Science, English
    [55, 92, 60],
    [78, 85, 95]
])
print(scores.mean(axis=0)) #Gives the Average score in each subject
print()
print(scores.mean(axis=1))  #Gives the averagse score of each student
print()
print(scores.max(axis=0)) #Highest score in each subject
print()
print(scores.argmax(axis=0)) #Student with highest score in each subject
print()
print(scores[scores > 80]) #Find all scores above 80
print()
print(np.clip(scores, 60, None)) #Replace scores below 60 with 60
print()
print(scores[[0, 2], [1, 2]]) #Find the position of specific values
print(scores.mean(axis=0).argmax())
print(scores.mean(axis=1).argmax())