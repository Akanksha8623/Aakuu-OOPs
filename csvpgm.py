import csv
with open("C:\\Users\\Lenovo\\Downloads\\customer_purchase_intention_dataset.csv", newline='') as file:
    data = csv.reader(file, delimiter=',')
    for row in data:
        print(' '.join(row))