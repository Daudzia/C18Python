import random
import time
def getRandomDate(startDate, endDate):
    print("Printing random date between",startDate,"and",endDate)
    randomGenerator = random.random()
    DateFormat = '%d/%m/%Y'
    startTime = time.mktime(time.strptime(startDate, DateFormat))
    endTime = time.mktime(time.strptime(endDate, DateFormat))
    print("Tuple",time.strptime(startDate, DateFormat))
    print(startTime)
    randomTime = startTime + randomGenerator * (endTime - startTime)
    randomDate = time.strftime (DateFormat, time.localtime(randomTime))
    return randomDate
print("Random date = ",getRandomDate("11/9/2001", "29/11/2025"))