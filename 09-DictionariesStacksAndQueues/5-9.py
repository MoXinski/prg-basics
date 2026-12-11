with open('09-DictionariesStacksAndQueues/province.csv', 'r', encoding='utf-8') as file:
    content = file.read()
i = 0
cars={}
count={}
for line in content.splitlines():
    province = ''
    if i > 0:
        for a in range(len(line)):
            if line[a]==',':
                for x in range(a+1, len(line)):
                    province += line[x]
        cars[line[0]]=province
    i += 1
c=0
with open('09-DictionariesStacksAndQueues/vehicle.txt', 'r') as file:
    content2 = file.read()


for key, value in cars.items():
    count[value]=0
for line in content2.splitlines():
    for key, value in cars.items():
        if line[0] == key:
            count[value]=count[value]+1
print(count)