employees = {
'Mehmet': 20000000,
'John': 300000,
'Becky': 450000,
'Harry': 100000,
'Bob': 90000,
'Robert': 120000,
'Elizabeth': 250000,
'Charlie': 130000,
'Louis': 200000,
'Rachel': 80000}

# part 1
names = list(employees.keys())
salaries = list(employees.values())
print(names)
print(salaries)

### Alternative solution to part 1
#names = []
#salaries = []
#for name, salary in employees.items():
#    names.append(name)
#    salaries.append(salary)
#print(names)
#print(salaries)


# part2
index = 0
while index < len(names):
    names[index] = names[index].upper()
    salaries[index] += 1000
    index += 1
print(names)
print(salaries)

