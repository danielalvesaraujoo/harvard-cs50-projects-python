"""results = ["Mario","Luigi"]

results.append("Princess")
results.append("Yoshi")
results.append("Koopa Troopa")
results.append("Toad")

results.append(["Bowser","Donkey Kong"])
results.remove(["Bowser","Donkey Kong"])
results.extend(["Bowser","Donkey Kong"])

print(results)
"""

results = ['Mario', 'Luigi', 'Princess', 'Yoshi', 'Koopa Troopa', 'Toad', 'Bowser', 'Donkey Kong']
results.remove("Bowser")
results.insert(0,"Bowser")
results.reverse()
print(results)
